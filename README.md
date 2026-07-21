# SmartWealth Agent

SmartWealth Agent is an Agentic AI-powered digital financial assistant designed to help banking customers make smarter use of their idle savings through personalized, ethical, and risk-aware financial product recommendations.

The project focuses on improving digital financial product adoption by helping users understand their financial profile, assess their risk appetite, and receive suitable recommendations such as Fixed Deposits, Recurring Deposits, SIPs, mutual funds, and emergency fund planning.

---

## Project Objective

Many banking customers keep excess money idle in their savings accounts because they lack personalized financial guidance or do not understand which financial products are suitable for them.

SmartWealth Agent aims to act like a digital relationship manager that:

- Detects idle money
- Calculates emergency fund requirements
- Understands user risk profile
- Suggests suitable financial products
- Explains recommendations clearly
- Encourages responsible digital financial product adoption

---

## Key Features

### 1. Customer Financial Profile API

The system uses mock customer data to represent a banking customer profile.

It includes:

- Customer name
- Age
- Monthly income
- Monthly expenses
- Account balance
- Risk preference
- Financial goal
- Emergency fund requirement
- Idle balance

---

### 2. Idle Balance Detection

The backend calculates how much money is available after keeping aside an emergency fund.

Current logic:

```text
Emergency Fund = Monthly Expenses × 2
Idle Balance = Account Balance - Emergency Fund