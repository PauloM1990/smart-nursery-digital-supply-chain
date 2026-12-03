from datetime import datetime, timezone
from decimal import Decimal
from types import SimpleNamespace

import pytest

from agents.inventory_agent.contracts import InventoryAgentInput
from agents.inventory_agent.history import list_reports, load_report, save_report
from agents.inventory_agent.report import build_opening_execution_report


def make_report(execution_id="HISTORY-RUN-001"):
    request = InventoryAgentInput.model_validate({
        "execution_id": execution_id,
        "scenario": "OPENING_BALANCE",
        "as_of": "2026-11-17T23:59:59-03:00",
        "sources": {"data_model": "v1.5", "opening_balance": "v2.2"},
        "source_manifest": {"sources": [
            {"name": "Modelo de Datos", "version": "v1.5", "source_key": "MODEL"},
            {"name": "Saldo de Apertura", "version": "v2.2", "source_key": "OPENING"},
        ]},
    })
    snapshot = lambda digest: SimpleNamespace(
        path="private-source.xlsx", sha256_before=digest, sha256_after=digest
    )
    result = SimpleNamespace(
        movement_count=120, position_count=1,
        physical_quantity_total=Decimal("2.50"),
        available_quantity_total=Decimal("2.50"),
        positions=[SimpleNamespace(
            sku="SYN-SKU-001", lot_id="SYN-LOT-001", inventory_status_id="DISP",
            location_id="BOD-01", unit_of_measure_id="UN",
            physical_quantity=Decimal("2.50"), available_quantity=Decimal("2.50"),
        )],
    )
    return build_opening_execution_report(
        request, snapshot("a" * 64), snapshot("b" * 64), result,
        generated_at=datetime(2026, 12, 2, tzinfo=timezone.utc),
    )


def test_save_and_load_report_without_source_paths(tmp_path):
    report = make_report()
    saved_path = save_report(tmp_path / "history", report)
    loaded = load_report(tmp_path / "history", report.execution_id)
    assert saved_path.name == "HISTORY-RUN-001.json"
    assert loaded.model_dump(mode="json") == report.model_dump(mode="json")
    assert "private-source.xlsx" not in saved_path.read_text(encoding="utf-8")


def test_duplicate_execution_id_is_rejected_without_overwrite(tmp_path):
    report = make_report()
    save_report(tmp_path, report)
    path = tmp_path / f"{report.execution_id}.json"
    original = path.read_bytes()
    with pytest.raises(FileExistsError, match="append-only"):
        save_report(tmp_path, report)
    assert path.read_bytes() == original


def test_history_preserves_multiple_reports_and_lists_them(tmp_path):
    first = make_report("HISTORY-RUN-001")
    second = make_report("HISTORY-RUN-002")
    save_report(tmp_path, first)
    save_report(tmp_path, second)
    reports = list_reports(tmp_path)
    assert [item.execution_id for item in reports] == ["HISTORY-RUN-001", "HISTORY-RUN-002"]
    assert load_report(tmp_path, "HISTORY-RUN-001").execution_id == "HISTORY-RUN-001"


def test_missing_report_and_invalid_execution_id_are_rejected(tmp_path):
    with pytest.raises(FileNotFoundError):
        load_report(tmp_path, "MISSING-RUN")
    with pytest.raises(ValueError, match="execution_id"):
        load_report(tmp_path, "../outside")
