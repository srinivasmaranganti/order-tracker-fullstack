from dataclasses import dataclass
from typing import List


@dataclass
class Decision:
    decision: str  # "approve", "refer", "decline"
    risk_grade: str  # e.g., "A", "B", "C", "D"
    reasons: List[str]
    policy_refs: List[str]
