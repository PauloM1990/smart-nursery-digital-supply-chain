"""Build a transparent execution report from known execution artifacts."""
from datetime import datetime, timezone
from decimal import Decimal

from .contracts import (
    ExecutionMetrics, ExecutionPosition, ExecutionReport, ExecutionSource, ExecutionStatus,
    ExecutionUnitTotals, InventoryAgentInput, InventoryAlert, Scenario,
)
from .excel_adapter import WorkbookSnapshot
from .reconstruction import ReconstructionResult, UnitTotals, totals_by_unit


_SOURCE_KEYS = {
    "model": {"DATA_MODEL_V1_5", "MODEL", "SYN_MODEL"},
    "opening": {"INV_003_V2_2", "OPENING", "SYN_OPENING"},
}


def _read_sources(request: InventoryAgentInput, model: WorkbookSnapshot, opening: WorkbookSnapshot) -> list[ExecutionSource]:
    entries = request.source_manifest.sources
    keys = [entry.source_key for entry in entries]
    if len(set(keys)) != len(keys):
        raise ValueError("Duplicate source_key in source manifest")

    sources = []
    for role, snapshot in (("model", model), ("opening", opening)):
        matches = [entry for entry in entries if entry.source_key in _SOURCE_KEYS[role]]
        if not matches:
            raise ValueError(f"Missing source key for {role}")
        if len(matches) > 1:
            raise ValueError(f"Multiple source keys for {role}")
        item = matches[0]
        sources.append(ExecutionSource(
            name=item.name,
            version=item.version,
            source_key=item.source_key,
            sha256_before=snapshot.sha256_before,
            sha256_after=snapshot.sha256_after,
            read_only_verified=snapshot.sha256_before == snapshot.sha256_after,
        ))
    return sources


def build_opening_execution_report(
    request: InventoryAgentInput,
    model: WorkbookSnapshot,
    opening: WorkbookSnapshot,
    result: ReconstructionResult,
    generated_at: datetime | None = None,
    alerts: list[InventoryAlert] | None = None,
) -> ExecutionReport:
    """Create a report from reconstructed positions without reading or mutating sources."""
    if request.scenario is not Scenario.OPENING_BALANCE:
        raise ValueError("Execution report builder supports OPENING_BALANCE only")
    timestamp = generated_at or datetime.now(timezone.utc)
    if timestamp.tzinfo is None or timestamp.utcoffset() is None:
        raise ValueError("generated_at must include an explicit timezone or UTC offset")

    alert_list = alerts or []
    blocking = any(alert.blocking for alert in alert_list)
    warning = any(alert.severity.value in {"WARNING", "ERROR", "CRITICAL"} for alert in alert_list)
    status = (
        ExecutionStatus.BLOCKED if blocking
        else ExecutionStatus.COMPLETED_WITH_WARNINGS if warning
        else ExecutionStatus.COMPLETED
    )
    unit_totals = totals_by_unit(result.positions)
    scalar = None
    if len(unit_totals) <= 1:
        scalar = next(iter(unit_totals.values()), UnitTotals(Decimal(0), Decimal(0)))
    return ExecutionReport(
        report_version="1.1",
        agent_version=request.agent_version,
        execution_id=request.execution_id,
        execution_mode=request.execution_mode,
        scenario=request.scenario,
        status=status,
        as_of=request.as_of,
        generated_at=timestamp,
        sources=_read_sources(request, model, opening),
        positions=[ExecutionPosition(
            sku=p.sku, lot_id=p.lot_id, inventory_status_id=p.inventory_status_id,
            location_id=p.location_id, unit_of_measure_id=p.unit_of_measure_id,
            physical_quantity=str(p.physical_quantity), available_quantity=str(p.available_quantity),
        ) for p in result.positions],
        metrics=ExecutionMetrics(
            movement_count=result.movement_count,
            position_count=result.position_count,
            physical_quantity_total=(
                str(scalar.physical_quantity) if scalar is not None else None
            ),
            available_quantity_total=(
                str(scalar.available_quantity) if scalar is not None else None
            ),
            totals_by_unit={
                unit: ExecutionUnitTotals(
                    physical_quantity=str(totals.physical_quantity),
                    available_quantity=str(totals.available_quantity),
                )
                for unit, totals in unit_totals.items()
            },
        ),
        alerts=alert_list,
        notes=[
            "Read-only execution; source workbooks were not modified.",
            "Opening balance reconstructed from MOV-011 movements only.",
            "Valuation, IVA and CPPM were not calculated.",
            "Use totals_by_unit for quantities; scalar totals are null when units differ.",
        ],
    )
