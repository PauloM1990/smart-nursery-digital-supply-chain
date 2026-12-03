from datetime import datetime, timezone
from decimal import Decimal
from types import SimpleNamespace
import json
import sys
import pytest
from agents.inventory_agent.contracts import InventoryAgentInput
from agents.inventory_agent.history import list_reports, load_report, save_report, verify_history
from agents.inventory_agent.report import build_opening_execution_report


def make_report(execution_id="HISTORY-RUN-001", generated_at=None):
    request = InventoryAgentInput.model_validate({
        "execution_id": execution_id, "scenario": "OPENING_BALANCE",
        "as_of": "2026-11-17T23:59:59-03:00",
        "sources": {"data_model": "v1.5", "opening_balance": "v2.2"},
        "source_manifest": {"sources": [
            {"name": "Modelo de Datos", "version": "v1.5", "source_key": "MODEL"},
            {"name": "Saldo de Apertura", "version": "v2.2", "source_key": "OPENING"},
        ]},
    })
    snapshot = lambda digest: SimpleNamespace(path="private-source.xlsx", sha256_before=digest, sha256_after=digest)
    result = SimpleNamespace(
        movement_count=120, position_count=1,
        physical_quantity_total=Decimal("2.50"), available_quantity_total=Decimal("2.50"),
        positions=[SimpleNamespace(
            sku="SYN-SKU-001", lot_id="SYN-LOT-001", inventory_status_id="DISP",
            location_id="BOD-01", unit_of_measure_id="UN",
            physical_quantity=Decimal("2.50"), available_quantity=Decimal("2.50"),
        )],
    )
    return build_opening_execution_report(
        request, snapshot("a" * 64), snapshot("b" * 64), result,
        generated_at=generated_at or datetime(2026, 12, 2, tzinfo=timezone.utc),
    )


def test_save_and_load_report_without_source_paths(tmp_path):
    report = make_report()
    path = save_report(tmp_path / "history", report)
    loaded = load_report(tmp_path / "history", report.execution_id)
    assert path.name == "HISTORY-RUN-001.json"
    assert loaded.model_dump(mode="json") == report.model_dump(mode="json")
    assert "private-source.xlsx" not in path.read_text(encoding="utf-8")
    assert verify_history(tmp_path / "history")[0]["status"] == "VERIFIED"


def test_duplicate_execution_id_is_rejected_without_overwrite(tmp_path):
    report = make_report()
    save_report(tmp_path, report)
    path = tmp_path / f"{report.execution_id}.json"
    original = path.read_bytes()
    with pytest.raises(FileExistsError, match="append-only"):
        save_report(tmp_path, report)
    assert path.read_bytes() == original


def test_history_preserves_multiple_reports_and_orders_by_generation(tmp_path):
    first = make_report("HISTORY-RUN-002", datetime(2026, 12, 2, 12, tzinfo=timezone.utc))
    second = make_report("HISTORY-RUN-001", datetime(2026, 12, 2, 11, tzinfo=timezone.utc))
    save_report(tmp_path, first)
    save_report(tmp_path, second)
    assert [x.execution_id for x in list_reports(tmp_path)] == ["HISTORY-RUN-001", "HISTORY-RUN-002"]


def test_missing_report_and_invalid_execution_id_are_rejected(tmp_path):
    with pytest.raises(FileNotFoundError):
        load_report(tmp_path, "MISSING-RUN")
    with pytest.raises(ValueError, match="execution_id"):
        load_report(tmp_path, "../outside")


def test_invalid_execution_id_does_not_create_history_directory(tmp_path):
    with pytest.raises(ValueError, match="execution_id"):
        save_report(tmp_path / "must-not-exist", make_report("../escape"))
    assert not (tmp_path / "must-not-exist").exists()


def test_empty_history_lists_as_empty(tmp_path):
    assert list_reports(tmp_path / "not-created") == []


def test_corrupt_history_entry_fails_validation(tmp_path):
    (tmp_path / "broken.json").write_text('{"execution_id":', encoding="utf-8")
    with pytest.raises(ValueError):
        list_reports(tmp_path)


def test_cli_lists_and_gets_reports(tmp_path, monkeypatch, capsys):
    from agents import orchestrator
    report = make_report()
    save_report(tmp_path, report)
    monkeypatch.setattr(sys, "argv", ["orchestrator", "--history-dir", str(tmp_path), "--history-list"])
    assert orchestrator.main() == 0
    assert json.loads(capsys.readouterr().out)[0]["execution_id"] == report.execution_id
    monkeypatch.setattr(sys, "argv", ["orchestrator", "--history-dir", str(tmp_path), "--history-get", report.execution_id])
    assert orchestrator.main() == 0
    assert json.loads(capsys.readouterr().out)[0]["execution_id"] == report.execution_id


def test_cli_execution_id_override_is_used_for_contract_validation(tmp_path, monkeypatch, capsys):
    from agents import orchestrator
    request = {
        "execution_id": "ORIGINAL-ID", "scenario": "OPENING_BALANCE",
        "as_of": "2026-11-17T23:59:59-03:00",
        "sources": {"data_model": "v1.5"},
        "source_manifest": {"sources": [{"name": "Model", "version": "v1.5", "source_key": "MODEL"}]},
    }
    input_file = tmp_path / "request.json"
    input_file.write_text(json.dumps(request), encoding="utf-8")
    monkeypatch.setattr(sys, "argv", [
        "orchestrator", "--input", str(input_file), "--execution-id", "OVERRIDE-ID"
    ])
    assert orchestrator.main() == 0
    assert json.loads(capsys.readouterr().out)["execution_id"] == "OVERRIDE-ID"


def test_modified_report_payload_is_detected(tmp_path):
    report = make_report()
    path = save_report(tmp_path, report)
    envelope = json.loads(path.read_text(encoding="utf-8"))
    envelope["report"]["metrics"]["movement_count"] = 999
    path.write_text(json.dumps(envelope), encoding="utf-8")
    result = verify_history(tmp_path)
    assert result[0]["status"] == "CORRUPT"
    assert "SHA-256" in result[0]["detail"]
    with pytest.raises(ValueError, match="SHA-256"):
        load_report(tmp_path, report.execution_id)


def test_legacy_report_is_readable_but_flagged_unchecked(tmp_path):
    report = make_report()
    path = tmp_path / f"{report.execution_id}.json"
    path.write_text(json.dumps(report.model_dump(mode="json")), encoding="utf-8")
    assert load_report(tmp_path, report.execution_id).execution_id == report.execution_id
    assert verify_history(tmp_path)[0]["status"] == "LEGACY_UNCHECKSUMMED"


def test_history_check_cli_reports_corruption_without_modifying_files(tmp_path, monkeypatch, capsys):
    from agents import orchestrator
    report = make_report()
    path = save_report(tmp_path, report)
    original = path.read_bytes()
    data = json.loads(original)
    data["report"]["metrics"]["movement_count"] = 777
    path.write_text(json.dumps(data), encoding="utf-8")
    damaged = path.read_bytes()
    monkeypatch.setattr(sys, "argv", ["orchestrator", "--history-dir", str(tmp_path), "--history-check"])
    assert orchestrator.main() == 1
    output = json.loads(capsys.readouterr().out)
    assert output[0]["status"] == "CORRUPT"
    assert path.read_bytes() == damaged
