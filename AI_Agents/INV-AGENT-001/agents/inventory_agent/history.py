"""Append-only local storage for read-only Inventory Agent execution reports."""
import json
import re
from pathlib import Path

from .contracts import ExecutionReport

_EXECUTION_ID = re.compile(r"^[A-Za-z0-9][A-Za-z0-9._-]{0,127}$")


def _report_path(history_dir: str | Path, execution_id: str) -> Path:
    if not _EXECUTION_ID.fullmatch(execution_id):
        raise ValueError("execution_id contains unsupported characters or exceeds 128 characters")
    return Path(history_dir) / f"{execution_id}.json"


def save_report(history_dir: str | Path, report: ExecutionReport) -> Path:
    """Create one immutable report file; duplicate execution IDs are rejected."""
    directory = Path(history_dir)
    directory.mkdir(parents=True, exist_ok=True)
    destination = _report_path(directory, report.execution_id)
    serialized = json.dumps(report.model_dump(mode="json"), ensure_ascii=False, indent=2) + "\n"
    try:
        with destination.open("x", encoding="utf-8", newline="\n") as stream:
            stream.write(serialized)
    except FileExistsError as exc:
        raise FileExistsError(
            f"Execution report already exists for execution_id={report.execution_id!r}; history is append-only"
        ) from exc
    return destination


def load_report(history_dir: str | Path, execution_id: str) -> ExecutionReport:
    """Load and validate a previously stored report without changing it."""
    path = _report_path(history_dir, execution_id)
    if not path.is_file():
        raise FileNotFoundError(f"No execution report found for execution_id={execution_id!r}")
    return ExecutionReport.model_validate_json(path.read_text(encoding="utf-8"))


def list_reports(history_dir: str | Path) -> list[ExecutionReport]:
    """Return all valid stored reports ordered by generation time and ID."""
    directory = Path(history_dir)
    if not directory.exists():
        return []
    reports = [
        ExecutionReport.model_validate_json(path.read_text(encoding="utf-8"))
        for path in directory.glob("*.json")
        if path.is_file()
    ]
    return sorted(reports, key=lambda item: (item.generated_at, item.execution_id))
