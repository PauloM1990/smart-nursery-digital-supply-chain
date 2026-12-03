from datetime import datetime
from enum import Enum
from typing import Literal
from pydantic import BaseModel, ConfigDict, Field, field_validator

class ExecutionMode(str, Enum):
    READ_ONLY = "READ_ONLY"

class Scenario(str, Enum):
    OPENING_BALANCE = "OPENING_BALANCE"
    SYNTHETIC_PURCHASE_RECEIPT = "SYNTHETIC_PURCHASE_RECEIPT"

class SourceVersion(BaseModel):
    model_config = ConfigDict(extra="forbid")
    name: str = Field(min_length=1)
    version: str = Field(min_length=1)
    source_key: str = Field(min_length=1)

class SourceManifest(BaseModel):
    model_config = ConfigDict(extra="forbid")
    sources: list[SourceVersion] = Field(min_length=1)

class InventoryOptions(BaseModel):
    model_config = ConfigDict(extra="forbid")
    reconstruct_stock: bool = True
    validate_references: bool = True
    check_negative_stock: bool = True
    check_traceability: bool = True
    analyze_valuation: Literal[False] = False

class InventoryAgentInput(BaseModel):
    model_config = ConfigDict(extra="forbid")
    agent_id: Literal["INV-AGENT-001"] = "INV-AGENT-001"
    agent_version: str = "0.1.0"
    execution_id: str = Field(min_length=1)
    execution_mode: ExecutionMode = ExecutionMode.READ_ONLY
    scenario: Scenario
    as_of: datetime
    sources: dict[str, str]
    source_manifest: SourceManifest
    options: InventoryOptions = Field(default_factory=InventoryOptions)

    @field_validator("as_of")
    @classmethod
    def require_timezone(cls, value: datetime) -> datetime:
        if value.tzinfo is None or value.utcoffset() is None:
            raise ValueError("as_of must include an explicit timezone or UTC offset")
        return value

class Severity(str, Enum):
    INFO = "INFO"
    WARNING = "WARNING"
    ERROR = "ERROR"
    CRITICAL = "CRITICAL"

class AlertCategory(str, Enum):
    SOURCE_VALIDATION = "SOURCE_VALIDATION"
    MASTER_DATA = "MASTER_DATA"
    MOVEMENT_VALIDATION = "MOVEMENT_VALIDATION"
    INVENTORY_CONTROL = "INVENTORY_CONTROL"
    EXECUTION = "EXECUTION"

class AlertStatus(str, Enum):
    OPEN = "OPEN"
    ACKNOWLEDGED = "ACKNOWLEDGED"
    RESOLVED = "RESOLVED"
    DISMISSED = "DISMISSED"

class InventoryAlert(BaseModel):
    """Structured alert; severity and execution blocking are independent."""
    model_config = ConfigDict(extra="forbid")
    alert_id: str = Field(min_length=1)
    rule_id: str = Field(min_length=1)
    severity: Severity
    category: AlertCategory
    description: str = Field(min_length=1)
    evidence: dict = Field(default_factory=dict)
    recommendation: str = Field(min_length=1)
    status: AlertStatus = AlertStatus.OPEN
    blocking: bool = False
    requires_human_review: bool = False
    execution_id: str | None = None
    detected_at: datetime | None = None
    source_reference: str | None = None
    sku: str | None = None
    lot_id: str | None = None

class InventoryPosition(BaseModel):
    model_config = ConfigDict(extra="forbid")
    sku: str
    lot_id: str
    inventory_status_id: str
    location_id: str
    physical_quantity: float
    available_quantity: float
