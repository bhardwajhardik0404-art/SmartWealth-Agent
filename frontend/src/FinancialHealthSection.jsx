import { useEffect, useState } from "react"

const FINANCIAL_HEALTH_API_URL = "http://127.0.0.1:8000/financial-health"

function formatCurrency(value) {
  return new Intl.NumberFormat("en-IN", {
    style: "currency",
    currency: "INR",
    maximumFractionDigits: 0,
  }).format(value || 0)
}

function formatPercentage(value) {
  return `${Math.round((value || 0) * 100)}%`
}

function ScoreBar({ label, score, maxScore }) {
  const percentage = maxScore > 0 ? (score / maxScore) * 100 : 0

  return (
    <div className="health-score-row">
      <div className="health-score-row-header">
        <span>{label}</span>
        <strong>
          {score} / {maxScore}
        </strong>
      </div>
      <div className="health-progress-track" aria-hidden="true">
        <div
          className="health-progress-fill"
          style={{ width: `${percentage}%` }}
        />
      </div>
    </div>
  )
}

function HealthList({ title, items }) {
  return (
    <div className="health-list">
      <h3>{title}</h3>
      <ul>
        {items.map((item) => (
          <li key={item}>{item}</li>
        ))}
      </ul>
    </div>
  )
}

function FinancialHealthSection() {
  const [financialHealth, setFinancialHealth] = useState(null)
  const [isLoading, setIsLoading] = useState(true)
  const [error, setError] = useState("")

  useEffect(() => {
    fetch(FINANCIAL_HEALTH_API_URL)
      .then((response) => {
        if (!response.ok) {
          throw new Error("Could not load financial health score")
        }

        return response.json()
      })
      .then((data) => {
        setFinancialHealth(data)
      })
      .catch((err) => {
        setError(err.message)
      })
      .finally(() => {
        setIsLoading(false)
      })
  }, [])

  if (isLoading) {
    return (
      <section className="financial-health-panel" aria-live="polite">
        <p className="section-label">Financial Health</p>
        <div className="recommendations-state">Loading financial health score...</div>
      </section>
    )
  }

  if (error) {
    return (
      <section className="financial-health-panel">
        <p className="section-label">Financial Health</p>
        <div className="risk-message risk-message-error" role="alert">
          {error}
        </div>
      </section>
    )
  }

  return (
    <section className="financial-health-panel" aria-labelledby="financial-health-title">
      <div className="financial-health-header">
        <div>
          <p className="section-label">Financial Health</p>
          <h2 id="financial-health-title">Financial Health Score</h2>
        </div>
        <p>
          A simple score based on emergency fund coverage, savings ratio, idle
          balance, and investment readiness.
        </p>
      </div>

      <div className="health-overview">
        <div className="health-score-card">
          <span>Total Score</span>
          <strong>{financialHealth.total_score}</strong>
          <p>out of 100</p>
          <div>{financialHealth.score_label}</div>
        </div>

        <div className="health-metric-card">
          <span>Monthly Surplus</span>
          <strong>{formatCurrency(financialHealth.monthly_surplus)}</strong>
        </div>

        <div className="health-metric-card">
          <span>Savings Ratio</span>
          <strong>{formatPercentage(financialHealth.savings_ratio)}</strong>
        </div>
      </div>

      <div className="health-breakdown">
        <ScoreBar
          label="Emergency Fund"
          score={financialHealth.emergency_fund_score}
          maxScore={30}
        />
        <ScoreBar
          label="Savings Ratio"
          score={financialHealth.savings_ratio_score}
          maxScore={30}
        />
        <ScoreBar
          label="Idle Balance"
          score={financialHealth.idle_balance_score}
          maxScore={20}
        />
        <ScoreBar
          label="Investment Readiness"
          score={financialHealth.investment_readiness_score}
          maxScore={20}
        />
      </div>

      <div className="health-lists-grid">
        <HealthList title="Strengths" items={financialHealth.strengths} />
        <HealthList
          title="Improvement Areas"
          items={financialHealth.improvement_areas}
        />
      </div>
    </section>
  )
}

export default FinancialHealthSection
