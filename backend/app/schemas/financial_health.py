from typing import List

from pydantic import BaseModel


class FinancialHealthResponse(BaseModel):
    customer_name: str
    total_score: int
    score_label: str
    emergency_fund_score: int
    savings_ratio_score: int
    idle_balance_score: int
    investment_readiness_score: int
    monthly_surplus: float
    savings_ratio: float
    strengths: List[str]
    improvement_areas: List[str]
