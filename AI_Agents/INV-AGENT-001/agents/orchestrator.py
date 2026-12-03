import argparse
import json
from pathlib import Path
from agents.inventory_agent.agent import InventoryAgent

def main() -> int:
    parser = argparse.ArgumentParser(description="INV-AGENT-001 read-only contract validation")
    parser.add_argument("--input", default="AI_Agents/INV-AGENT-001/examples/opening_balance_request.json")
    args = parser.parse_args()
    request = InventoryAgent().validate_request(json.loads(Path(args.input).read_text(encoding="utf-8")))
    print(json.dumps({"status":"CONTRACT_VALID","agent_id":request.agent_id,"execution_id":request.execution_id,"execution_mode":request.execution_mode.value,"scenario":request.scenario.value,"as_of":request.as_of.isoformat(),"manifest_entries":len(request.source_manifest.sources),"note":"Contract validation only; no source files read or modified."},indent=2))
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
