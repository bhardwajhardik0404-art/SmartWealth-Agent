from pydantic import BaseModel


class CustomerProfile(BaseModel):
    customer_id: int
    customer_name: str
    age: int
    monthly_income: float
    monthly_expenses: float
    account_balance: float
    risk_preference: str
    financial_goal: str
    emergency_fund_required: float
    idle_balance: float