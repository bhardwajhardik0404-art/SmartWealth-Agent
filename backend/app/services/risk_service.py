from app.schemas.risk import RiskProfileRequest, RiskProfileResponse


def calculate_risk_score(risk_profile: RiskProfileRequest) -> int:
    """
    Each answer gets a simple score from 1 to 3.
    A higher total score means the customer can accept more risk.
    """

    horizon_scores = {
        "short": 1,
        "medium": 2,
        "long": 3,
    }

    tolerance_scores = {
        "low": 1,
        "medium": 2,
        "high": 3,
    }

    experience_scores = {
        "beginner": 1,
        "intermediate": 2,
        "advanced": 3,
    }

    loss_reaction_scores = {
        "withdraw": 1,
        "wait": 2,
        "invest_more": 3,
    }

    return (
        horizon_scores[risk_profile.investment_horizon]
        + tolerance_scores[risk_profile.risk_tolerance]
        + experience_scores[risk_profile.investment_experience]
        + loss_reaction_scores[risk_profile.reaction_to_loss]
    )


def classify_risk_profile(risk_score: int) -> str:
    """
    Classifies the customer based on the total score.
    Minimum score is 4 and maximum score is 12.
    """

    if risk_score <= 6:
        return "Conservative"

    if risk_score <= 9:
        return "Moderate"

    return "Aggressive"


def build_risk_explanation(risk_category: str) -> str:
    if risk_category == "Conservative":
        return (
            "You prefer stability and may be more comfortable with lower-risk products "
            "that protect your capital."
        )

    if risk_category == "Moderate":
        return (
            "You can accept some risk for better growth, while still keeping a balanced "
            "approach to safety."
        )

    return (
        "You are comfortable with higher risk and may be suitable for growth-oriented "
        "products after understanding market risks."
    )


def create_risk_profile(risk_profile: RiskProfileRequest) -> RiskProfileResponse:
    risk_score = calculate_risk_score(risk_profile)
    risk_category = classify_risk_profile(risk_score)
    explanation = build_risk_explanation(risk_category)

    return RiskProfileResponse(
        risk_score=risk_score,
        risk_category=risk_category,
        explanation=explanation
    )
