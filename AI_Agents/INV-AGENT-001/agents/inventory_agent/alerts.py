"""Declarative alert catalogue for INV-AGENT-001.

Catalogue rules are not wired into the opening reconstruction engine.
Severity and blocking are independent dimensions.
"""
from dataclasses import dataclass
from .contracts import AlertCategory, Severity

@dataclass(frozen=True)
class AlertDefinition:
    rule_id: str
    category: AlertCategory
    severity: Severity
    blocking: bool
    requires_human_review: bool
    title: str
    recommendation: str

ALERT_CATALOG: tuple[AlertDefinition, ...] = (
    AlertDefinition("SRC-001", AlertCategory.SOURCE_VALIDATION, Severity.ERROR, True, True,
                    "Fuente aprobada ausente o ilegible",
                    "Detener la ejecución y solicitar una fuente aprobada y legible."),
    AlertDefinition("MD-001", AlertCategory.MASTER_DATA, Severity.ERROR, True, True,
                    "Referencia maestra inexistente",
                    "Corregir o confirmar la referencia contra el maestro aprobado; no inferir valores."),
    AlertDefinition("MOV-001", AlertCategory.MOVEMENT_VALIDATION, Severity.ERROR, True, True,
                    "Movimiento inválido o incompleto",
                    "Revisar el movimiento fuente y aportar evidencia antes de reintentar."),
    AlertDefinition("INV-001", AlertCategory.INVENTORY_CONTROL, Severity.WARNING, False, True,
                    "Condición de inventario que requiere revisión",
                    "Revisar la posición y confirmar el hecho físico antes de cualquier acción."),
    AlertDefinition("EXEC-001", AlertCategory.EXECUTION, Severity.WARNING, False, True,
                    "Convención temporal o parámetro operativo pendiente",
                    "Confirmar la convención aplicable y dejar evidencia de la decisión."),
)

def get_alert_definition(rule_id: str) -> AlertDefinition | None:
    return next((item for item in ALERT_CATALOG if item.rule_id == rule_id), None)
