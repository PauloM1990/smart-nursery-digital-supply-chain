from dataclasses import replace
from datetime import datetime
from decimal import Decimal
from hashlib import sha256
import json
from pathlib import Path
import subprocess
import sys

from openpyxl import load_workbook
import pytest

from agents.inventory_agent.agent import InventoryAgent
from agents.inventory_agent.contracts import ExecutionReport
from agents.inventory_agent.excel_adapter import read_approved_sources
from agents.inventory_agent.history import load_report, verify_history
from agents.inventory_agent.reconstruction import ReconstructionError, reconstruct_opening_balance

AGENT_DIR = Path(__file__).resolve().parents[1]
ROOT = AGENT_DIR.parents[1]
MODEL = ROOT / "Excel/Modelo_de_Datos_Aprobado_v1.5.xlsx"
OPENING = ROOT / "Excel/Supply_Chain_Control_Plus_INV-003_Saldo_de_Apertura_v2.2_ACTUALIZADO.xlsx"


@pytest.fixture
def payload():
    return json.loads((AGENT_DIR / "examples/opening_balance_request.json").read_text())


def test_documented_cli_reports_opening():
    run = subprocess.run(
        [sys.executable, "-m", "agents.orchestrator", "--model", str(MODEL), "--opening", str(OPENING)],
        cwd=AGENT_DIR, capture_output=True, text=True,
    )
    assert run.returncode == 0, run.stderr
    report = json.loads(run.stdout)
    assert report["metrics"]["position_count"] == 118
    assert [s["source_key"] for s in report["sources"]] == ["DATA_MODEL_V1_5", "INV_003_V2_2"]
    assert all(s["read_only_verified"] for s in report["sources"])


@pytest.fixture
def two_sources(payload):
    sources = payload["source_manifest"]["sources"]
    sources[:] = [sources[0], sources[2]]
    return payload


def test_manifest_order_does_not_relabel_hashes(two_sources):
    agent = InventoryAgent()
    first = agent.execute_opening_balance_report(two_sources, MODEL, OPENING)
    two_sources["source_manifest"]["sources"].reverse()
    second = agent.execute_opening_balance_report(two_sources, MODEL, OPENING)
    assert second.sources == first.sources
    assert {source.source_key: source.sha256_before for source in second.sources} == {
        "DATA_MODEL_V1_5": sha256(MODEL.read_bytes()).hexdigest(),
        "INV_003_V2_2": sha256(OPENING.read_bytes()).hexdigest(),
    }


@pytest.mark.parametrize("change", ["duplicate", "alias", "missing"])
def test_invalid_manifest_roles(two_sources, change):
    sources = two_sources["source_manifest"]["sources"]
    if change == "duplicate":
        sources.append(sources[0])
    elif change == "alias":
        sources.append(dict(sources[0], source_key="MODEL"))
    else:
        sources[1]["source_key"] = "INV_003_UNKNOWN"
    with pytest.raises(ValueError, match="Duplicate|Multiple|Missing"):
        InventoryAgent().execute_opening_balance_report(two_sources, MODEL, OPENING)


@pytest.mark.parametrize("local,utc", [
    ("2026-11-17T23:59:59-03:00", "2026-11-18T02:59:59+00:00"),
    ("2026-07-17T23:59:59-04:00", "2026-07-18T03:59:59+00:00"),
])
def test_equivalent_cutoffs_and_inclusive_boundary(local, utc):
    model, opening = read_approved_sources(MODEL, OPENING)
    cutoff = datetime.fromisoformat(local)
    table = opening.sheets["opening_movements"]
    row = dict(table.rows[0], FechaHora=cutoff.replace(tzinfo=None))
    future = dict(row, MovimientoID="SYN-FUTURE", FechaHora=row["FechaHora"].replace(microsecond=1))
    opening = replace(opening, sheets=opening.sheets | {"opening_movements": replace(table, rows=(row, future))})
    assert [reconstruct_opening_balance(model, opening, dt).movement_count
            for dt in (cutoff, datetime.fromisoformat(utc))] == [1, 1]


