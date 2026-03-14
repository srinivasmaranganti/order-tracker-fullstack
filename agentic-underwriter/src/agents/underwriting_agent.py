from typing import List
from src.models.application_schema import Application
from src.models.decision_schema import Decision


class UnderwritingAgent:
    """
    Consumes application data, tool outputs, and policy hints
    to produce a structured Decision.
    """

    def __init__(self):
        pass

    def make_decision(
        self,
        app: Application,
        decision_label: str,
        reasons: List[str],
        policy_refs: List[str],
        credit_score: int,
        dti: float,
    ) -> Decision:
        # Simple risk grading logic
        if decision_label == "decline":
            risk_grade = "D"
        elif decision_label == "refer":
            risk_grade = "C"
        else:
            # approve
            if credit_score >= 720 and dti <= 0.35:
                risk_grade = "A"
            else:
                risk_grade = "B"

        return Decision(
            decision=decision_label,
            risk_grade=risk_grade,
            reasons=reasons,
            policy_refs=policy_refs,
        )
