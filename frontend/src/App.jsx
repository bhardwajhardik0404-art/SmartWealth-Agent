import { useEffect, useState } from "react"
import "./App.css"
import FinancialHealthSection from "./FinancialHealthSection"
import RiskProfileForm from "./RiskProfileForm"

const API_URL = "http://127.0.0.1:8000/customer/profile"

function formatCurrency(value) {
  return new Intl.NumberFormat("en-IN", {
    style: "currency",
    currency: "INR",
    maximumFractionDigits: 0,
  }).format(value || 0)
}

function Header() {
  return (
    <header className="app-header">
      <div>
        <p className="eyebrow">SmartWealth Agent</p>
        <h1>Financial Wellness Dashboard</h1>
        <p className="subtitle">
          A clear view of customer readiness, savings health, and investable surplus.
        </p>
      </div>
    </header>
  )
}

function CustomerSummary({ customer }) {
  return (
    <section className="customer-summary" aria-label="Customer summary">
      <div>
        <p className="section-label">Customer</p>
        <h2>{customer.customer_name}</h2>
        <p className="muted-text">Age {customer.age}</p>
      </div>

      <div className="summary-details">
        <div>
          <span>Financial Goal</span>
          <strong>{customer.financial_goal}</strong>
        </div>
        <div>
          <span>Risk Preference</span>
          <strong>{customer.risk_preference}</strong>
        </div>
      </div>
    </section>
  )
}

function MetricCard({ label, value, helperText, highlighted = false }) {
  return (
    <article className={`metric-card ${highlighted ? "metric-card-highlight" : ""}`}>
      <p>{label}</p>
      <strong>{value}</strong>
      <span>{helperText}</span>
    </article>
  )
}

function Dashboard({ customer }) {
  const metrics = [
    {
      label: "Account Balance",
      value: formatCurrency(customer.account_balance),
      helperText: "Total available account balance",
    },
    {
      label: "Monthly Income",
      value: formatCurrency(customer.monthly_income),
      helperText: "Income available every month",
    },
    {
      label: "Monthly Expenses",
      value: formatCurrency(customer.monthly_expenses),
      helperText: "Estimated recurring outflow",
    },
    {
      label: "Emergency Fund Required",
      value: formatCurrency(customer.emergency_fund_required),
      helperText: "Recommended safety reserve",
    },
    {
      label: "Idle Balance",
      value: formatCurrency(customer.idle_balance),
      helperText: "Potential amount for next-best financial action",
      highlighted: true,
    },
  ]

  return (
    <main className="dashboard">
      <CustomerSummary customer={customer} />

      <section className="metrics-grid" aria-label="Financial metrics">
        {metrics.map((metric) => (
          <MetricCard
            key={metric.label}
            label={metric.label}
            value={metric.value}
            helperText={metric.helperText}
            highlighted={metric.highlighted}
          />
        ))}
      </section>

      <FinancialHealthSection />

      <RiskProfileForm />
    </main>
  )
}

function App() {
  const [customer, setCustomer] = useState(null)
  const [error, setError] = useState("")

  useEffect(() => {
    fetch(API_URL)
      .then((response) => {
        if (!response.ok) {
          throw new Error("Could not load customer profile")
        }

        return response.json()
      })
      .then((data) => {
        setCustomer(data)
      })
      .catch((err) => {
        setError(err.message)
      })
  }, [])

  if (error) {
    return (
      <div className="app-shell">
        <Header />
        <main className="state-card" role="alert">
          <h2>Unable to load dashboard</h2>
          <p>{error}</p>
        </main>
      </div>
    )
  }

  if (!customer) {
    return (
      <div className="app-shell">
        <Header />
        <main className="state-card" aria-live="polite">
          <div className="loading-dot" />
          <h2>Loading customer profile</h2>
          <p>Fetching the latest customer data from SmartWealth Agent.</p>
        </main>
      </div>
    )
  }

  return (
    <div className="app-shell">
      <Header />
      <Dashboard customer={customer} />
    </div>
  )
}

export default App
