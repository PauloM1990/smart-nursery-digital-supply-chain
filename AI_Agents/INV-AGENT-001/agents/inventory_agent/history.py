"""Append-only local storage with SHA-256 integrity checks for execution reports."""
import hashlib
import hmac
import json
import re
from pathlib import Path

from .contracts import ExecutionReport

_EXECUTION_ID = re.compile(r"^[A-Za-z0-9][A-Za-z0-9._-]{0,127}$")
_HISTORY_FORMAT_VERSION = 1


def _report_path(history_dir: str | Path, execution_id: str) -> Path:
    if not _EXECUTION_ID.fullmatch(execution_id):
        raise ValueError("execution_id contains unsupported characters or exceeds 128 characters")
    return Path(history_dir) / f"{execution_id}.json"


def _canonical_report(report_data: dict) -> bytes:
    return json.dumps(
        report_data, ensure_ascii=False, sort_keys=True, separators=(",", ":")
    ).encode("utf-8")


def _decode_report(path: Path) -> tuple[ExecutionReport, str]:
    raw = json.loads(path.read_text(encoding="utf-8"))
    if isinstance(raw, dict) and "history_format_version" in raw:
        if raw.get("history_format_version") != _HISTORY_FORMAT_VERSION:
            raise ValueError(f"Unsupported history format version in {path.name}")
        if set(raw) != {"history_format_version", "report_sha256", "report"}:
            raise ValueError(f"Invalid history envelope fields in {path.name}")
        report_data = raw["report"]
        expected = raw["report_sha256"]
        if not isinstance(report_data, dict) or not isinstance(expected, str):
            raise ValueError(f"Invalid history envelope in {path.name}")
        actual = hashlib.sha256(_canonical_report(report_data)).hexdigest()
        if not hmac.compare_digest(actual, expected):
            raise ValueError(f"SHA-256 integrity check failed for {path.name}")
        report = ExecutionReport.model_validate(report_data)
        return report, "VERIFIED"
    # Backward compatibility: earlier history files stored the report JSON directly.
    return ExecutionReport.model_validate(raw), "LEGACY_UNCHECKSUMMED"


def save_report(history_dir: str | Path, report: ExecutionReport) -> Path:
    """Create one checksummed report file; duplicate execution IDs are rejected."""
    destination = _report_path(history_dir, report.execution_id)
    destination.parent.mkdir(parents=True, exist_ok=True)
    report_data = report.model_dump(mode="json")
    envelope = {
        "history_format_version": _HISTORY_FORMAT_VERSION,
        "report_sha256": hashlib.sha256(_canonical_report(report_data)).hexdigest(),
        "report": report_data,
    }
    serialized = json.dumps(envelope, ensure_ascii=False, indent=2) + "\n"
    try:
        with destination.open("x", encoding="utf-8", newline="\n") as stream:
            stream.write(serialized)
    except FileExistsError as exc:
        raise FileExistsError(
            f"Execution report already exists for execution_id={report.execution_id!r}; history is append-only"
        ) from exc
    return destination


def load_report(history_dir: str | Path, execution_id: str) -> ExecutionReport:
    """Load and validate a stored report, verifying its checksum when available."""
    path = _report_path(history_dir, execution_id)
    if not path.is_file():
        raise FileNotFoundError(f"No execution report found for execution_id={execution_id!r}")
    report, _integrity = _decode_report(path)
    if report.execution_id != execution_id:
        raise ValueError(
            f"execution_id mismatch: filename requests {execution_id!r}, report contains {report.execution_id!r}"
        )
    return report


def verify_history(history_dir: str | Path) -> list[dict[str, str]]:
    """Inspect every JSON entry without modifying it; report valid, legacy, or corrupt files."""
    directory = Path(history_dir)
    if not directory.exists():
        return []
    results: list[dict[str, str]] = []
    for path in sorted(directory.glob("*.json")):
        if not path.is_file():
            continue
        try:
            report, integrity = _decode_report(path)
            if path.stem != report.execution_id:
                raise ValueError(
                    f"filename ID {path.stem!r} does not match report ID {report.execution_id!r}"
                )
            results.append({
                "file": path.name,
                "execution_id": report.execution_id,
                "status": integrity,
                "detail": "Checksum verified" if integrity == "VERIFIED" else "Legacy report; no stored checksum",
            })
        except Exception as exc:
            results.append({
                "file": path.name,
                "execution_id": path.stem,
                "status": "CORRUPT",
                "detail": f"{type(exc).__name__}: {exc}",
            })
    return results


def list_reports(history_dir: str | Path) -> list[ExecutionReport]:
    """Return all valid stored reports ordered by generation time and ID."""
    directory = Path(history_dir)
    if not directory.exists():
        return []
    reports = [load_report(directory, path.stem) for path in directory.glob("*.json") if path.is_file()]
    return sorted(reports, key=lambda item: (item.generated_at, item.execution_id))
