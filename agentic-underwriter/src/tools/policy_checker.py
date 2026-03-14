from typing import Tuple, List
from src.models.application_schema import Application


def check_basic_policy(app: Application, credit_score: int, dti: float) -> Tuple[str, List[str], List[str]]:
    """
    Very simple policy logic that returns:
    - decision: "approve", "refer", or "decline"
    - reasons: list of textual reasons
    - policy_refs: list of policy section references
    """
    reasons = []
    refs = []

    # Example thresholds
    min_score = 620
    max_dti = 0.45
    hard_max_dti = 0.6

    if credit_score < min_score:
        reasons.append(f"Credit score {credit_score} below minimum threshold {min_score}.")
        refs.append("Credit Policy Section 2.1")
    else:
        reasons.append(f"Credit score {credit_score} meets minimum threshold.")
        refs.append("Credit Policy Section 2.1")

    if dti > hard_max_dti:
        reasons.append(f"DTI {dti:.2f} above hard maximum {hard_max_dti:.2f}.")
        refs.append("Income Policy Section 3.4")
    elif dti > max_dti:
        reasons.append(f"DTI {dti:.2f} above preferred maximum {max_dti:.2f}.")
        refs.append("Income Policy Section 3.2")
    else:
        reasons.append(f"DTI {dti:.2f} within acceptable range.")
        refs.append("Income Policy Section 3.1")

    # Decision logic
    if credit_score < min_score or dti > hard_max_dti:
        decision = "decline"
    elif dti > max_dti:
        decision = "refer"
    else:
        decision = "approve"

    return decision, reasons, refs
