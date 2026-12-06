"""Read-only Excel ingestion with strict sheet/header contracts."""
from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import Any, Mapping
import hashlib

from openpyxl import load_workbook


class SourceValidationError(ValueError):
    """Raised when a workbook does not match its declared source contract."""


@dataclass(frozen=True)
class SheetContract:
    source_key: str
    sheet_name: str
    required_headers: tuple[str, ...]


@dataclass(frozen=True)
class SheetData:
    source_key: str
    sheet_name: str
    headers: tuple[str, ...]
    rows: tuple[dict[str, Any], ...]


@dataclass(frozen=True)
class WorkbookSnapshot:
    path: str
    sha256_before: str
    sha256_after: str
    sheets: Mapping[str, SheetData]


# Approved data-model headers (Modelo de Datos v1.5).
MODEL_CONTRACTS = (
    SheetContract("inventory_statuses", "EstadosInventario",
                  ("EstadoInventarioID", "NombreEstado", "EsVendible", "Descripcion", "Activo")),
    SheetContract("locations", "Ubicaciones",
                  ("UbicacionID", "NombreUbicacion", "TipoUbicacion", "Descripcion", "Activa", "HabilitaStockDisponible")),
    SheetContract("movement_types", "TiposMovimiento",
                  ("TipoMovimientoID", "NombreMovimiento", "Naturaleza", "Descripcion")),
    SheetContract("products", "Productos",
                  ("ProductoID", "SKU", "NombreProducto", "Descripcion", "CategoriaID", "UnidadMedidaID",
                   "EstadoProducto", "ProductoPlantaID", "PresentacionComercial", "Marca", "CodigoBarras", "Observaciones")),
    SheetContract("responsibles", "Responsables",
                  ("ResponsableID", "NombreCompleto", "Activo", "Observaciones")),
)

# INV-003 v2.2 is the distinct opening-balance source. Do not load INV-002
# test movements as additional opening movements.
OPENING_CONTRACTS = (
    SheetContract("opening_lots", "Lotes_Apertura",
                  ("LoteID", "SKU", "FechaRecepcion", "FechaVencimiento", "ReferenciaRecepcionID",
                   "Observaciones", "Activo", "ProveedorID", "LoteProveedor", "ReferenciaDetalleRecepcionID")),
    SheetContract("opening_movements", "Movimientos_Apertura",
                  ("MovimientoID", "FechaHora", "TipoMovimientoID", "SKU", "LoteID", "EstadoInventarioID",
                   "UbicacionID", "Cantidad", "EfectoStock", "ReferenciaID", "MovimientoRelacionadoID",
                   "ResponsableID", "Observaciones", "UnidadMedidaID")),
)


def _sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


class ReadOnlyExcelAdapter:
    """Loads explicitly contracted sheets; never saves or edits workbooks."""

    def read(self, path: str | Path, contracts: tuple[SheetContract, ...]) -> WorkbookSnapshot:
        source = Path(path)
        if not source.is_file():
            raise FileNotFoundError(source)
        before = _sha256(source)
        workbook = load_workbook(source, read_only=True, data_only=True)
        try:
            loaded: dict[str, SheetData] = {}
            for contract in contracts:
                if contract.sheet_name not in workbook.sheetnames:
                    raise SourceValidationError(f"Missing required sheet: {contract.sheet_name}")
                worksheet = workbook[contract.sheet_name]
                iterator = worksheet.iter_rows(values_only=True)
                try:
                    raw_headers = next(iterator)
                except StopIteration as exc:
                    raise SourceValidationError(f"Empty required sheet: {contract.sheet_name}") from exc
                headers = tuple(str(value).strip() if value is not None else "" for value in raw_headers)
                if headers[:len(contract.required_headers)] != contract.required_headers:
                    raise SourceValidationError(
                        f"Header mismatch in {contract.sheet_name}: expected prefix "
                        f"{contract.required_headers}, got {headers}"
                    )
                if len(set(headers)) != len(headers):
                    raise SourceValidationError(f"Duplicate headers in {contract.sheet_name}")
                rows = []
                for values in iterator:
                    if values is None or all(value is None for value in values):
                        continue
                    padded = tuple(values) + (None,) * max(0, len(headers) - len(values))
                    rows.append({header: padded[index] for index, header in enumerate(headers) if header})
                loaded[contract.source_key] = SheetData(
                    source_key=contract.source_key,
                    sheet_name=contract.sheet_name,
                    headers=headers,
                    rows=tuple(rows),
                )
        finally:
            workbook.close()
        after = _sha256(source)
        if before != after:
            raise SourceValidationError("Source workbook changed during read; snapshot rejected")
        return WorkbookSnapshot(str(source), before, after, loaded)


def read_approved_sources(model_path: str | Path, opening_path: str | Path) -> tuple[WorkbookSnapshot, WorkbookSnapshot]:
    adapter = ReadOnlyExcelAdapter()
    return (
        adapter.read(model_path, MODEL_CONTRACTS),
        adapter.read(opening_path, OPENING_CONTRACTS),
    )
