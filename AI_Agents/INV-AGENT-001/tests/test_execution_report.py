from datetime import datetime, timezone
from decimal import Decimal
from types import SimpleNamespace

import pytest

from agents.inventory_agent.contracts import (
    ExecutionStatus, InventoryAgentInput, InventoryAlert, Scenario,
)
from agents.inventory_agent.report import build_opening_execution_report


def make_request():
    return InventoryAgentInput.model_validate({
        "execution_id": "SYN-RUN-001",
        "scenario": "OPENING_BALANCE",
        "as_of": "2026-11-17T23:59:59-03:00",
        "sources": {"data_model": "v1.5", "opening_balance": "v2.2"},
        "source_manifest": {"sources": [
            {"name": "Modelo de Datos", "version": "v1.5", "source_key": "MODEL"},
            {"name": "Saldo de Apertura", "version": "v2.2", "source_key": "OPENING"},
        ]},
    })


def make_snapshot(path, digest):
    return SimpleNamespace(path=path, sha256_before=digest, sha256_after=digest)


def make_result():
    return SimpleNamespace(
        movement_count=120, position_count=118,
        physical_quantity_total=Decimal("2778.97"),
        available_quantity_total=Decimal("2254.97"),
        positions=[SimpleNamespace(
            sku="SYN-SKU-001", lot_id="SYN-LOT-001", inventory_status_id="DISP",
            location_id="BOD-01", unit_of_measure_id="UN",
            physical_quantity=Decimal("2.50"), available_quantity=Decimal("2.50"),
        )],
    )


def test_report_contains_sources_hashes_metrics_and_scope():
    report = build_opening_execution_report(
        make_request(), make_snapshot("private-model.xlsx", "a" * 64),
        make_snapshot("private-opening.xlsx", "b" * 64), make_result(),
        generated_at=datetime(2026, 12, 2, tzinfo=timezone.utc),
    )
    assert report.status is ExecutionStatus.COMPLETED
    assert report.metrics.movement_count == 120
    assert report.metrics.position_count == 118
    assert report.sources[0].read_only_verified is True
    assert report.metrics.valuation_calculated is False
    assert report.positions[0].physical_quantity == "2.50"
    assert len(report.sources) == 2


def test_report_blocks_when_blocking_alert_exists():
    alert = InventoryAlert.model_validate({
        "alert_id": "SYN-ALERT-001", "rule_id": "MOV-001",
        "severity": "ERROR", "category": "MOVEMENT_VALIDATION",
        "description": "Synthetic blocking alert",
        "recommendation": "Review source record.", "blocking": True,
    })
    report = build_opening_execution_report(
        make_request(), make_snapshot("m.xlsx", "a"),
        make_snapshot("o.xlsx", "b"), make_result(),
        generated_at=datetime(2026, 12, 2, tzinfo=timezone.utc),
        alerts=[alert],
    )
    assert report.status is ExecutionStatus.BLOCKED


def test_report_requires_timezone_for_generation_timestamp():
    with pytest.raises(ValueError, match="timezone"):
        build_opening_execution_report(
            make_request(), make_snapshot("m.xlsx", "a"),
            make_snapshot("o.xlsx", "b"), make_result(),
            generated_at=datetime(2026, 12, 2),
        )


def test_report_builder_rejects_unsupported_scenario():
    payload = make_request().model_dump(mode="json")
    payload["scenario"] = Scenario.SYNTHETIC_PURCHASE_RECEIPT.value
    request = InventoryAgentInput.model_validate(payload)
    with pytest.raises(ValueError, match="OPENING_BALANCE"):
        build_opening_execution_report(
            request, make_snapshot("m.xlsx", "a"), make_snapshot("o.xlsx", "b"),
            make_result(), generated_at=datetime(2026, 12, 2, tzinfo=timezone.utc),
        )
