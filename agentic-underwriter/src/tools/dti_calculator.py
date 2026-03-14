from src.models.application_schema import Application


def calculate_dti(app: Application) -> float:
    """
    Debt-to-income ratio (annualized debt / annual income).
    """
    annual_debt = app.monthly_debt * 12
    if app.income <= 0:
        return 1.0
    return annual_debt / app.income
