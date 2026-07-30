from app.schemas.financial_health import FinancialHealthResponse
from app.services.customer_service import get_customer_profile


def calculate_emergency_fund_score(
    account_balance: float,
    emergency_fund_required: float
) -> int:
    """
    Emergency fund score checks how much of the required emergency fund is covered.
    Maximum score is 30.
    """

    if emergency_fund_required <= 0:
        return 30

    if account_balance >= emergency_fund_required:
        return 30

    score = (account_balance / emergency_fund_required) * 30
    return round(score)


def calculate_savings_ratio_score(savings_ratio: float) -> int:
    """
    Savings ratio shows what portion of income is left after monthly expenses.
    Maximum score is 30.
    """

    if savings_ratio >= 0.30:
        return 30

    if savings_ratio >= 0.20:
        return 24

    if savings_ratio >= 0.10:
        return 15

    return 5


def calculate_idle_balance_score(idle_balance: float) -> int:
    """
    Idle balance means money available after keeping the emergency fund aside.
    Maximum score is 20.
    """

    if idle_balance > 0:
        return 20

    return 0


def calculate_investment_readiness_score(
    is_emergency_fund_covered: bool,
    monthly_surplus: float
) -> int:
    """
    Investment readiness checks whether the customer has safety plus surplus income.
    Maximum score is 20.
    """

    has_monthly_surplus = monthly_surplus > 0

    if is_emergency_fund_covered and has_monthly_surplus:
        return 20

    if is_emergency_fund_covered or has_monthly_surplus:
        return 10

    return 0


def get_score_label(total_score: int) -> str:
    if total_score >= 80:
        return "Excellent"

    if total_score >= 60:
        return "Good"

    if total_score >= 40:
        return "Needs Improvement"

    return "At Risk"


def build_strengths(
    is_emergency_fund_covered: bool,
    savings_ratio: float,
    idle_balance: float,
    monthly_surplus: float
) -> list[str]:
    strengths = []

    if is_emergency_fund_covered:
        strengths.append("Emergency fund is fully covered.")

    if savings_ratio >= 0.20:
        strengths.append("Monthly savings ratio is healthy.")

    if idle_balance > 0:
        strengths.append("Customer has idle balance available for next financial action.")

    if monthly_surplus > 0:
        strengths.append("Monthly income is higher than monthly expenses.")

    if not strengths:
        strengths.append("Customer profile is available for financial health review.")

    return strengths


def build_improvement_areas(
    is_emergency_fund_covered: bool,
    savings_ratio: float,
    idle_balance: float,
    monthly_surplus: float
) -> list[str]:
    improvement_areas = []

    if not is_emergency_fund_covered:
        improvement_areas.append("Build the emergency fund before investing more.")

    if savings_ratio < 0.20:
        improvement_areas.append("Improve monthly savings by reducing expenses or increasing income.")

    if idle_balance <= 0:
        improvement_areas.append("Create surplus balance after covering emergency fund needs.")

    if monthly_surplus <= 0:
        improvement_areas.append("Work toward positive monthly surplus.")

    if not improvement_areas:
        improvement_areas.append("Maintain current habits and review investment options.")

    return improvement_areas


def get_financial_health_score() -> FinancialHealthResponse:
    """
    Builds a simple 0 to 100 financial health score using the mock customer profile.
    """

    profile = get_customer_profile()

    monthly_surplus = profile.monthly_income - profile.monthly_expenses

    if profile.monthly_income > 0:
        savings_ratio = monthly_surplus / profile.monthly_income
    else:
        savings_ratio = 0

    is_emergency_fund_covered = (
        profile.account_balance >= profile.emergency_fund_required
    )

    emergency_fund_score = calculate_emergency_fund_score(
        profile.account_balance,
        profile.emergency_fund_required
    )

    savings_ratio_score = calculate_savings_ratio_score(savings_ratio)
    idle_balance_score = calculate_idle_balance_score(profile.idle_balance)
    investment_readiness_score = calculate_investment_readiness_score(
        is_emergency_fund_covered,
        monthly_surplus
    )

    total_score = (
        emergency_fund_score
        + savings_ratio_score
        + idle_balance_score
        + investment_readiness_score
    )

    return FinancialHealthResponse(
        customer_name=profile.customer_name,
        total_score=total_score,
        score_label=get_score_label(total_score),
        emergency_fund_score=emergency_fund_score,
        savings_ratio_score=savings_ratio_score,
        idle_balance_score=idle_balance_score,
        investment_readiness_score=investment_readiness_score,
        monthly_surplus=monthly_surplus,
        savings_ratio=round(savings_ratio, 2),
        strengths=build_strengths(
            is_emergency_fund_covered,
            savings_ratio,
            profile.idle_balance,
            monthly_surplus
        ),
        improvement_areas=build_improvement_areas(
            is_emergency_fund_covered,
            savings_ratio,
            profile.idle_balance,
            monthly_surplus
        )
    )
