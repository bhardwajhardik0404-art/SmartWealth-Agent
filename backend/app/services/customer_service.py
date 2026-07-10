from app.schemas.customer import CustomerProfile


def calculate_emergency_fund(monthly_expenses: float) -> float:
    """
    For the MVP, emergency fund = 2 months of expenses.
    Later, we can make it 3-6 months depending on customer profile.
    """
    return monthly_expenses * 2


def calculate_idle_balance(account_balance: float, emergency_fund_required: float) -> float:
    """
    Idle balance = extra money available after keeping emergency funds.
    If account balance is less than emergency requirement, idle balance is 0.
    """
    idle_balance = account_balance - emergency_fund_required
    return max(idle_balance, 0)


def get_customer_profile() -> CustomerProfile:
    """
    For now, we use mock customer data.
    Later, this will come from the database.
    """

    customer_data = {
        "customer_id": 1,
        "customer_name": "Rahul Sharma",
        "age": 28,
        "monthly_income": 60000,
        "monthly_expenses": 35000,
        "account_balance": 125000,
        "risk_preference": "Conservative",
        "financial_goal": "Build emergency fund and start safe investing",
    }

    emergency_fund_required = calculate_emergency_fund(
        customer_data["monthly_expenses"]
    )

    idle_balance = calculate_idle_balance(
        customer_data["account_balance"],
        emergency_fund_required
    )

    return CustomerProfile(
        **customer_data,
        emergency_fund_required=emergency_fund_required,
        idle_balance=idle_balance
    )