import argparse
import json
from decimal import Decimal
from pathlib import Path

from agents.inventory_agent.agent import InventoryAgent


def main() -> int:
    parser = argparse.ArgumentParser(description="INV-AGENT-001 read-only inventory execution")
    parser.add_argument("--input", default="examples/opening_balance_request.json")
    parser.add_argument("--model", help="Approved Modelo de Datos v1.5 workbook")
    parser.add_argument("--opening", help="Approved INV-003 v2.2 workbook")
    args = parser.parse_args()
    request_path = Path(args.input)
    payload = json.loads(request_path.read_text(encoding="utf-8"))
    agent = InventoryAgent()
    request = agent.validate_request(payload)

    if bool(args.model) != bool(args.opening):
        parser.error("--model and --opening must be supplied together")
    if not args.model:
        print(json.dumps({
            "status": "CONTRACT_VALID",
            "agent_id": request.agent_id,
            "execution_id": request.execution_id,
            "execution_mode": request.execution_mode.value,
            "scenario": request.scenario.value,
            "as_of": request.as_of.isoformat(),
            "manifest_entries": len(request.source_manifest.sources),
            "note": "Contract validation only; no source files read or modified.",
        }, indent=2))
        return 0

    result = agent.execute_opening_balance(payload, args.model, args.opening)
    print(json.dumps({
        "status": "RECONSTRUCTION_COMPLETED",
        "execution_id": request.execution_id,
        "as_of": result.as_of.isoformat(),
        "movement_count": result.movement_count,
        "position_count": result.position_count,
        "physical_quantity_total": str(result.physical_quantity_total),
        "available_quantity_total": str(result.available_quantity_total),
        "positions": [{
            "sku": p.sku,
            "lot_id": p.lot_id,
            "inventory_status_id": p.inventory_status_id,
            "location_id": p.location_id,
            "unit_of_measure_id": p.unit_of_measure_id,
            "physical_quantity": str(p.physical_quantity),
            "available_quantity": str(p.available_quantity),
        } for p in result.positions],
        "note": "Read-only reconstruction from INV-003 opening movements; no valuation.",
    }, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
