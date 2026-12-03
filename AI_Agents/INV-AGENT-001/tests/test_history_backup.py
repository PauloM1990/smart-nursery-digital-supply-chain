from datetime import datetime, timezone
import hashlib
import json

import pytest

from agents.history_backup import create_backup, verify_backup


STAMP = datetime(2026, 12, 2, 12, 30, 0, tzinfo=timezone.utc)


def test_backup_preserves_corrupt_json_bytes_and_source(tmp_path):
    source = tmp_path / "history"
    source.mkdir()
    payload = b'{"intentionally":"not-an-execution-report"}\\n'
    (source / "broken.json").write_bytes(payload)
    (source / "notes.txt").write_text("ignored", encoding="utf-8")
    before = hashlib.sha256((source / "broken.json").read_bytes()).hexdigest()

    backup = create_backup(source, tmp_path / "backups", created_at=STAMP)

    assert (backup / "reports" / "broken.json").read_bytes() == payload
    assert hashlib.sha256((source / "broken.json").read_bytes()).hexdigest() == before
    manifest = json.loads((backup / "manifest.json").read_text(encoding="utf-8"))
    assert manifest["file_count"] == 1
    assert manifest["files"][0]["history_status"] == "CORRUPT"
    result = verify_backup(backup)
    assert result["integrity_status"] == "VERIFIED_WITH_CORRUPT_HISTORY"
    assert result["contains_corrupt_history"] is True
    assert (backup / "verification.json").is_file()


def test_verify_detects_missing_additional_and_tampered_files(tmp_path):
    source = tmp_path / "history"
    source.mkdir()
    (source / "one.json").write_bytes(b"bad-json")
    backup = create_backup(source, tmp_path / "backups", created_at=STAMP)

    copied = backup / "reports" / "one.json"
    original = copied.read_bytes()
    copied.write_bytes(b"changed")
    with pytest.raises(ValueError, match="integrity"):
        verify_backup(backup)

    copied.write_bytes(original)
    copied.unlink()
    with pytest.raises(ValueError, match="file set mismatch"):
        verify_backup(backup)

    copied.write_bytes(original)
    (backup / "reports" / "unexpected.json").write_bytes(b"{}")
    with pytest.raises(ValueError, match="file set mismatch"):
        verify_backup(backup)


def test_backup_rejects_nested_locations_and_duplicate_timestamp(tmp_path):
    source = tmp_path / "history"
    source.mkdir()
    (source / "one.json").write_text("{}", encoding="utf-8")
    backup_root = tmp_path / "backups"

    with pytest.raises(ValueError, match="separate"):
        create_backup(source, source / "backups", created_at=STAMP)

    create_backup(source, backup_root, created_at=STAMP)
    with pytest.raises(FileExistsError):
        create_backup(source, backup_root, created_at=STAMP)


def test_backup_requires_timezone_aware_timestamp(tmp_path):
    source = tmp_path / "history"
    source.mkdir()
    with pytest.raises(ValueError, match="timezone"):
        create_backup(source, tmp_path / "backups", created_at=datetime(2026, 12, 2))
