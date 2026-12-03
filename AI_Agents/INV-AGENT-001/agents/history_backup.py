"""Standalone administrative backup utility for Execution History.

This module is intentionally separate from the read-only inventory agent.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import shutil
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

from agents.inventory_agent.history import verify_history

_MANIFEST_VERSION = 1
_BACKUP_ID = re.compile(r"^backup_\\d{8}T\\d{6}Z$")
_SHA256 = re.compile(r"^[0-9a-f]{64}$")


def _sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def _utc(value: datetime | None = None) -> datetime:
    value = value or datetime.now(timezone.utc)
    if value.tzinfo is None or value.utcoffset() is None:
        raise ValueError("created_at must include an explicit timezone")
    return value.astimezone(timezone.utc)


def _inside(child: Path, parent: Path) -> bool:
    try:
        child.relative_to(parent)
        return True
    except ValueError:
        return False


def _validate_locations(source_dir: Path, backup_root: Path) -> None:
    source = source_dir.resolve()
    target = backup_root.resolve()
    if source == target or _inside(target, source) or _inside(source, target):
        raise ValueError("source_dir and backup_root must be separate, non-nested locations")
    if not source.is_dir():
        raise NotADirectoryError(f"History source directory does not exist: {source}")


def _history_statuses(source_dir: Path) -> dict[str, str]:
    return {item["file"]: item["status"] for item in verify_history(source_dir)}


def _json_bytes(value: dict[str, Any]) -> bytes:
    return (json.dumps(value, ensure_ascii=False, sort_keys=True, indent=2) + "\\n").encode("utf-8")


def verify_backup(backup_dir: str | Path) -> dict[str, Any]:
    """Verify manifest, exact file set, byte sizes and SHA-256 without modifying data."""
    root = Path(backup_dir)
    manifest_path = root / "manifest.json"
    manifest_hash_path = root / "manifest.sha256"
    if not root.is_dir():
        raise NotADirectoryError(f"Backup directory does not exist: {root}")
    manifest_bytes = manifest_path.read_bytes()
    expected_manifest_hash = manifest_hash_path.read_text(encoding="ascii").strip()
    actual_manifest_hash = _sha256(manifest_bytes)
    if not _SHA256.fullmatch(expected_manifest_hash) or expected_manifest_hash != actual_manifest_hash:
        raise ValueError("Manifest SHA-256 verification failed")

    manifest = json.loads(manifest_bytes.decode("utf-8"))
    required = {"manifest_version", "backup_id", "created_at", "agent_id", "backup_scope",
                "source_label", "files", "file_count", "operator"}
    if not isinstance(manifest, dict) or set(manifest) != required:
        raise ValueError("Invalid manifest fields")
    if manifest["manifest_version"] != _MANIFEST_VERSION:
        raise ValueError("Unsupported manifest version")
    backup_id = manifest["backup_id"]
    if not isinstance(backup_id, str) or not _BACKUP_ID.fullmatch(backup_id):
        raise ValueError("Invalid backup_id")
    if root.name != backup_id:
        raise ValueError("Backup directory name does not match backup_id")
    entries = manifest["files"]
    if not isinstance(entries, list) or manifest["file_count"] != len(entries):
        raise ValueError("Invalid manifest file_count")

    expected: dict[str, dict[str, Any]] = {}
    for entry in entries:
        if not isinstance(entry, dict) or set(entry) != {"path", "size_bytes", "sha256", "history_status"}:
            raise ValueError("Invalid file entry in manifest")
        relative = entry["path"]
        if not isinstance(relative, str) or not relative.startswith("reports/") or Path(relative).name != relative[8:] or relative in expected:
            raise ValueError(f"Invalid or duplicate manifest path: {relative!r}")
        if not isinstance(entry["size_bytes"], int) or entry["size_bytes"] < 0:
            raise ValueError(f"Invalid size for {relative}")
        if not isinstance(entry["sha256"], str) or not _SHA256.fullmatch(entry["sha256"]):
            raise ValueError(f"Invalid SHA-256 for {relative}")
        if entry["history_status"] not in {"VERIFIED", "LEGACY_UNCHECKSUMMED", "CORRUPT"}:
            raise ValueError(f"Invalid history status for {relative}")
        expected[relative] = entry

    reports_dir = root / "reports"
    if not reports_dir.is_dir():
        raise ValueError("Backup reports directory is missing")
    actual_paths = set()
    for path in reports_dir.iterdir():
        if path.is_symlink() or not path.is_file() or path.suffix.lower() != ".json":
            raise ValueError(f"Unexpected entry in reports directory: {path.name}")
        actual_paths.add(f"reports/{path.name}")
    if actual_paths != set(expected):
        missing = sorted(set(expected) - actual_paths)
        additional = sorted(actual_paths - set(expected))
        raise ValueError(f"Backup file set mismatch; missing={missing}, additional={additional}")

    checks = []
    for relative in sorted(expected):
        path = root / relative
        data = path.read_bytes()
        item = expected[relative]
        if len(data) != item["size_bytes"] or _sha256(data) != item["sha256"]:
            raise ValueError(f"File integrity verification failed: {relative}")
        checks.append({"path": relative, "status": "VERIFIED", "history_status": item["history_status"]})

    contains_corrupt = any(item["history_status"] == "CORRUPT" for item in entries)
    return {
        "backup_id": backup_id,
        "integrity_status": "VERIFIED_WITH_CORRUPT_HISTORY" if contains_corrupt else "VERIFIED",
        "file_count": len(entries),
        "files": checks,
        "contains_corrupt_history": contains_corrupt,
    }


def create_backup(
    source_dir: str | Path,
    backup_root: str | Path,
    *,
    created_at: datetime | None = None,
    operator: str = "project_owner",
) -> Path:
    """Create a byte-preserving backup; never writes to or removes source files."""
    source = Path(source_dir)
    destination_root = Path(backup_root)
    _validate_locations(source, destination_root)
    if not operator.strip():
        raise ValueError("operator must not be empty")

    timestamp = _utc(created_at)
    backup_id = "backup_" + timestamp.strftime("%Y%m%dT%H%M%SZ")
    destination_root.mkdir(parents=True, exist_ok=True)
    _validate_locations(source, destination_root)
    staging_root = destination_root / "_staging"
    staging_root.mkdir(exist_ok=True)
    staging = staging_root / f"{backup_id}.partial"
    final = destination_root / timestamp.strftime("%Y") / timestamp.strftime("%m") / timestamp.strftime("%d") / backup_id
    if staging.exists() or final.exists():
        raise FileExistsError(f"Backup already exists: {backup_id}")
    staging.mkdir()
    reports = staging / "reports"
    reports.mkdir()

    try:
        statuses = _history_statuses(source)
        source_files = sorted(source.glob("*.json"), key=lambda item: item.name)
        entries = []
        for original in source_files:
            if original.is_symlink() or not original.is_file():
                raise ValueError(f"Symbolic links and non-regular files are not supported: {original.name}")
            before = original.stat()
            original_bytes = original.read_bytes()
            target = reports / original.name
            with target.open("xb") as stream:
                stream.write(original_bytes)
                stream.flush()
                os.fsync(stream.fileno())
            after_bytes = original.read_bytes()
            after = original.stat()
            if original_bytes != after_bytes or before.st_size != after.st_size or before.st_mtime_ns != after.st_mtime_ns:
                raise RuntimeError(f"Source changed during backup: {original.name}")
            entries.append({
                "path": f"reports/{original.name}",
                "size_bytes": len(original_bytes),
                "sha256": _sha256(original_bytes),
                "history_status": statuses.get(original.name, "CORRUPT"),
            })

        manifest = {
            "manifest_version": _MANIFEST_VERSION,
            "backup_id": backup_id,
            "created_at": timestamp.isoformat().replace("+00:00", "Z"),
            "agent_id": "INV-AGENT-001",
            "backup_scope": "execution_history_json",
            "source_label": "primary_execution_history",
            "files": entries,
            "file_count": len(entries),
            "operator": operator.strip(),
        }
        manifest_bytes = _json_bytes(manifest)
        (staging / "manifest.json").write_bytes(manifest_bytes)
        (staging / "manifest.sha256").write_text(_sha256(manifest_bytes) + "\\n", encoding="ascii")

        verification = verify_backup(staging.rename(destination_root / "_staging" / f"{backup_id}"))
        verification["verified_at"] = datetime.now(timezone.utc).isoformat().replace("+00:00", "Z")
        (staging_root / f"{backup_id}.partial" / "verification.json").write_bytes(_json_bytes(verification))
        completed_staging = staging_root / f"{backup_id}.partial"
        final.parent.mkdir(parents=True, exist_ok=True)
        completed_staging.rename(final)
        return final
    except Exception:
        # Preserve the partial directory as evidence; never clean up automatically.
        raise


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Administrative Execution History backup utility")
    subparsers = parser.add_subparsers(dest="command", required=True)
    create_parser = subparsers.add_parser("create", help="Create a verified backup")
    create_parser.add_argument("--source-dir", required=True)
    create_parser.add_argument("--backup-root", required=True)
    create_parser.add_argument("--operator", default="project_owner")
    verify_parser = subparsers.add_parser("verify", help="Verify an existing backup")
    verify_parser.add_argument("--backup-dir", required=True)
    args = parser.parse_args(argv)
    if args.command == "create":
        path = create_backup(args.source_dir, args.backup_root, operator=args.operator)
        print(json.dumps({"backup_path": str(path)}, ensure_ascii=False, indent=2))
    else:
        print(json.dumps(verify_backup(args.backup_dir), ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
