from app.schemas.recommendation import (
    PersonalizedRecommendationResponse,
    RecommendationItem,
    RecommendationResponse,
)
from app.schemas.risk import RiskProfileRequest
from app.services.customer_service import get_customer_profile
from app.services.risk_service import create_risk_profile


def calculate_monthly_surplus(monthly_income: float, monthly_expenses: float) -> float:
    """
    Monthly surplus means money left after monthly expenses.
    This helps us decide whether the customer can start an RD or SIP.
    """
    return max(monthly_income - monthly_expenses, 0)


def get_recommendations() -> RecommendationResponse:
    """
    Builds personalized product recommendations using customer profile data.
    For now, this is a rule-based recommendation engine.
    Later, we can connect this with an LLM agent.
    """

    profile = get_customer_profile()

    monthly_surplus = calculate_monthly_surplus(
        profile.monthly_income,
        profile.monthly_expenses
    )

    recommendations = []

    if profile.idle_balance <= 0:
        recommendations.append(
            RecommendationItem(
                product_type="Savings",
                product_name="Emergency Fund First",
                suggested_amount=0,
                amount_frequency="One-time",
                risk_level="Very Low",
                reason="Your current balance is not above the recommended emergency fund amount.",
                next_action="Continue building your emergency fund before investing."
            )
        )

        ai_summary = (
            f"{profile.customer_name}, your first priority should be building an emergency fund. "
            "Once your emergency fund is complete, the system can suggest FD, RD, or SIP options."
        )

    elif profile.risk_preference.lower() == "conservative":
        fd_amount = round(profile.idle_balance * 0.7, 2)
        rd_amount = round(min(monthly_surplus * 0.2, 5000), 2)

        recommendations.append(
            RecommendationItem(
                product_type="Fixed Deposit",
                product_name="Safe Fixed Deposit Plan",
                suggested_amount=fd_amount,
                amount_frequency="One-time",
                risk_level="Low",
                reason="You have a conservative risk profile, so a Fixed Deposit is suitable for safely using part of your idle balance.",
                next_action="Compare FD tenure options and open FD digitally."
            )
        )

        if rd_amount > 0:
            recommendations.append(
                RecommendationItem(
                    product_type="Recurring Deposit",
                    product_name="Monthly Savings RD Plan",
                    suggested_amount=rd_amount,
                    amount_frequency="Monthly",
                    risk_level="Low",
                    reason="You have monthly surplus income, so an RD can help build a disciplined saving habit.",
                    next_action="Start a monthly RD with auto-debit."
                )
            )

        ai_summary = (
            f"{profile.customer_name}, you have ₹{profile.idle_balance:,.0f} as estimated idle balance. "
            f"Since your risk preference is conservative, the system suggests using ₹{fd_amount:,.0f} for an FD "
            "and starting an RD from your monthly surplus."
        )

    elif profile.risk_preference.lower() == "moderate":
        fd_amount = round(profile.idle_balance * 0.4, 2)
        sip_amount = round(min(monthly_surplus * 0.25, 7000), 2)

        recommendations.append(
            RecommendationItem(
                product_type="Fixed Deposit",
                product_name="Stability FD Plan",
                suggested_amount=fd_amount,
                amount_frequency="One-time",
                risk_level="Low",
                reason="A portion of your idle balance can be kept in an FD for stability.",
                next_action="Open an FD for short-term safety."
            )
        )

        if sip_amount > 0:
            recommendations.append(
                RecommendationItem(
                    product_type="SIP",
                    product_name="Balanced SIP Plan",
                    suggested_amount=sip_amount,
                    amount_frequency="Monthly",
                    risk_level="Medium",
                    reason="Your moderate risk preference allows some exposure to market-linked products for long-term growth.",
                    next_action="Explore SIP options after reviewing risk details."
                )
            )

        ai_summary = (
            f"{profile.customer_name}, your profile supports a balanced approach. "
            "The system recommends keeping part of your idle money in FD and starting a small SIP for long-term goals."
        )

    else:
        sip_amount = round(min(monthly_surplus * 0.3, 10000), 2)
        fd_amount = round(profile.idle_balance * 0.25, 2)

        recommendations.append(
            RecommendationItem(
                product_type="SIP",
                product_name="Growth-Oriented SIP Plan",
                suggested_amount=sip_amount,
                amount_frequency="Monthly",
                risk_level="High",
                reason="Your aggressive risk profile may allow market-linked products for long-term wealth creation.",
                next_action="Review equity mutual fund risks before starting SIP."
            )
        )

        recommendations.append(
            RecommendationItem(
                product_type="Fixed Deposit",
                product_name="Safety Buffer FD",
                suggested_amount=fd_amount,
                amount_frequency="One-time",
                risk_level="Low",
                reason="Even aggressive investors should keep part of their money in safer products.",
                next_action="Keep part of your idle balance in FD for stability."
            )
        )

        ai_summary = (
            f"{profile.customer_name}, your aggressive profile allows higher growth options, "
            "but the system still recommends keeping a safety buffer."
        )

    return RecommendationResponse(
        customer_id=profile.customer_id,
        customer_name=profile.customer_name,
        risk_preference=profile.risk_preference,
        financial_goal=profile.financial_goal,
        emergency_fund_required=profile.emergency_fund_required,
        idle_balance=profile.idle_balance,
        recommendations=recommendations,
        ai_summary=ai_summary,
        disclaimer="This is an educational recommendation generated for prototype purposes and is not financial advice."
    )


