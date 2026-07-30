from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.schemas.financial_health import FinancialHealthResponse
from app.services.financial_health_service import get_financial_health_score
from app.schemas.risk import RiskProfileRequest, RiskProfileResponse
from app.services.risk_service import create_risk_profile
from app.schemas.recommendation import (
    PersonalizedRecommendationResponse,
    RecommendationResponse,
)
from app.services.recommendation_service import (
    get_personalized_recommendations,
    get_recommendations,
)

from app.schemas.customer import CustomerProfile
from app.services.customer_service import get_customer_profile

app = FastAPI(
    title="SmartWealth Agent API",
    description="Backend API for the SmartWealth Agent digital financial adoption platform.",
    version="0.1.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
def root():
    return {
        "message": "SmartWealth Agent backend is running successfully."
    }


@app.get("/health")
def health_check():
    return {
        "status": "ok",
        "service": "smartwealth-agent-api"
    }


@app.get("/customer/profile", response_model=CustomerProfile)
def customer_profile():
    return get_customer_profile()


@app.get("/financial-health", response_model=FinancialHealthResponse)
def financial_health():
    return get_financial_health_score()


@app.get("/recommendations", response_model=RecommendationResponse)
def recommendations():
    return get_recommendations()


@app.post(
    "/recommendations/personalized",
    response_model=PersonalizedRecommendationResponse
)
def personalized_recommendations(risk_profile_request: RiskProfileRequest):
    return get_personalized_recommendations(risk_profile_request)


@app.post("/risk/profile", response_model=RiskProfileResponse)
def risk_profile(risk_profile_request: RiskProfileRequest):
    return create_risk_profile(risk_profile_request)
