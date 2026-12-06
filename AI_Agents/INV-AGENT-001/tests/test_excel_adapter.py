from openpyxl import Workbook
import pytest

from agents.inventory_agent.excel_adapter import (
    ReadOnlyExcelAdapter, SheetContract, SourceValidationError,
)


def make_workbook(path, headers, rows=()):
    workbook = Workbook()
    sheet = workbook.active
    sheet.title = "Expected"
    sheet.append(headers)
    for row in rows:
        sheet.append(row)
    workbook.save(path)


def test_reads_rows_without_changing_source(tmp_path):
    path = tmp_path / "source.xlsx"
    make_workbook(path, ["ID", "Quantity"], [(1, 4), (2, 0)])
    contract = (SheetContract("records", "Expected", ("ID", "Quantity")),)
    snapshot = ReadOnlyExcelAdapter().read(path, contract)
    assert len(snapshot.sheets["records"].rows) == 2
    assert snapshot.sheets["records"].rows[0] == {"ID": 1, "Quantity": 4}
    assert snapshot.sha256_before == snapshot.sha256_after


def test_rejects_missing_sheet(tmp_path):
    path = tmp_path / "source.xlsx"
    make_workbook(path, ["ID"])
    contract = (SheetContract("records", "NotThere", ("ID",)),)
    with pytest.raises(SourceValidationError, match="Missing required sheet"):
        ReadOnlyExcelAdapter().read(path, contract)


def test_rejects_header_mismatch(tmp_path):
    path = tmp_path / "source.xlsx"
    make_workbook(path, ["Wrong", "Quantity"])
    contract = (SheetContract("records", "Expected", ("ID", "Quantity")),)
    with pytest.raises(SourceValidationError, match="Header mismatch"):
        ReadOnlyExcelAdapter().read(path, contract)


def test_skips_fully_empty_rows(tmp_path):
    path = tmp_path / "source.xlsx"
    make_workbook(path, ["ID"], [(1,), (None,), (2,)])
    contract = (SheetContract("records", "Expected", ("ID",)),)
    snapshot = ReadOnlyExcelAdapter().read(path, contract)
    assert [row["ID"] for row in snapshot.sheets["records"].rows] == [1, 2]