def get_personalized_recommendations(
    risk_profile_request: RiskProfileRequest
) -> PersonalizedRecommendationResponse:
    """
    Builds recommendations using the customer's profile and calculated risk category.
    Risk category guides the mix, but every customer still gets a safety-first option.
    """

    profile = get_customer_profile()
    risk_profile = create_risk_profile(risk_profile_request)

    monthly_surplus = calculate_monthly_surplus(
        profile.monthly_income,
        profile.monthly_expenses
    )

    emergency_shortfall = max(
        profile.emergency_fund_required - profile.account_balance,
        0
    )

    if emergency_shortfall > 0:
        emergency_fund_recommendation = RecommendationItem(
            product_type="Emergency Fund",
            product_name="Emergency Fund Shortfall",
            suggested_amount=round(emergency_shortfall, 2),
            amount_frequency="One-time",
            risk_level="Very Low",
            reason="The customer needs to build emergency savings before investing more.",
            next_action="Keep this amount liquid so it is available during emergencies."
        )
    else:
        emergency_fund_recommendation = RecommendationItem(
            product_type="Emergency Fund",
            product_name="Emergency Fund Covered",
            suggested_amount=round(profile.emergency_fund_required, 2),
            amount_frequency="One-time",
            risk_level="Very Low",
            reason="The recommended emergency fund is already covered.",
            next_action="Keep this emergency fund liquid and invest only the surplus."
        )

    recommendations = [emergency_fund_recommendation]

    if risk_profile.risk_category == "Conservative":
        fd_amount = round(profile.idle_balance * 0.7, 2)
        rd_amount = round(min(monthly_surplus * 0.2, 5000), 2)

        recommendations.append(
            RecommendationItem(
                product_type="Fixed Deposit",
                product_name="Safe Fixed Deposit Plan",
                suggested_amount=fd_amount,
                amount_frequency="One-time",
                risk_level="Low",
                reason="A conservative profile is better suited to stable products that protect capital.",
                next_action="Compare FD tenure and interest rate options."
            )
        )

        recommendations.append(
            RecommendationItem(
                product_type="Recurring Deposit",
                product_name="Monthly Savings RD Plan",
                suggested_amount=rd_amount,
                amount_frequency="Monthly",
                risk_level="Low",
                reason="An RD can help build a regular saving habit with low risk.",
                next_action="Start a monthly RD from available surplus income."
            )
        )

        ai_summary = (
            f"{profile.customer_name}, your calculated risk category is Conservative. "
            "The recommendation focuses on emergency safety, FD stability, and a small RD habit."
        )

    elif risk_profile.risk_category == "Moderate":
        fd_amount = round(profile.idle_balance * 0.45, 2)
        sip_amount = round(min(monthly_surplus * 0.25, 7000), 2)

        recommendations.append(
            RecommendationItem(
                product_type="Fixed Deposit",
                product_name="Stability FD Plan",
                suggested_amount=fd_amount,
                amount_frequency="One-time",
                risk_level="Low",
                reason="A moderate profile can still keep part of idle money in a stable FD.",
                next_action="Keep a portion of idle balance in FD for safety."
            )
        )

        recommendations.append(
            RecommendationItem(
                product_type="SIP",
                product_name="Balanced SIP Plan",
                suggested_amount=sip_amount,
                amount_frequency="Monthly",
                risk_level="Medium",
                reason="A moderate profile can take some market exposure for long-term growth.",
                next_action="Explore SIP options after reviewing product risks."
            )
        )

        ai_summary = (
            f"{profile.customer_name}, your calculated risk category is Moderate. "
            "The recommendation balances emergency safety, FD stability, and a monthly SIP."
        )

    else:
        safety_fd_amount = round(profile.idle_balance * 0.25, 2)
        sip_amount = round(min(monthly_surplus * 0.3, 10000), 2)

        recommendations.append(
            RecommendationItem(
                product_type="Fixed Deposit",
                product_name="Safety Buffer FD",
                suggested_amount=safety_fd_amount,
                amount_frequency="One-time",
                risk_level="Low",
                reason="Even aggressive investors should keep part of their money in a safer product.",
                next_action="Place a small part of idle balance in FD for stability."
            )
        )

        recommendations.append(
            RecommendationItem(
                product_type="SIP",
                product_name="Growth-Oriented SIP Plan",
                suggested_amount=sip_amount,
                amount_frequency="Monthly",
                risk_level="High",
                reason="An aggressive profile may be ready for market-linked growth products.",
                next_action="Review equity mutual fund education before starting or increasing SIP."
            )
        )

        ai_summary = (
            f"{profile.customer_name}, your calculated risk category is Aggressive. "
            "The recommendation includes growth-oriented investing, but still keeps an emergency and FD safety buffer."
        )

    return PersonalizedRecommendationResponse(
        customer_name=profile.customer_name,
        risk_score=risk_profile.risk_score,
        risk_category=risk_profile.risk_category,
        idle_balance=profile.idle_balance,
        monthly_surplus=monthly_surplus,
        recommendations=recommendations,
        ai_summary=ai_summary,
        disclaimer="This is an educational recommendation generated for prototype purposes and is not financial advice."
    )
