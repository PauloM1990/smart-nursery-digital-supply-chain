import argparse
import json
from pathlib import Path

from agents.inventory_agent.agent import InventoryAgent
from agents.inventory_agent.history import list_reports, load_report, save_report, verify_history


def main() -> int:
    parser = argparse.ArgumentParser(description="INV-AGENT-001 read-only inventory execution")
    parser.add_argument("--input", default="examples/opening_balance_request.json")
    parser.add_argument("--execution-id", help="Override the execution ID from the request payload")
    parser.add_argument("--model", help="Approved Modelo de Datos v1.5 workbook")
    parser.add_argument("--opening", help="Approved INV-003 v2.2 workbook")
    parser.add_argument("--history-dir", help="Optional local directory for append-only execution reports")
    history_action = parser.add_mutually_exclusive_group()
    history_action.add_argument("--history-list", action="store_true", help="List reports in --history-dir")
    history_action.add_argument("--history-get", metavar="EXECUTION_ID", help="Read one report from --history-dir")
    history_action.add_argument("--history-check", action="store_true", help="Verify report checksums and history consistency")
    args = parser.parse_args()

    if args.history_list or args.history_get or args.history_check:
        if not args.history_dir:
            parser.error("History queries require --history-dir")
        if args.model or args.opening:
            parser.error("History queries cannot be combined with --model or --opening")
        if args.history_check:
            results = verify_history(args.history_dir)
            print(json.dumps(results, ensure_ascii=False, indent=2))
            return 1 if any(item["status"] == "CORRUPT" for item in results) else 0
        reports = list_reports(args.history_dir) if args.history_list else [load_report(args.history_dir, args.history_get)]
        print(json.dumps([item.model_dump(mode="json") for item in reports], ensure_ascii=False, indent=2))
        return 0

    payload = json.loads(Path(args.input).read_text(encoding="utf-8"))
    if args.execution_id:
        payload["execution_id"] = args.execution_id
    agent = InventoryAgent()
    request = agent.validate_request(payload)
    if bool(args.model) != bool(args.opening):
        parser.error("--model and --opening must be supplied together")
    if not args.model:
        print(json.dumps({
            "status": "CONTRACT_VALID", "agent_id": request.agent_id,
            "execution_id": request.execution_id, "execution_mode": request.execution_mode.value,
            "scenario": request.scenario.value, "as_of": request.as_of.isoformat(),
            "manifest_entries": len(request.source_manifest.sources),
            "note": "Contract validation only; no source files read or modified.",
        }, indent=2))
        return 0

    report = agent.execute_opening_balance_report(payload, args.model, args.opening)
    if args.history_dir:
        save_report(args.history_dir, report)
    output = report.model_dump(mode="json")
    if args.history_dir:
        output["history_persisted"] = True
    print(json.dumps(output, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
