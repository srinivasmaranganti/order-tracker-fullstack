import json
from pathlib import Path
from typing import List
from src.models.application_schema import Application


def load_applications(path: Path) -> List[Application]:
    with path.open("r", encoding="utf-8") as f:
        raw = json.load(f)
    apps = []
    for item in raw:
        apps.append(
            Application(
                id=item["id"],
                name=item["name"],
                income=float(item["income"]),
                monthly_debt=float(item["monthly_debt"]),
                requested_amount=float(item["requested_amount"]),
                credit_history=item.get("credit_history", "unknown"),
            )
        )
    return apps
