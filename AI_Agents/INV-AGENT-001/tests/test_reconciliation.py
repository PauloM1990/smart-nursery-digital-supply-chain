from dataclasses import replace
from decimal import Decimal

import pytest

from agents.inventory_agent.reconstruction import Position, ReconstructionResult
from agents.inventory_agent.reconciliation import ReconciliationError, reconcile_positions


def result(positions):
    return ReconstructionResult(
        as_of=None,
        movement_count=0,
        position_count=len(positions),
        physical_quantity_total=sum((p.physical_quantity for p in positions), Decimal("0")),
        available_quantity_total=sum((p.available_quantity for p in positions), Decimal("0")),
        positions=tuple(positions),
    )


def position(sku="SKU-1", quantity="5"):
    return Position(sku, "LOT-1", "EST-001", "UBI-005", "UM-UN",
                    Decimal(quantity), Decimal(quantity))


def reference(sku="SKU-1", quantity="5"):
    return {
        "SKU": sku,
        "LoteID": "LOT-1",
        "EstadoInventarioID": "EST-001",
        "UbicacionID": "UBI-005",
        "UnidadMedidaID": "UM-UN",
        "CantidadConsolidada": quantity,
    }


def test_exact_match_reconciles():
    report = reconcile_positions(result([position()]), [reference()])
    assert report.is_reconciled
    assert report.matched_position_count == 1
    assert report.reconstructed_position_count == report.reference_position_count == 1


def test_detects_missing_and_unexpected_positions():
    report = reconcile_positions(result([position()]), [reference(sku="SKU-2")])
    assert not report.is_reconciled
    assert report.missing_reference_keys == (("SKU-1", "LOT-1", "EST-001", "UBI-005"),)
    assert report.unexpected_reference_keys == (("SKU-2", "LOT-1", "EST-001", "UBI-005"),)


def test_detects_quantity_difference():
    report = reconcile_positions(result([position(quantity="5")]), [reference(quantity="4")])
    assert len(report.quantity_differences) == 1
    assert report.quantity_differences[0].reconstructed_quantity == Decimal("5")
    assert report.quantity_differences[0].reference_quantity == Decimal("4")


def test_rejects_duplicate_reference_position():
    with pytest.raises(ReconciliationError, match="duplicate position key"):
        reconcile_positions(result([position()]), [reference(), reference()])


def test_rejects_unit_mismatch():
    row = reference()
    row["UnidadMedidaID"] = "UM-KG"
    with pytest.raises(ReconciliationError, match="Unit mismatch"):
        reconcile_positions(result([position()]), [row])


def test_rejects_invalid_reference_quantity():
    with pytest.raises(ReconciliationError, match="finite and non-negative"):
        reconcile_positions(result([position()]), [reference(quantity="-1")])
