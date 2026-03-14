


### `main.py`

### python
import argparse
from src.agents.planner_agent import PlannerAgent
from src.tools.data_loader import load_applications
from pathlib import Path


def parse_args():
    parser = argparse.ArgumentParser(description="Agentic Underwriting Assistant")
    parser.add_argument(
        "--app-id",
        type=str,
        required=True,
        help="Application ID to underwrite (e.g., A123)",
    )
    return parser.parse_args()


def main():
    args = parse_args()

    base_dir = Path(__file__).parent
    data_dir = base_dir / "data"
    policies_dir = data_dir / "policies"

    applications = load_applications(data_dir / "applications.json")
    app = next((a for a in applications if a.id == args.app_id), None)

    if app is None:
        print(f"Application with id {args.app_id} not found.")
        return

    planner = PlannerAgent(policies_dir=policies_dir)
    decision, explanation = planner.run_underwriting_flow(app)

    print(f"Decision: {decision.decision.upper()}")
    print(f"Risk Grade: {decision.risk_grade}")
    print("Reasons:")
    for r in decision.reasons:
        print(f" - {r}")
    print("Policy References:")
    for ref in decision.policy_refs:
        print(f" - {ref}")
    print("\nExplanation:")
    print(explanation)


if __name__ == "__main__":
    main()
