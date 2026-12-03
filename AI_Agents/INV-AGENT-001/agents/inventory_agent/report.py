"""Build a transparent execution report from known execution artifacts."""
from datetime import datetime, timezone

from .contracts import (
    ExecutionMetrics, ExecutionPosition, ExecutionReport, ExecutionSource, ExecutionStatus,
    InventoryAgentInput, InventoryAlert, Scenario,
)
from .excel_adapter import WorkbookSnapshot
from .reconstruction import ReconstructionResult


def build_opening_execution_report(
    request: InventoryAgentInput,
    model: WorkbookSnapshot,
    opening: WorkbookSnapshot,
    result: ReconstructionResult,
    generated_at: datetime | None = None,
    alerts: list[InventoryAlert] | None = None,
) -> ExecutionReport:
    """Create a report without recalculating, persisting, or mutating source data."""
    if request.scenario is not Scenario.OPENING_BALANCE:
        raise ValueError("Execution report builder supports OPENING_BALANCE only")
    if len(request.source_manifest.sources) != 2:
        raise ValueError("OPENING_BALANCE report requires exactly two manifest sources")
    timestamp = generated_at or datetime.now(timezone.utc)
    if timestamp.tzinfo is None or timestamp.utcoffset() is None:
        raise ValueError("generated_at must include an explicit timezone or UTC offset")

    sources = [
        ExecutionSource(
            name=item.name,
            version=item.version,
            source_key=item.source_key,
            sha256_before=snapshot.sha256_before,
            sha256_after=snapshot.sha256_after,
            read_only_verified=snapshot.sha256_before == snapshot.sha256_after,
        )
        for item, snapshot in (
            (request.source_manifest.sources[0], model),
            (request.source_manifest.sources[1], opening),
        )
    ]
    alert_list = alerts or []
    blocking = any(alert.blocking for alert in alert_list)
    warning = any(alert.severity.value in {"WARNING", "ERROR", "CRITICAL"} for alert in alert_list)
    status = (
        ExecutionStatus.BLOCKED if blocking
        else ExecutionStatus.COMPLETED_WITH_WARNINGS if warning
        else ExecutionStatus.COMPLETED
    )
    return ExecutionReport(
        agent_version=request.agent_version,
        execution_id=request.execution_id,
        execution_mode=request.execution_mode,
        scenario=request.scenario,
        status=status,
        as_of=request.as_of,
        generated_at=timestamp,
        sources=sources,
        positions=[ExecutionPosition(
            sku=p.sku, lot_id=p.lot_id, inventory_status_id=p.inventory_status_id,
            location_id=p.location_id, unit_of_measure_id=p.unit_of_measure_id,
            physical_quantity=str(p.physical_quantity), available_quantity=str(p.available_quantity),
        ) for p in result.positions],
        metrics=ExecutionMetrics(
            movement_count=result.movement_count,
            position_count=result.position_count,
            physical_quantity_total=str(result.physical_quantity_total),
            available_quantity_total=str(result.available_quantity_total),
        ),
        alerts=alert_list,
        notes=[
            "Read-only execution; source workbooks were not modified.",
            "Opening balance reconstructed from MOV-011 movements only.",
            "Valuation, IVA and CPPM were not calculated.",
            "Physical quantities may use different units of measure; do not aggregate across units as a single measure.",
        ],
    )
