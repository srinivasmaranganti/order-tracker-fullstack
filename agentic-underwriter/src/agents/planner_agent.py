from pathlib import Path
from src.models.application_schema import Application
from src.models.decision_schema import Decision
from src.tools.credit_score_tool import get_credit_score
from src.tools.dti_calculator import calculate_dti
from src.tools.policy_checker import check_basic_policy
from src.retrieval.policy_retriever import PolicyRetriever
from .underwriting_agent import UnderwritingAgent
from .explanation_agent import ExplanationAgent
from typing import Tuple


class PlannerAgent:
    """
    Orchestrates the underwriting flow:
    1. Compute credit score
    2. Compute DTI
    3. Retrieve relevant policy sections
    4. Apply policy checker
    5. Ask underwriting agent for structured decision
    6. Ask explanation agent for narrative explanation
    """

    def __init__(self, policies_dir: Path):
        self.policy_retriever = PolicyRetriever(policies_dir=policies_dir)
        self.underwriting_agent = UnderwritingAgent()
        self.explanation_agent = ExplanationAgent()

    def run_underwriting_flow(self, app: Application) -> Tuple[Decision, str]:
        # Step 1: tools
        credit_score = get_credit_score(app)
        dti = calculate_dti(app)

        # Step 2: retrieve policies
        query = (
            f"credit score {credit_score}, dti {dti:.2f}, "
            f"requested amount {app.requested_amount:.2f}"
        )
        retrieved = self.policy_retriever.retrieve(query, top_k=3)

        # Step 3: basic policy checker
        decision_label, reasons, policy_refs = check_basic_policy(app, credit_score, dti)

        # Add retrieved policy doc names as references (for flavor)
        for doc, score in retrieved:
            if score > 0:
                policy_refs.append(f"{doc.doc_id} (similarity {score:.2f})")

        # Step 4: underwriting agent
        decision = self.underwriting_agent.make_decision(
            app=app,
            decision_label=decision_label,
            reasons=reasons,
            policy_refs=policy_refs,
            credit_score=credit_score,
            dti=dti,
        )

        # Step 5: explanation agent
        explanation = self.explanation_agent.explain(
            app=app, decision=decision, credit_score=credit_score, dti=dti
        )

        return decision, explanation
