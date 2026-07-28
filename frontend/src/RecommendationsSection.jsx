function formatCurrency(value) {
  return new Intl.NumberFormat("en-IN", {
    style: "currency",
    currency: "INR",
    maximumFractionDigits: 0,
  }).format(value || 0)
}

function getRecommendationClass(productType) {
  const type = productType.toLowerCase()

  if (type.includes("emergency")) {
    return "recommendation-card-safe"
  }

  if (type.includes("fixed deposit")) {
    return "recommendation-card-stable"
  }

  if (type.includes("sip") || type.includes("equity")) {
    return "recommendation-card-growth"
  }

  return ""
}

function RecommendationCard({ recommendation }) {
  return (
    <article
      className={`recommendation-card ${getRecommendationClass(
        recommendation.product_type
      )}`}
    >
      <div className="recommendation-card-header">
        <div>
          <p>{recommendation.product_type}</p>
          <h3>{recommendation.product_name}</h3>
        </div>
        <span>{recommendation.risk_level}</span>
      </div>

      <div className="recommendation-amount">
        <strong>{formatCurrency(recommendation.suggested_amount)}</strong>
        <span>{recommendation.amount_frequency}</span>
      </div>

      <div className="recommendation-copy">
        <p>{recommendation.reason}</p>
        <p>{recommendation.next_action}</p>
      </div>
    </article>
  )
}

function RecommendationsSection({ recommendationsData, isLoading, error }) {
  if (isLoading) {
    return (
      <section className="recommendations-panel" aria-live="polite">
        <p className="section-label">Recommendations</p>
        <div className="recommendations-state">Loading personalized recommendations...</div>
      </section>
    )
  }

  if (error) {
    return (
      <section className="recommendations-panel">
        <p className="section-label">Recommendations</p>
        <div className="risk-message risk-message-error" role="alert">
          {error}
        </div>
      </section>
    )
  }

  if (!recommendationsData) {
    return null
  }

  return (
    <section className="recommendations-panel" aria-labelledby="recommendations-title">
      <div className="recommendations-header">
        <div>
          <p className="section-label">Recommendations</p>
          <h2 id="recommendations-title">Personalized Product Recommendations</h2>
        </div>
        <p>{recommendationsData.ai_summary}</p>
      </div>

      <div className="recommendation-summary-grid">
        <div>
          <span>Customer</span>
          <strong>{recommendationsData.customer_name}</strong>
        </div>
        <div>
          <span>Risk Score</span>
          <strong>{recommendationsData.risk_score}</strong>
        </div>
        <div>
          <span>Risk Category</span>
          <strong>{recommendationsData.risk_category}</strong>
        </div>
        <div>
          <span>Idle Balance</span>
          <strong>{formatCurrency(recommendationsData.idle_balance)}</strong>
        </div>
        <div>
          <span>Monthly Surplus</span>
          <strong>{formatCurrency(recommendationsData.monthly_surplus)}</strong>
        </div>
      </div>

      <div className="recommendation-list">
        {recommendationsData.recommendations.map((recommendation) => (
          <RecommendationCard
            key={`${recommendation.product_type}-${recommendation.product_name}`}
            recommendation={recommendation}
          />
        ))}
      </div>

      <p className="recommendation-disclaimer">{recommendationsData.disclaimer}</p>
    </section>
  )
}

export default RecommendationsSection
