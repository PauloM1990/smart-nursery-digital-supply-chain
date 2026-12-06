"""Deterministic, read-only reconstruction of the approved opening balance."""
from __future__ import annotations
from collections import defaultdict
from dataclasses import dataclass
from datetime import datetime
from decimal import Decimal, InvalidOperation
from typing import Any
from .excel_adapter import WorkbookSnapshot
class ReconstructionError(ValueError): pass
@dataclass(frozen=True)
class Position:
    sku: str
    lot_id: str
    inventory_status_id: str
    location_id: str
    unit_of_measure_id: str
    physical_quantity: Decimal
    available_quantity: Decimal
@dataclass(frozen=True)
class ReconstructionResult:
    as_of: datetime
    movement_count: int
    position_count: int
    physical_quantity_total: Decimal
    available_quantity_total: Decimal
    positions: tuple[Position, ...]
def _index(rows, key, label):
    result = {}
    for row in rows:
        value = row.get(key)
        if value in (None, ""): raise ReconstructionError(f"{label}: blank key {key}")
        value = str(value)
        if value in result: raise ReconstructionError(f"{label}: duplicate key {value}")
        result[value] = row
    return result
def _required(value, field, movement_id):
    if value is None or str(value).strip() == "": raise ReconstructionError(f"{movement_id}: missing {field}")
    return str(value).strip()
def _decimal(value, field, movement_id):
    try: number = Decimal(str(value))
    except (InvalidOperation, TypeError, ValueError) as exc: raise ReconstructionError(f"{movement_id}: invalid {field}") from exc
    if not number.is_finite() or number <= 0: raise ReconstructionError(f"{movement_id}: {field} must be greater than zero")
    return number
def _yes(value): return str(value).strip().casefold() in {"sí", "si", "yes", "true", "1"}
def reconstruct_opening_balance(model: WorkbookSnapshot, opening: WorkbookSnapshot, as_of: datetime) -> ReconstructionResult:
    """Rebuild positions from MOV-011 only; consolidated sheets are not inputs."""
    if as_of.tzinfo is None or as_of.utcoffset() is None: raise ReconstructionError("as_of must include an explicit timezone or UTC offset")
    try:
        products = _index(model.sheets["products"].rows, "SKU", "Products")
        lots = _index(opening.sheets["opening_lots"].rows, "LoteID", "Opening lots")
        statuses = _index(model.sheets["inventory_statuses"].rows, "EstadoInventarioID", "Inventory statuses")
        locations = _index(model.sheets["locations"].rows, "UbicacionID", "Locations")
        movement_types = _index(model.sheets["movement_types"].rows, "TipoMovimientoID", "Movement types")
        responsibles = _index(model.sheets["responsibles"].rows, "ResponsableID", "Responsibles")
        movements = opening.sheets["opening_movements"].rows
    except KeyError as exc: raise ReconstructionError(f"Missing contracted source: {exc.args[0]}") from exc
    totals = defaultdict(Decimal); movement_ids = set(); accepted_count = 0
    for row in movements:
        movement_id = _required(row.get("MovimientoID"), "MovimientoID", "row")
        if movement_id in movement_ids: raise ReconstructionError(f"Duplicate MovimientoID: {movement_id}")
        movement_ids.add(movement_id)
        timestamp = row.get("FechaHora")
        if not isinstance(timestamp, datetime): raise ReconstructionError(f"{movement_id}: FechaHora must be a datetime")
        if timestamp > as_of.replace(tzinfo=None): continue
        movement_type_id = _required(row.get("TipoMovimientoID"), "TipoMovimientoID", movement_id)
        movement_type = movement_types.get(movement_type_id)
        if movement_type is None: raise ReconstructionError(f"{movement_id}: unknown TipoMovimientoID {movement_type_id}")
        if movement_type_id != "MOV-011": raise ReconstructionError(f"{movement_id}: opening run accepts MOV-011 only")
        if str(movement_type.get("Naturaleza", "")).strip().casefold() != "entrada": raise ReconstructionError(f"{movement_id}: MOV-011 must have Entrada nature")
        if str(row.get("EfectoStock", "")).strip().casefold() != "entrada": raise ReconstructionError(f"{movement_id}: EfectoStock must match MOV-011 nature")
        sku = _required(row.get("SKU"), "SKU", movement_id); lot_id = _required(row.get("LoteID"), "LoteID", movement_id)
        status_id = _required(row.get("EstadoInventarioID"), "EstadoInventarioID", movement_id); location_id = _required(row.get("UbicacionID"), "UbicacionID", movement_id)
        unit_id = _required(row.get("UnidadMedidaID"), "UnidadMedidaID", movement_id); responsible_id = _required(row.get("ResponsableID"), "ResponsableID", movement_id)
        _required(row.get("ReferenciaID"), "ReferenciaID", movement_id)
        product, lot = products.get(sku), lots.get(lot_id)
        if product is None: raise ReconstructionError(f"{movement_id}: unknown SKU {sku}")
        if lot is None: raise ReconstructionError(f"{movement_id}: unknown LoteID {lot_id}")
        if str(lot.get("SKU")) != sku: raise ReconstructionError(f"{movement_id}: lot {lot_id} belongs to another SKU")
        if str(product.get("UnidadMedidaID")) != unit_id: raise ReconstructionError(f"{movement_id}: UnidadMedidaID differs from product master")
        if status_id not in statuses: raise ReconstructionError(f"{movement_id}: unknown EstadoInventarioID {status_id}")
        if location_id not in locations: raise ReconstructionError(f"{movement_id}: unknown UbicacionID {location_id}")
        if responsible_id not in responsibles: raise ReconstructionError(f"{movement_id}: unknown ResponsableID {responsible_id}")
        totals[(sku, lot_id, status_id, location_id, unit_id)] += _decimal(row.get("Cantidad"), "Cantidad", movement_id)
        accepted_count += 1
    positions = []
    for (sku, lot_id, status_id, location_id, unit_id), quantity in sorted(totals.items()):
        available = quantity if _yes(statuses[status_id].get("EsVendible")) and _yes(locations[location_id].get("HabilitaStockDisponible")) else Decimal("0")
        positions.append(Position(sku, lot_id, status_id, location_id, unit_id, quantity, available))
    return ReconstructionResult(as_of, accepted_count, len(positions), sum((p.physical_quantity for p in positions), Decimal("0")), sum((p.available_quantity for p in positions), Decimal("0")), tuple(positions))
