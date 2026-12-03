import argparse
import json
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

    report = agent.execute_opening_balance_report(payload, args.model, args.opening)
    print(report.model_dump_json(indent=2))

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
