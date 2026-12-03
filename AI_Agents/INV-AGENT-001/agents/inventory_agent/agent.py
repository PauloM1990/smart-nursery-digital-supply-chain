from .contracts import InventoryAgentInput

class InventoryAgent:
    """Facade; deterministic inventory engine will be added in a later phase."""
    def validate_request(self, payload: dict) -> InventoryAgentInput:
        return InventoryAgentInput.model_validate(payload)
