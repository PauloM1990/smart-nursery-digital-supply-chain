from pathlib import Path

from .contracts import InventoryAgentInput, Scenario
from .excel_adapter import read_approved_sources
from .reconstruction import reconstruct_opening_balance


class InventoryAgent:
    """Read-only facade for approved inventory analysis."""

    def validate_request(self, payload: dict) -> InventoryAgentInput:
        return InventoryAgentInput.model_validate(payload)

    def execute_opening_balance(
        self, payload: dict, model_path: str | Path, opening_path: str | Path
    ):
        request = self.validate_request(payload)
        if request.scenario is not Scenario.OPENING_BALANCE:
            raise ValueError("This execution path supports OPENING_BALANCE only")
        model, opening = read_approved_sources(model_path, opening_path)
        return reconstruct_opening_balance(model, opening, request.as_of)
