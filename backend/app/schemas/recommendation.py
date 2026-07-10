from typing import List
from pydantic import BaseModel


class RecommendationItem(BaseModel):
    product_type: str
    product_name: str
    suggested_amount: float
    amount_frequency: str
    risk_level: str
    reason: str
    next_action: str


class RecommendationResponse(BaseModel):
    customer_id: int
    customer_name: str
    risk_preference: str
    financial_goal: str
    emergency_fund_required: float
    idle_balance: float
    recommendations: List[RecommendationItem]
    ai_summary: str
    disclaimer: str


class PersonalizedRecommendationResponse(BaseModel):
    customer_name: str
    risk_score: int
    risk_category: str
    idle_balance: float
    monthly_surplus: float
    recommendations: List[RecommendationItem]
    ai_summary: str
    disclaimer: str
