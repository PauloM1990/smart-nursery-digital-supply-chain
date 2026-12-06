"""Independent comparison against a consolidated reference; never a movement source."""
from __future__ import annotations

from dataclasses import dataclass
from decimal import Decimal, InvalidOperation
from typing import Iterable, Mapping

from .reconstruction import ReconstructionResult


class ReconciliationError(ValueError):
    """Raised when the reference snapshot is malformed."""


@dataclass(frozen=True)
class PositionDifference:
    key: tuple[str, str, str, str]
    reconstructed_quantity: Decimal
    reference_quantity: Decimal


@dataclass(frozen=True)
class ReconciliationResult:
    reconstructed_position_count: int
    reference_position_count: int
    matched_position_count: int
    missing_reference_keys: tuple[tuple[str, str, str, str], ...]
    unexpected_reference_keys: tuple[tuple[str, str, str, str], ...]
    quantity_differences: tuple[PositionDifference, ...]

    @property
    def is_reconciled(self) -> bool:
        return not (
            self.missing_reference_keys
            or self.unexpected_reference_keys
            or self.quantity_differences
        )


_POSITION_FIELDS = ("SKU", "LoteID", "EstadoInventarioID", "UbicacionID")


def _quantity(value: object, key: tuple[str, str, str, str]) -> Decimal:
    try:
        quantity = Decimal(str(value))
    except (InvalidOperation, TypeError, ValueError) as exc:
        raise ReconciliationError(f"Invalid reference quantity for {key}") from exc
    if not quantity.is_finite() or quantity < 0:
        raise ReconciliationError(f"Reference quantity must be finite and non-negative for {key}")
    return quantity


def reconcile_positions(
    reconstructed: ReconstructionResult,
    consolidated_reference: Iterable[Mapping[str, object]],
) -> ReconciliationResult:
    """Compare position quantities at SKU + lot + status + location grain.

    The reference is read only for comparison. It is never passed to, or used by,
    the movement reconstruction function.
    """
    actual: dict[tuple[str, str, str, str], Decimal] = {}
    for position in reconstructed.positions:
        key = (position.sku, position.lot_id, position.inventory_status_id, position.location_id)
        if key in actual:
            raise ReconciliationError(f"Reconstruction contains duplicate position key: {key}")
        actual[key] = position.physical_quantity

    reference: dict[tuple[str, str, str, str], Decimal] = {}
    reference_units: dict[tuple[str, str, str, str], str] = {}
    for row in consolidated_reference:
        values = tuple(row.get(field) for field in _POSITION_FIELDS)
        if any(value is None or str(value).strip() == "" for value in values):
            raise ReconciliationError("Reference contains a blank position key")
        key = tuple(str(value).strip() for value in values)
        if key in reference:
            raise ReconciliationError(f"Reference contains duplicate position key: {key}")
        unit = row.get("UnidadMedidaID")
        if unit is None or str(unit).strip() == "":
            raise ReconciliationError(f"Reference position has no UnidadMedidaID: {key}")
        reference_units[key] = str(unit).strip()
        reference[key] = _quantity(row.get("CantidadConsolidada"), key)

    actual_units = {
        (p.sku, p.lot_id, p.inventory_status_id, p.location_id): p.unit_of_measure_id
        for p in reconstructed.positions
    }
    for key in set(actual).intersection(reference):
        if actual_units[key] != reference_units[key]:
            raise ReconciliationError(f"Unit mismatch for position {key}")

    actual_keys, reference_keys = set(actual), set(reference)
    common = actual_keys & reference_keys
    differences = tuple(
        PositionDifference(key, actual[key], reference[key])
        for key in sorted(common)
        if actual[key] != reference[key]
    )
    return ReconciliationResult(
        reconstructed_position_count=len(actual),
        reference_position_count=len(reference),
        matched_position_count=len(common),
        missing_reference_keys=tuple(sorted(actual_keys - reference_keys)),
        unexpected_reference_keys=tuple(sorted(reference_keys - actual_keys)),
        quantity_differences=differences,
    )
