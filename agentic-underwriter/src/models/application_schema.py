from dataclasses import dataclass


@dataclass
class Application:
    id: str
    name: str
    income: float
    monthly_debt: float
    requested_amount: float
    credit_history: str  # e.g., "thin-file", "established"
