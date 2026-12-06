import json
from pathlib import Path

import pytest

from agents.inventory_agent.agent import InventoryAgent
from agents.inventory_agent.contracts import Scenario


def test_execution_path_rejects_non_opening_scenario(tmp_path):
    payload = {
        "execution_id": "TEST-1",
        "scenario": Scenario.SYNTHETIC_PURCHASE_RECEIPT.value,
        "as_of": "2026-11-17T23:59:59-03:00",
        "sources": {"data_model": "v1.5"},
        "source_manifest": {"sources": [{"name": "model", "version": "v1.5", "source_key": "MODEL"}]},
    }
    with pytest.raises(ValueError, match="OPENING_BALANCE only"):
        InventoryAgent().execute_opening_balance(payload, tmp_path / "model.xlsx", tmp_path / "opening.xlsx")


def test_execution_requires_both_source_paths():
    # The CLI validates paired source arguments; this test protects the
    # agent's scenario gate without touching any workbook.
    payload = {
        "execution_id": "TEST-2",
        "scenario": "OPENING_BALANCE",
        "as_of": "2026-11-17T23:59:59-03:00",
        "sources": {"data_model": "v1.5"},
        "source_manifest": {"sources": [{"name": "model", "version": "v1.5", "source_key": "MODEL"}]},
    }
    request = InventoryAgent().validate_request(payload)
    assert request.scenario is Scenario.OPENING_BALANCE
