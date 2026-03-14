from src.models.application_schema import Application


def get_credit_score(app: Application) -> int:
    """
    Mock credit score function.
    Very simplistic: uses income, debt, and credit_history to simulate a score.
    """
    base = 650

    if app.credit_history == "thin-file":
        base -= 40
    elif app.credit_history == "established":
        base += 20

    dti = app.monthly_debt * 12 / max(app.income, 1.0)
    if dti > 0.5:
        base -= 60
    elif dti > 0.35:
        base -= 30
    else:
        base += 10

    if app.requested_amount > app.income * 0.6:
        base -= 30

    return max(300, min(850, int(base)))
