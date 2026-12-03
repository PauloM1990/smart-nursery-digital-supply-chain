import pytest
from pydantic import ValidationError
from agents.inventory_agent.alerts import ALERT_CATALOG, get_alert_definition
from agents.inventory_agent.contracts import AlertCategory, AlertStatus, InventoryAlert, Severity

def sample_alert(**overrides):
    payload = {
        "alert_id": "ALERT-TEST-001", "rule_id": "MOV-001", "severity": "ERROR",
        "category": "MOVEMENT_VALIDATION", "description": "Movimiento sintético incompleto",
        "evidence": {"movement_id": "SYN-MOV-001", "field": "ReferenciaID"},
        "recommendation": "Revisar la referencia en la fuente.", "blocking": True,
        "requires_human_review": True, "execution_id": "SYN-RUN-001",
        "source_reference": "synthetic://movement/SYN-MOV-001",
    }
    payload.update(overrides)
    return payload

def test_severity_and_blocking_are_independent():
    alert = InventoryAlert.model_validate(sample_alert())
    assert alert.severity is Severity.ERROR and alert.blocking is True
    non_blocking = InventoryAlert.model_validate(sample_alert(blocking=False))
    assert non_blocking.severity is Severity.ERROR and non_blocking.blocking is False

def test_alert_defaults_to_open():
    alert = InventoryAlert.model_validate(sample_alert(blocking=False))
    assert alert.status is AlertStatus.OPEN and alert.blocking is False

def test_rejects_unknown_category_and_fields():
    with pytest.raises(ValidationError):
        InventoryAlert.model_validate(sample_alert(category="UNDEFINED"))
    with pytest.raises(ValidationError):
        InventoryAlert.model_validate(sample_alert(unapproved_write=True))

def test_catalogue_has_unique_stable_rule_ids():
    ids = [item.rule_id for item in ALERT_CATALOG]
    assert len(ids) == len(set(ids))
    assert get_alert_definition("MOV-001").category is AlertCategory.MOVEMENT_VALIDATION
    assert get_alert_definition("UNKNOWN") is None