def test_mixed_unit_report_and_engine(two_sources):
    agent = InventoryAgent()
    result = agent.execute_opening_balance(two_sources, MODEL, OPENING)
    report = agent.execute_opening_balance_report(two_sources, MODEL, OPENING)
    assert result.physical_quantity_total is None
    assert result.available_quantity_total is None
    assert report.report_version == "1.1"
    metrics = report.metrics.model_dump()
    assert metrics["physical_quantity_total"] is None
    assert metrics["available_quantity_total"] is None
    assert metrics["totals_by_unit"] == {
        "UM-UN": {"physical_quantity": "2502", "available_quantity": "1978"},
        "UM-L": {"physical_quantity": "229.08", "available_quantity": "229.08"},
        "UM-KG": {"physical_quantity": "47.89", "available_quantity": "47.89"},
    }
    assert ExecutionReport.model_validate_json(report.model_dump_json()) == report


def test_release_has_python_test_workflow():
    workflow = ROOT / ".github/workflows/python-tests.yml"
    text = workflow.read_text()
    assert all(token in text for token in ("-m pytest", "test_oc009.py", "3.10", "3.12"))


@pytest.mark.parametrize("wall_time", [datetime(2026, 4, 4, 23, 30), datetime(2026, 9, 6, 0, 30)])
def test_ambiguous_or_nonexistent_santiago_timestamp_is_rejected(wall_time):
    model, opening = read_approved_sources(MODEL, OPENING)
    table = opening.sheets["opening_movements"]
    row = dict(table.rows[0], FechaHora=wall_time)
    opening = replace(opening, sheets=opening.sheets | {"opening_movements": replace(table, rows=(row,))})
    with pytest.raises(ReconstructionError, match="ambiguous or nonexistent FechaHora"):
        reconstruct_opening_balance(model, opening, datetime.fromisoformat("2026-11-18T03:00:00+00:00"))


@pytest.mark.parametrize("wrapped", [False, True])
def test_version_1_0_history_is_readable_without_rewriting(tmp_path, two_sources, wrapped):
    report = InventoryAgent().execute_opening_balance_report(two_sources, MODEL, OPENING)
    legacy = report.model_dump(mode="json")
    legacy["report_version"] = "1.0"
    legacy["metrics"].pop("totals_by_unit")
    legacy["metrics"]["physical_quantity_total"] = "2778.97"
    legacy["metrics"]["available_quantity_total"] = "2254.97"
    canonical = json.dumps(legacy, sort_keys=True, ensure_ascii=False, separators=(",", ":")).encode()
    document = {
        "history_format_version": 1, "report_sha256": sha256(canonical).hexdigest(), "report": legacy,
    } if wrapped else legacy
    dest = tmp_path / f"{report.execution_id}.json"
    raw = json.dumps(document).encode()
    dest.write_bytes(raw)

    actual = load_report(tmp_path, report.execution_id)
    assert actual.report_version == "1.0"
    assert actual.metrics.totals_by_unit is None
    assert actual.metrics.physical_quantity_total == "2778.97"
    assert verify_history(tmp_path)[0]["status"] == ("VERIFIED" if wrapped else "LEGACY_UNCHECKSUMMED")
    assert dest.read_bytes() == raw


def test_opening_reconciles_all_positions_to_inv003(payload):
    def sheet_rows(book, name):
        rows = iter(book[name].values)
        headers = next(rows)
        return [dict(zip(headers, row)) for row in rows if any(cell is not None for cell in row)]

    master = load_workbook(MODEL, read_only=True, data_only=True)
    reference = load_workbook(OPENING, read_only=True, data_only=True)
    try:
        statuses = {r["EstadoInventarioID"]: r["EsVendible"] for r in sheet_rows(master, "EstadosInventario")}
        locations = {r["UbicacionID"]: r["HabilitaStockDisponible"] for r in sheet_rows(master, "Ubicaciones")}
        consolidated = sheet_rows(reference, "Mov_Apertura_Consolidados")
    finally:
        reference.close()
        master.close()

    expected = {}
    for row in consolidated:
        key = tuple(row[field] for field in ("SKU", "LoteID", "EstadoInventarioID", "UbicacionID", "UnidadMedidaID"))
        quantity = Decimal(str(row["CantidadConsolidada"]))
        sellable = str(statuses[key[2]]).casefold() in {"sí", "si"}
        enabled = str(locations[key[3]]).casefold() in {"sí", "si"}
        expected[key] = (quantity, quantity if sellable and enabled else Decimal(0))

    result = InventoryAgent().execute_opening_balance(payload, MODEL, OPENING)
    actual = {
        (p.sku, p.lot_id, p.inventory_status_id, p.location_id, p.unit_of_measure_id):
            (p.physical_quantity, p.available_quantity)
        for p in result.positions
    }
    assert result.movement_count == 120
    assert len(consolidated) == len(expected) == len(actual) == result.position_count == 118
    assert actual == expected
