from __future__ import annotations

import streamlit as st


def recommend_feed(weight: float, temperature: float, survival_rate: float) -> tuple[float, float, list[str]]:
    base_feed = 0.18 * weight * 100
    recommended_feed = base_feed
    explanations: list[str] = []

    if weight < 5:
        recommended_feed *= 1.20
        explanations.append("Feed increased due to low shrimp weight.")

    if weight > 15:
        recommended_feed *= 0.90
        explanations.append("Feed reduced due to high shrimp weight.")

    if temperature > 32:
        recommended_feed *= 0.85
        explanations.append("Feed reduced due to high temperature.")

    if survival_rate < 80:
        recommended_feed *= 0.90
        explanations.append("Feed reduced due to low survival rate.")

    if not explanations:
        explanations.append("No adjustment applied. Base feed used.")

    return round(base_feed, 2), round(recommended_feed, 2), explanations


def predict_growth_rate(feed: float, temperature: float) -> float:
    growth_rate = (feed / 100) * 0.5 + (temperature - 25) * 0.1
    return round(growth_rate, 2)


def get_condition_status(temperature: float, survival_rate: float) -> tuple[bool, str, int]:
    risks = 0
    reasons: list[str] = []

    if temperature > 32:
        risks += min(50, int(30 + (temperature - 32) * 12))
        reasons.append("temperature is above 32C")

    if survival_rate < 80:
        risks += min(50, int(30 + (80 - survival_rate) * 2))
        reasons.append("survival is below 80%")

    risk_score = min(100, risks)

    if reasons:
        return False, f"Risky conditions because {', '.join(reasons)}.", risk_score

    if 27 <= temperature <= 31 and survival_rate >= 90:
        return True, "Good conditions for steady shrimp growth and survival.", 10

    return True, "Conditions are acceptable. Continue regular monitoring.", 20


st.set_page_config(
    page_title="Shrimp Feed Optimization System",
    layout="wide",
    initial_sidebar_state="expanded",
)

st.markdown(
    """
<style>
:root {
  --brand: #0f766e;
  --brand-2: #0b4f6c;
  --ink: #17324d;
  --soft-bg: #f4f9fb;
  --panel-bg: #ffffff;
  --panel-border: #d8e4ee;
  --good-bg: #e7f8f3;
  --good-border: #9adcc8;
  --good-text: #0f5c4c;
  --risk-bg: #ffeceb;
  --risk-border: #f8b4b0;
  --risk-text: #8a1d17;
}

.stApp {
  background: linear-gradient(180deg, #f8fbfd 0%, #eef4f8 100%);
}

.hero {
  background: linear-gradient(135deg, var(--brand) 0%, var(--brand-2) 100%);
  color: #ffffff;
  border-radius: 16px;
  padding: 1.15rem 1.25rem;
  margin-bottom: 0.8rem;
  box-shadow: 0 10px 24px rgba(11, 79, 108, 0.22);
}

.hero h1 {
  margin: 0;
  font-size: 1.65rem;
  letter-spacing: 0.2px;
}

.hero p {
  margin: 0.4rem 0 0;
  font-size: 0.96rem;
  opacity: 0.96;
}

.panel {
  background: var(--panel-bg);
  border: 1px solid var(--panel-border);
  border-radius: 14px;
  padding: 0.95rem 1rem;
}

.status-good {
  background: var(--good-bg);
  border: 1px solid var(--good-border);
  color: var(--good-text);
  border-radius: 12px;
  padding: 0.7rem 0.85rem;
  font-weight: 600;
}

.status-risk {
  background: var(--risk-bg);
  border: 1px solid var(--risk-border);
  color: var(--risk-text);
  border-radius: 12px;
  padding: 0.7rem 0.85rem;
  font-weight: 600;
}

.subtle {
  color: #486581;
  font-size: 0.92rem;
}
</style>
""",
    unsafe_allow_html=True,
)

st.markdown(
    """
<div class="hero">
  <h1>Shrimp Feed Optimization System</h1>
  <p>Decision support for feed recommendation, growth estimation, and risk visibility.</p>
</div>
""",
    unsafe_allow_html=True,
)

with st.sidebar:
    st.markdown("### Operating Rules")
    st.markdown("- Base feed = 0.18 x weight x 100")
    st.markdown("- Weight < 5g: +20% feed")
    st.markdown("- Weight > 15g: -10% feed")
    st.markdown("- Temperature > 32C: -15% feed")
    st.markdown("- Survival < 80%: -10% feed")
    st.markdown("---")
    st.markdown("### Growth Formula")
    st.code("Growth = (Feed / 100) * 0.5 + (Temperature - 25) * 0.1", language="text")

left_col, right_col = st.columns([1.6, 1.0], gap="large")

with left_col:
    st.header("Input Parameters")
    shrimp_weight = st.number_input(
        "Shrimp Average Weight (grams)",
        min_value=0.0,
        value=10.0,
        step=0.1,
    )
    water_temperature = st.number_input(
        "Water Temperature (C)",
        min_value=0.0,
        value=28.0,
        step=0.1,
    )
    survival_rate = st.number_input(
        "Survival Rate (%)",
        min_value=0.0,
        max_value=100.0,
        value=90.0,
        step=0.1,
    )
    predict_clicked = st.button("Predict Feed", type="primary", use_container_width=True)

with right_col:
    st.header("Reference Guide")
    st.markdown(
        """
<div class="panel">
  <div><strong>Preferred Temperature:</strong> 27C to 31C</div>
  <div><strong>Risk Trigger:</strong> Above 32C</div>
  <div style="margin-top:0.55rem;"><strong>Preferred Survival:</strong> 90% and above</div>
  <div><strong>Risk Trigger:</strong> Below 80%</div>
  <div class="subtle" style="margin-top:0.65rem;">
    Use results as operational guidance, then validate with pond observations.
  </div>
</div>
""",
        unsafe_allow_html=True,
    )

if predict_clicked:
    base_feed, recommended_feed, explanation_points = recommend_feed(
        weight=shrimp_weight,
        temperature=water_temperature,
        survival_rate=survival_rate,
    )
    predicted_growth = predict_growth_rate(feed=recommended_feed, temperature=water_temperature)
    baseline_growth = predict_growth_rate(feed=base_feed, temperature=water_temperature)

    is_good, status_message, risk_score = get_condition_status(
        temperature=water_temperature,
        survival_rate=survival_rate,
    )

    st.header("Optimization Results")
    m1, m2, m3 = st.columns(3)
    m1.metric(
        "Recommended Feed",
        f"{recommended_feed:.2f} g",
        f"{recommended_feed - base_feed:+.2f} g vs base",
    )
    m2.metric(
        "Predicted Growth",
        f"{predicted_growth:.2f} %",
        f"{predicted_growth - baseline_growth:+.2f} % vs base feed",
    )
    m3.metric("Condition Risk Score", f"{risk_score}/100")

    if is_good:
        st.markdown(f'<div class="status-good">{status_message}</div>', unsafe_allow_html=True)
    else:
        st.markdown(f'<div class="status-risk">{status_message}</div>', unsafe_allow_html=True)

    st.markdown("### Explanation")
    for item in explanation_points:
        st.markdown(f"- {item}")
