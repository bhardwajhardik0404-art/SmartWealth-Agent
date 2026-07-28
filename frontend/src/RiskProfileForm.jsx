import { useState } from "react"
import RecommendationsSection from "./RecommendationsSection"

const RISK_API_URL = "http://127.0.0.1:8000/risk/profile"
const RECOMMENDATIONS_API_URL = "http://127.0.0.1:8000/recommendations/personalized"

const initialAnswers = {
  investment_horizon: "long",
  risk_tolerance: "medium",
  investment_experience: "beginner",
  reaction_to_loss: "wait",
}

const questionFields = [
  {
    name: "investment_horizon",
    label: "Investment Horizon",
    options: ["short", "medium", "long"],
  },
  {
    name: "risk_tolerance",
    label: "Risk Tolerance",
    options: ["low", "medium", "high"],
  },
  {
    name: "investment_experience",
    label: "Investment Experience",
    options: ["beginner", "intermediate", "advanced"],
  },
  {
    name: "reaction_to_loss",
    label: "Reaction to Loss",
    options: ["withdraw", "wait", "invest_more"],
  },
]

function formatOptionLabel(value) {
  return value
    .split("_")
    .map((word) => word.charAt(0).toUpperCase() + word.slice(1))
    .join(" ")
}

function RiskProfileForm() {
  const [answers, setAnswers] = useState(initialAnswers)
  const [riskResult, setRiskResult] = useState(null)
  const [isLoading, setIsLoading] = useState(false)
  const [error, setError] = useState("")
  const [recommendationsData, setRecommendationsData] = useState(null)
  const [isRecommendationsLoading, setIsRecommendationsLoading] = useState(false)
  const [recommendationsError, setRecommendationsError] = useState("")

  function handleChange(event) {
    const { name, value } = event.target

    setAnswers((currentAnswers) => ({
      ...currentAnswers,
      [name]: value,
    }))
    setRecommendationsData(null)
    setRecommendationsError("")
  }

  function handleSubmit(event) {
    event.preventDefault()
    setIsLoading(true)
    setError("")
    setRiskResult(null)
    setRecommendationsData(null)
    setRecommendationsError("")

    fetch(RISK_API_URL, {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
      },
      body: JSON.stringify(answers),
    })
      .then((response) => {
        if (!response.ok) {
          throw new Error("Could not calculate risk profile")
        }

        return response.json()
      })
      .then((data) => {
        setRiskResult(data)
      })
      .catch((err) => {
        setError(err.message)
      })
      .finally(() => {
        setIsLoading(false)
      })
  }

  function handleRecommendationsClick() {
    setIsRecommendationsLoading(true)
    setRecommendationsError("")
    setRecommendationsData(null)

    fetch(RECOMMENDATIONS_API_URL, {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
      },
      body: JSON.stringify(answers),
    })
      .then((response) => {
        if (!response.ok) {
          throw new Error("Could not load personalized recommendations")
        }

        return response.json()
      })
      .then((data) => {
        setRecommendationsData(data)
      })
      .catch((err) => {
        setRecommendationsError(err.message)
      })
      .finally(() => {
        setIsRecommendationsLoading(false)
      })
  }

  return (
    <>
      <section className="risk-panel" aria-labelledby="risk-profile-title">
        <div className="risk-panel-header">
          <div>
            <p className="section-label">Risk Profiling</p>
            <h2 id="risk-profile-title">Calculate Customer Risk Profile</h2>
          </div>
          <p>
            Answer four simple questions to estimate the customer's risk score and
            category.
          </p>
        </div>

        <form className="risk-form" onSubmit={handleSubmit}>
          <div className="risk-fields">
            {questionFields.map((field) => (
              <label className="risk-field" key={field.name}>
                <span>{field.label}</span>
                <select
                  name={field.name}
                  value={answers[field.name]}
                  onChange={handleChange}
                >
                  {field.options.map((option) => (
                    <option value={option} key={option}>
                      {formatOptionLabel(option)}
                    </option>
                  ))}
                </select>
              </label>
            ))}
          </div>

          <button className="risk-submit" type="submit" disabled={isLoading}>
            {isLoading ? "Calculating..." : "Calculate My Risk Profile"}
          </button>
        </form>

        {error && (
          <div className="risk-message risk-message-error" role="alert">
            {error}
          </div>
        )}

        {riskResult && (
          <div className="risk-result" aria-live="polite">
            <div>
              <span>Risk Score</span>
              <strong>{riskResult.risk_score}</strong>
            </div>
            <div>
              <span>Risk Category</span>
              <strong>{riskResult.risk_category}</strong>
            </div>
            <p>{riskResult.explanation}</p>
          </div>
        )}

        {riskResult && (
          <button
            className="recommendations-button"
            type="button"
            disabled={isRecommendationsLoading}
            onClick={handleRecommendationsClick}
          >
            {isRecommendationsLoading
              ? "Loading Recommendations..."
              : "Get Personalized Recommendations"}
          </button>
        )}
      </section>

      <RecommendationsSection
        recommendationsData={recommendationsData}
        isLoading={isRecommendationsLoading}
        error={recommendationsError}
      />
    </>
  )
}

export default RiskProfileForm
