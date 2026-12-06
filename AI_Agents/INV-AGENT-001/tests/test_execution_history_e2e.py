"""End-to-end test for two read-only executions and append-only history."""
from __future__ import annotations

import hashlib
import json
import sys
from datetime import datetime
from pathlib import Path

from openpyxl import Workbook
import pytest

from agents import orchestrator
from agents.inventory_agent.history import load_report, list_reports


MODEL_SHEETS = {
    "EstadosInventario": (
        ["EstadoInventarioID", "NombreEstado", "EsVendible", "Descripcion", "Activo"],
        [["DISP", "Disponible", "Sí", "Synthetic status", "Sí"]],
    ),
    "Ubicaciones": (
        ["UbicacionID", "NombreUbicacion", "TipoUbicacion", "Descripcion", "Activa", "HabilitaStockDisponible"],
        [["BOD-01", "Bodega sintética", "BODEGA", "Synthetic location", "Sí", "Sí"]],
    ),
    "TiposMovimiento": (
        ["TipoMovimientoID", "NombreMovimiento", "Naturaleza", "Descripcion"],
        [["MOV-011", "Saldo de apertura", "Entrada", "Synthetic opening movement"]],
    ),
    "Productos": (
        ["ProductoID", "SKU", "NombreProducto", "Descripcion", "CategoriaID", "UnidadMedidaID",
         "EstadoProducto", "ProductoPlantaID", "PresentacionComercial", "Marca", "CodigoBarras", "Observaciones"],
        [["PROD-001", "SYN-SKU-001", "Producto sintético", "No real", "CAT-01", "UN",
          "Activo", "PL-01", "Unidad", "Demo", "000001", "Fixture de prueba"]],
    ),
    "Responsables": (
        ["ResponsableID", "NombreCompleto", "Activo", "Observaciones"],
        [["RESP-001", "Responsable sintético", "Sí", "Fixture de prueba"]],
    ),
}


def _write_workbook(path: Path, sheets: dict[str, tuple[list, list]]) -> None:
    workbook = Workbook()
    workbook.remove(workbook.active)
    for name, (headers, rows) in sheets.items():
        sheet = workbook.create_sheet(name)
        sheet.append(headers)
        for row in rows:
            sheet.append(row)
    workbook.save(path)
    workbook.close()


def _synthetic_sources(tmp_path: Path) -> tuple[Path, Path]:
    model_path = tmp_path / "synthetic_model.xlsx"
    opening_path = tmp_path / "synthetic_opening.xlsx"
    _write_workbook(model_path, MODEL_SHEETS)
    _write_workbook(opening_path, {
        "Lotes_Apertura": (
            ["LoteID", "SKU", "FechaRecepcion", "FechaVencimiento", "ReferenciaRecepcionID",
             "Observaciones", "Activo", "ProveedorID", "LoteProveedor", "ReferenciaDetalleRecepcionID"],
            [["SYN-LOT-001", "SYN-SKU-001", datetime(2026, 11, 1), None, "SYN-REF-001",
              "Synthetic lot", "Sí", "SYN-PROV-001", "SUP-LOT-001", "SYN-REF-DET-001"]],
        ),
        "Movimientos_Apertura": (
            ["MovimientoID", "FechaHora", "TipoMovimientoID", "SKU", "LoteID", "EstadoInventarioID",
             "UbicacionID", "Cantidad", "EfectoStock", "ReferenciaID", "MovimientoRelacionadoID",
             "ResponsableID", "Observaciones", "UnidadMedidaID"],
            [["SYN-MOV-001", datetime(2026, 11, 17, 23, 59, 59), "MOV-011", "SYN-SKU-001",
              "SYN-LOT-001", "DISP", "BOD-01", 12.5, "Entrada", "SYN-ACT-001", None,
              "RESP-001", "Synthetic opening movement", "UN"]],
        ),
    })
    return model_path, opening_path


def _sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def test_two_cli_executions_are_read_only_and_append_only(tmp_path, monkeypatch, capsys):
    model_path, opening_path = _synthetic_sources(tmp_path)
    history_dir = tmp_path / "history"
    request_path = tmp_path / "request.json"
    request_path.write_text(json.dumps({
        "execution_id": "SYN-E2E-UNUSED",
        "scenario": "OPENING_BALANCE",
        "as_of": "2026-11-17T23:59:59-03:00",
        "sources": {"data_model": "synthetic", "opening_balance": "synthetic"},
        "source_manifest": {"sources": [
            {"name": "Synthetic data model", "version": "test", "source_key": "SYN_MODEL"},
            {"name": "Synthetic opening", "version": "test", "source_key": "SYN_OPENING"},
        ]},
    }, indent=2), encoding="utf-8")

    original_hashes = {str(path): _sha256(path) for path in (model_path, opening_path)}
    execution_ids = ("SYN-E2E-RUN-001", "SYN-E2E-RUN-002")
    for execution_id in execution_ids:
        monkeypatch.setattr(sys, "argv", [
            "orchestrator", "--input", str(request_path), "--execution-id", execution_id,
            "--model", str(model_path), "--opening", str(opening_path),
            "--history-dir", str(history_dir),
        ])
        assert orchestrator.main() == 0
        output = json.loads(capsys.readouterr().out)
        assert output["execution_id"] == execution_id
        assert output["history_persisted"] is True
        assert output["status"] == "COMPLETED"

    assert {str(path): _sha256(path) for path in (model_path, opening_path)} == original_hashes

    reports = list_reports(history_dir)
    assert [report.execution_id for report in reports] == list(execution_ids)
    for report in reports:
        assert report.execution_mode.value == "READ_ONLY"
        assert report.metrics.movement_count == 1
        assert report.metrics.position_count == 1
        assert report.metrics.physical_quantity_total == "12.5"
        assert report.metrics.available_quantity_total == "12.5"
        assert report.metrics.valuation_calculated is False
        assert len(report.positions) == 1
        assert report.positions[0].sku == "SYN-SKU-001"
        assert report.positions[0].physical_quantity == "12.5"
        assert all(source.read_only_verified is True for source in report.sources)
        assert report.sources[0].sha256_before == original_hashes[str(model_path)]
        assert report.sources[0].sha256_after == original_hashes[str(model_path)]
        assert report.sources[1].sha256_before == original_hashes[str(opening_path)]
        assert report.sources[1].sha256_after == original_hashes[str(opening_path)]

    for execution_id in execution_ids:
        monkeypatch.setattr(sys, "argv", [
            "orchestrator", "--history-dir", str(history_dir), "--history-get", execution_id,
        ])
        assert orchestrator.main() == 0
        retrieved = json.loads(capsys.readouterr().out)[0]
        assert retrieved["execution_id"] == execution_id
        assert load_report(history_dir, execution_id).execution_id == execution_id

    monkeypatch.setattr(sys, "argv", [
        "orchestrator", "--history-dir", str(history_dir), "--history-list",
    ])
    assert orchestrator.main() == 0
    listed = json.loads(capsys.readouterr().out)
    assert [item["execution_id"] for item in listed] == list(execution_ids)

    original_report = history_dir / f"{execution_ids[0]}.json"
    original_report_bytes = original_report.read_bytes()
    monkeypatch.setattr(sys, "argv", [
        "orchestrator", "--input", str(request_path), "--execution-id", execution_ids[0],
        "--model", str(model_path), "--opening", str(opening_path),
        "--history-dir", str(history_dir),
    ])
    with pytest.raises(FileExistsError, match="append-only"):
        orchestrator.main()
    assert original_report.read_bytes() == original_report_bytes
    assert len(list_reports(history_dir)) == 2
