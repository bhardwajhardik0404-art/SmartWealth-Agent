from typing import Literal

from pydantic import BaseModel


class RiskProfileRequest(BaseModel):
    investment_horizon: Literal["short", "medium", "long"]
    risk_tolerance: Literal["low", "medium", "high"]
    investment_experience: Literal["beginner", "intermediate", "advanced"]
    reaction_to_loss: Literal["withdraw", "wait", "invest_more"]


class RiskProfileResponse(BaseModel):
    risk_score: int
    risk_category: str
    explanation: str
