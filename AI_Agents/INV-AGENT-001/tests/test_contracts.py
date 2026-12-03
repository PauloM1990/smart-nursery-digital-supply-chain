import pytest
from pydantic import ValidationError
from agents.inventory_agent.contracts import InventoryAgentInput

def payload():
    return {"execution_id":"INV-RUN-TEST-001","scenario":"OPENING_BALANCE","as_of":"2026-11-17T23:59:59-03:00","sources":{"data_model":"v1.5"},"source_manifest":{"sources":[{"name":"Approved data model","version":"v1.5","source_key":"DATA_MODEL_V1_5"}]}}

def test_valid_request_is_read_only():
    req=InventoryAgentInput.model_validate(payload())
    assert req.execution_mode.value=="READ_ONLY"
    assert req.options.analyze_valuation is False

def test_rejects_datetime_without_timezone():
    data=payload(); data["as_of"]="2026-11-17T23:59:59"
    with pytest.raises(ValidationError): InventoryAgentInput.model_validate(data)

def test_rejects_write_mode():
    data=payload(); data["execution_mode"]="WRITE"
    with pytest.raises(ValidationError): InventoryAgentInput.model_validate(data)

def test_rejects_unknown_fields():
    data=payload(); data["write_enabled"]=True
    with pytest.raises(ValidationError): InventoryAgentInput.model_validate(data)
