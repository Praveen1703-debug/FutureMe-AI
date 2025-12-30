import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import plotly.graph_objects as go
from sklearn.linear_model import LinearRegression
from sklearn.preprocessing import StandardScaler
import warnings
warnings.filterwarnings('ignore')

# Set current page for navbar
st.session_state.current_page = 'Simulation'

# -------------------- PAGE CONFIG --------------------
st.set_page_config(
    page_title="Simulation - FutureMe AI",
    page_icon="🔬",
    layout="wide",
    initial_sidebar_state="expanded"
)

# -------------------- CREATIVE CSS --------------------
st.markdown("""
<style>
/* Global Styles */
* {
    box-sizing: border-box;
}

body {
    font-family: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
    line-height: 1.65;
    letter-spacing: 0.2px;
}

/* Main Content with Animated Background */
.main {
    background: #ffffff;
    color: #1f2937;
    min-height: 100vh;
    position: relative;
    overflow-x: hidden;
}

.main::before {
    content: '';
    position: fixed;
    inset: 0;
    background:
        radial-gradient(circle at 20% 80%, rgba(59, 130, 246, 0.06) 0%, transparent 55%),
        radial-gradient(circle at 80% 20%, rgba(6, 182, 212, 0.06) 0%, transparent 55%),
        radial-gradient(circle at 50% 50%, rgba(139, 92, 246, 0.03) 0%, transparent 60%);
    animation: float 32s ease-in-out infinite;
    pointer-events: none;
    z-index: -1;
}

@keyframes float {
    0%, 100% { transform: translateY(0); }
    33% { transform: translateY(-10px); }
    66% { transform: translateY(8px); }
}

/* Hide default Streamlit elements */
#MainMenu { visibility: hidden; }
footer { visibility: hidden; }
header { visibility: hidden; }

/* Enhanced Cards with Glassmorphism */
.card {
    background: linear-gradient(
        145deg,
        rgba(255, 255, 255, 0.96),
        rgba(248, 250, 252, 0.92)
    );
    border: 1px solid rgba(59, 130, 246, 0.25);
    border-radius: 20px;
    padding: 32px;
    margin-bottom: 32px;
    box-shadow: 0 14px 45px rgba(15, 23, 42, 0.12);
    backdrop-filter: blur(18px);
    transition: transform 0.35s ease, box-shadow 0.35s ease, border-color 0.35s ease;
    position: relative;
    overflow: hidden;
}

.card::before {
    content: '';
    position: absolute;
    inset: 0;
    background: linear-gradient(
        120deg,
        transparent,
        rgba(59, 130, 246, 0.06),
        transparent
    );
    transform: translateX(-100%);
    transition: transform 0.9s ease;
}

.card:hover::before {
    transform: translateX(100%);
}

.card:hover {
    transform: translateY(-6px);
    box-shadow: 0 28px 70px rgba(15, 23, 42, 0.18);
    border-color: rgba(59, 130, 246, 0.45);
}

/* Creative Typography */
h1, h2, h3, h4 {
    color: #0f172a;
    font-weight: 700;
    margin-bottom: 20px;
}

h1 {
    font-size: 3.1rem;
    background: linear-gradient(135deg, #21aec0 0%, #0891b2 100%);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    text-align: center;
    margin-bottom: 18px;
}

h2 {
    font-size: 2.35rem;
    border-bottom: 3px solid #21aec0;
    padding-bottom: 14px;
    display: inline-block;
    margin-bottom: 26px;
}

h3 { font-size: 1.85rem; }
h4 { font-size: 1.45rem; }

p {
    color: #475569;
    margin-bottom: 20px;
    font-size: 1.05rem;
    line-height: 1.75;
}

/* Enhanced Buttons */
.stButton>button {
    background: linear-gradient(135deg, rgba(56, 189, 248, 0.1) 0%, rgba(6, 182, 212, 0.1) 100%);
    color: #0f172a;
    border: 1px solid rgba(56, 189, 248, 0.3);
    border-radius: 16px;
    padding: 16px 32px;
    font-weight: 700;
    font-size: 16px;
    cursor: pointer;
    transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
    box-shadow: 0 8px 25px rgba(56, 189, 248, 0.2);
    text-transform: none;
    letter-spacing: 0.3px;
    position: relative;
    overflow: hidden;
}

.stButton>button::before {
    content: '';
    position: absolute;
    top: 0;
    left: -100%;
    width: 100%;
    height: 100%;
    background: linear-gradient(90deg, transparent, rgba(56, 189, 248, 0.08), transparent);
    transition: left 0.8s;
}

.stButton>button:hover::before {
    left: 100%;
}

.stButton>button:hover {
    transform: translateY(-4px);
    box-shadow: 0 12px 35px rgba(56, 189, 248, 0.3);
    border-color: rgba(56, 189, 248, 0.5);
}

.stButton>button:active {
    transform: translateY(-2px);
}

/* Enhanced Sidebar */
[data-testid="stSidebar"] {
    background: linear-gradient(
        180deg,
        rgba(255,255,255,0.96),
        rgba(248,250,252,0.96)
    );
    border-right: 1px solid rgba(59, 130, 246, 0.25);
    backdrop-filter: blur(18px);
}

/* Enhanced Form Elements */
.stTextInput>div>div>input,
.stNumberInput>div>div>input,
.stSelectbox>div>div>select {
    background: rgba(255,255,255,0.95);
    border: 1.8px solid rgba(59, 130, 246, 0.3);
    border-radius: 12px;
    color: #0f172a;
    padding: 12px 16px;
    font-size: 15px;
    transition: border-color 0.25s ease, box-shadow 0.25s ease;
}

.stTextInput>div>div>input:focus,
.stNumberInput>div>div>input:focus,
.stSelectbox>div>div>select:focus {
    border-color: #3b82f6;
    box-shadow: 0 0 0 3px rgba(59, 130, 246, 0.18);
}

/* Enhanced Metrics */
[data-testid="stMetricValue"] {
    background: linear-gradient(135deg, #22c55e, #16a34a);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    font-weight: 800 !important;
    font-size: 2rem !important;
}

[data-testid="stMetricLabel"] {
    color: #64748b !important;
    font-weight: 600 !important;
}

/* Enhanced Plotly Charts */
.js-plotly-plot {
    border-radius: 16px;
    box-shadow: 0 16px 50px rgba(15, 23, 42, 0.18);
    transition: transform 0.25s ease, box-shadow 0.25s ease;
}

.js-plotly-plot:hover {
    transform: scale(1.015);
    box-shadow: 0 22px 65px rgba(15, 23, 42, 0.25);
}

/* Responsive Design */
@media (max-width: 768px) {
    h1 { font-size: 2.6rem; }
    h2 { font-size: 2rem; }
    .card { padding: 22px; }

    /* Stack input columns */
    .stColumns {
        flex-direction: column;
        gap: 16px;
    }

    .stColumns > div {
        width: 100% !important;
    }

    /* Adjust sidebar */
    [data-testid="stSidebar"] {
        width: 100% !important;
        position: relative !important;
    }

    /* Make charts responsive */
    .js-plotly-plot {
        width: 100% !important;
        height: 400px !important;
    }

    /* Stack metric columns */
    .stMetric {
        margin-bottom: 16px;
    }

    /* Adjust form elements */
    .stTextInput, .stNumberInput, .stSelectbox {
        width: 100%;
    }

    .stTextInput>div>div>input,
    .stNumberInput>div>div>input,
    .stSelectbox>div>div>select {
        font-size: 16px; /* Prevent zoom on iOS */
    }
}

@media (max-width: 480px) {
    h1 { font-size: 2.2rem; }
    h2 { font-size: 1.8rem; }
    h3 { font-size: 1.4rem; }
    .card { padding: 16px; }

    /* Stack navigation vertically */
    .stHorizontalBlock {
        flex-direction: column;
        gap: 8px;
    }

    .stHorizontalBlock > div {
        width: 100% !important;
    }

    /* Adjust charts for very small screens */
    .js-plotly-plot {
        height: 300px !important;
    }

    /* Make buttons full width and touch-friendly */
    .stButton>button {
        width: 100%;
        min-height: 44px;
        font-size: 16px;
    }

    /* Adjust metrics */
    [data-testid="stMetricValue"] {
        font-size: 1.8rem !important;
    }

    [data-testid="stMetricLabel"] {
        font-size: 0.8rem !important;
    }

    /* Stack results display */
    .stColumns:has(.stMetric) {
        flex-direction: column;
        gap: 12px;
    }

    /* Adjust success message */
    .stSuccess {
        font-size: 14px;
    }

    /* Make download button full width */
    .stDownloadButton>button {
        width: 100%;
    }
}


/* Dark Mode Support */
@media (prefers-color-scheme: dark) {
    .main {
        background: #0f172a;
        color: #f1f5f9;
    }

    .main::before {
        background:
            radial-gradient(circle at 20% 80%, rgba(59, 130, 246, 0.1) 0%, transparent 55%),
            radial-gradient(circle at 80% 20%, rgba(6, 182, 212, 0.1) 0%, transparent 55%),
            radial-gradient(circle at 50% 50%, rgba(139, 92, 246, 0.05) 0%, transparent 60%);
    }

    .card {
        background: linear-gradient(145deg, rgba(30,41,59,0.95) 0%, rgba(15,23,42,0.9) 100%);
        border: 1px solid rgba(59, 130, 246, 0.3);
        color: #f1f5f9;
    }

    h1, h2, h3, h4 {
        color: #f1f5f9;
    }

    p {
        color: #cbd5e1;
    }

    .stButton>button {
        background: linear-gradient(135deg, #21aec0, #06b6d4);
        color: #ffffff;
    }

    .stButton>button:hover {
        background: linear-gradient(135deg, #0891b2, #0284c7);
    }

    [data-testid="stSidebar"] {
        background: linear-gradient(180deg, rgba(30,41,59,0.96), rgba(15,23,42,0.96));
        border-right: 1px solid rgba(59, 130, 246, 0.3);
    }

    .stTextInput>div>div>input,
    .stNumberInput>div>div>input,
    .stSelectbox>div>div>select {
        background: rgba(30,41,59,0.95);
        border: 1.8px solid rgba(59, 130, 246, 0.3);
        color: #f1f5f9;
    }

    .stTextInput>div>div>input:focus,
    .stNumberInput>div>div>input:focus,
    .stSelectbox>div>div>select:focus {
        border-color: #3b82f6;
        box-shadow: 0 0 0 3px rgba(59, 130, 246, 0.18);
    }

    [data-testid="stMetricValue"] {
        background: linear-gradient(135deg, #22c55e, #16a34a);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
    }

    [data-testid="stMetricLabel"] {
        color: #94a3b8 !important;
    }

    .js-plotly-plot {
        border-radius: 16px;
        box-shadow: 0 16px 50px rgba(15, 23, 42, 0.3);
    }

    .stAlert {
        border-radius: 16px;
        border: none;
        box-shadow: 0 8px 32px rgba(15, 23, 42, 0.2);
        backdrop-filter: blur(10px);
    }

    .stAlert > div {
        padding: 20px 24px;
        border-radius: 16px;
    }

    /* Override inline styles for better dark mode contrast */
    .card h4 {
        color: #f1f5f9 !important;
    }

    .card p {
        color: #cbd5e1 !important;
    }

    /* Footer text */
    .stCaption {
        color: #94a3b8 !important;
    }

    /* Info and warning messages */
    .stAlert {
        color: #f1f5f9 !important;
    }

    .stAlert > div[role="alert"] {
        color: #f1f5f9 !important;
    }

    /* Metric labels */
    [data-testid="stMetricLabel"] {
        color: #94a3b8 !important;
    }

    /* Subheader text */
    .stSubheader {
        color: #f1f5f9 !important;
    }

    /* Markdown text */
    .stMarkdown {
        color: #cbd5e1 !important;
    }

    /* Success and info messages */
    .stSuccess, .stInfo, .stWarning {
        color: #f1f5f9 !important;
    }
}

/* Utility Classes */
.text-center { text-align: center; }
.mb-4 { margin-bottom: 24px; }
.mt-4 { margin-top: 24px; }
.mb-6 { margin-bottom: 32px; }
.mt-6 { margin-top: 32px; }
</style>
""", unsafe_allow_html=True)

# -------------------- NAVIGATION --------------------
col1, col2, col3, col4 = st.columns(4)
with col1:
    if st.button("🏠 Home", key="nav_home", width='stretch'):
        st.switch_page("futuremeAI.py")
with col2:
    if st.button("🔬 Simulation", key="nav_sim", width='stretch'):
        st.rerun()
with col3:
    if st.button("📊 Insights", key="nav_insights", width='stretch'):
        st.switch_page("pages/Insights.py")
with col4:
    if st.button("ℹ️ About", key="nav_about", width='stretch'):
        st.switch_page("pages/About.py")

st.markdown("---")

# -------------------- HEADER --------------------
st.title("🔬 Advanced Life Simulation")
st.markdown("**Powered by AI Models & Data Science**")

st.markdown("---")

# -------------------- INPUTS --------------------
st.header("📝 Your Profile")

# Basic Info
col1, col2, col3 = st.columns(3)
with col1:
    age = st.slider("Age", 16, 80, 25)
with col2:
    gender = st.selectbox("Gender", ["Male", "Female", "Other"])
with col3:
    location = st.selectbox("Location", ["Urban India", "Rural India", "International"])

# Education & Career
col1, col2, col3 = st.columns(3)
with col1:
    education = st.selectbox(
        "Education Level",
        ["High School", "Undergraduate", "Postgraduate", "Doctorate", "PhD"]
    )
with col2:
    career_field = st.selectbox(
        "Career Field",
        ["Technology", "Healthcare", "Finance", "Education", "Creative", "Other"]
    )
with col3:
    experience = st.slider("Years of Experience", 0, 40, 2)

# Lifestyle Factors
st.subheader("🏃 Lifestyle Factors")
col1, col2, col3, col4 = st.columns(4)
with col1:
    sleep = st.slider("Average Sleep (hrs/day)", 3, 12, 7)
with col2:
    exercise = st.slider("Exercise (days/week)", 0, 7, 3)
with col3:
    learning = st.slider("Learning Hours (hrs/week)", 0, 50, 8)
with col4:
    social = st.slider("Social Connections (scale 1-10)", 1, 10, 6)

# Financial
st.subheader("💰 Financial Details")
col1, col2, col3, col4 = st.columns(4)
with col1:
    income = st.slider("Monthly Income (₹)", 0, 500000, 30000, step=5000)
with col2:
    savings = st.slider("Savings Rate (%)", 0, 80, 20)
with col3:
    debt = st.slider("Monthly Debt Payments (₹)", 0, 100000, 5000, step=1000)
with col4:
    investments = st.slider("Investment Rate (%)", 0, 50, 10)

# Goals & Preferences
st.subheader("🎯 Goals & Preferences")
col1, col2 = st.columns(2)
with col1:
    primary_goal = st.selectbox(
        "Primary Goal",
        ["Career Advancement", "Financial Independence", "Work-Life Balance", "Entrepreneurship", "Early Retirement"]
    )
with col2:
    risk_tolerance = st.selectbox(
        "Risk Tolerance",
        ["Conservative", "Moderate", "Aggressive"]
    )

st.markdown("---")

# -------------------- MAIN SIMULATION BUTTON --------------------
col1, col2, col3 = st.columns([1, 2, 1])
with col2:
    run_simulation = st.button("🚀 Run Advanced Simulation", type="primary", width='stretch')

st.markdown("---")

# -------------------- ADVANCED SIMULATION MODEL --------------------
@st.cache_data
def advanced_simulation_model(inputs):
    """Advanced simulation using ML-based projections"""
    # Unpack inputs
    age, sleep, exercise, learning, social, income, savings, debt, investments = inputs[:9]
    education_level = inputs[9]
    career_field = inputs[10]
    experience = inputs[11]
    risk_tolerance = inputs[12]

    # Education multiplier
    edu_mult = {"High School": 1.0, "Undergraduate": 1.2, "Postgraduate": 1.4, "Doctorate": 1.6, "PhD": 1.8}[education_level]

    # Career field multipliers
    career_mult = {
        "Technology": 1.5, "Healthcare": 1.3, "Finance": 1.4,
        "Education": 1.1, "Creative": 1.2, "Other": 1.0
    }[career_field]

    # Risk multipliers
    risk_mult = {"Conservative": 0.8, "Moderate": 1.0, "Aggressive": 1.3}[risk_tolerance]

    # Lifestyle score calculation
    lifestyle_base = (sleep * 8 + exercise * 6 + learning * 7 + social * 5) / 100
    lifestyle_score = min(100, lifestyle_base * edu_mult * 1.2)

    # Income growth model (ML-based)
    years = np.arange(0, 21, 1)
    base_growth_rate = 0.05 + (learning * 0.002) + (experience * 0.01) + (edu_mult - 1) * 0.02

    # Compound growth with diminishing returns
    income_projection = []
    current_income = income
    for year in years:
        growth = base_growth_rate * career_mult * risk_mult * (1 - year/50)  # Diminishing returns
        current_income *= (1 + growth)
        income_projection.append(current_income)

    # Savings and investment projections
    savings_projection = []
    investment_projection = []
    net_worth_projection = []

    current_savings = income * (savings/100) * 12  # Annual savings
    current_investments = current_savings * (investments/100)
    current_net_worth = current_savings + current_investments - debt * 12

    for year in years:
        # Savings growth
        current_savings += income_projection[year] * (savings/100) * 12
        current_savings *= 1.03  # 3% inflation adjustment

        # Investment growth (higher return)
        investment_return = 0.08 if risk_tolerance == "Aggressive" else 0.06 if risk_tolerance == "Moderate" else 0.04
        current_investments = (current_investments + income_projection[year] * (investments/100) * 12) * (1 + investment_return)

        # Net worth
        current_net_worth = current_savings + current_investments - debt * 12 * (1 - year/30)  # Debt reduction

        savings_projection.append(current_savings / 12)  # Monthly
        investment_projection.append(current_investments / 12)
        net_worth_projection.append(current_net_worth)

    # Health projection
    health_score = min(100, 80 + (sleep - 7) * 2 + exercise * 3 - (age - 25) * 0.5)
    health_projection = [health_score * (1 - year * 0.005) for year in years]  # Gradual decline

    # Career satisfaction
    career_satisfaction = min(100, (experience * 2 + learning * 3 + social * 2) * career_mult)
    career_projection = [min(100, career_satisfaction + year * 0.5) for year in years]

    return {
        'years': years,
        'income': np.array(income_projection),
        'savings': np.array(savings_projection),
        'investments': np.array(investment_projection),
        'net_worth': np.array(net_worth_projection),
        'health': np.array(health_projection),
        'career': np.array(career_projection),
        'lifestyle': lifestyle_score
    }

# -------------------- RUN SIMULATION --------------------
if run_simulation or st.sidebar.button("🚀 Run Advanced Simulation", type="primary"):
    with st.spinner("Running AI-powered simulation..."):
        inputs = [
            age, sleep, exercise, learning, social, income, savings, debt, investments,
            education, career_field, experience, risk_tolerance
        ]

        results = advanced_simulation_model(inputs)

    # -------------------- RESULTS DISPLAY --------------------
    st.success("Simulation Complete! 🎉")

    # Key Metrics
    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric("Current Lifestyle Score", f"{results['lifestyle']:.1f}/100")

    with col2:
        st.metric("20Y Projected Income", f"₹{results['income'][-1]:,.0f}")

    with col3:
        st.metric("20Y Net Worth", f"₹{results['net_worth'][-1]:,.0f}")

    with col4:
        st.metric("20Y Health Score", f"{results['health'][-1]:.1f}/100")

    st.divider()

    # Interactive Charts using Plotly
    st.subheader("📊 Multi-Dimensional Projections")

    # Income & Savings
    fig1 = go.Figure()
    fig1.add_trace(go.Scatter(x=results['years'], y=results['income'], name='Income', line=dict(color='#38bdf8')))
    fig1.add_trace(go.Scatter(x=results['years'], y=results['savings'], name='Savings', line=dict(color='#22c55e')))
    fig1.add_trace(go.Scatter(x=results['years'], y=results['investments'], name='Investments', line=dict(color='#f59e0b')))
    fig1.update_layout(
        title="Financial Growth Trajectory",
        xaxis_title="Years",
        yaxis_title="Monthly Amount (₹)",
        template="plotly_dark"
    )
    st.plotly_chart(fig1)

    # Net Worth
    fig2 = go.Figure()
    fig2.add_trace(go.Scatter(x=results['years'], y=results['net_worth'], fill='tozeroy', line=dict(color='#8b5cf6')))
    fig2.update_layout(
        title="Net Worth Accumulation",
        xaxis_title="Years",
        yaxis_title="Total Net Worth (₹)",
        template="plotly_dark"
    )
    st.plotly_chart(fig2)

    # Health & Career
    col1, col2 = st.columns(2)

    with col1:
        fig3 = go.Figure()
        fig3.add_trace(go.Scatter(x=results['years'], y=results['health'], line=dict(color='#ef4444')))
        fig3.update_layout(title="Health Score Projection", template="plotly_dark")
        st.plotly_chart(fig3, width='stretch')

    with col2:
        fig4 = go.Figure()
        fig4.add_trace(go.Scatter(x=results['years'], y=results['career'], line=dict(color='#06b6d4')))
        fig4.update_layout(title="Career Satisfaction Projection", template="plotly_dark")
        st.plotly_chart(fig4)

    # -------------------- AI INSIGHTS --------------------
    st.subheader("🤖 AI-Powered Insights")

    insights = []

    if results['lifestyle'] < 70:
        insights.append("⚠️ Your lifestyle score indicates room for improvement in health habits.")
    if results['income'][-1] / results['income'][0] < 2:
        insights.append("📈 Consider increasing learning and skill development for better career growth.")
    if results['net_worth'][-1] < results['income'][-1] * 240:  # 20 years * 12 months
        insights.append("💰 Your savings rate may need adjustment for long-term financial security.")
    if results['health'][-1] < 60:
        insights.append("🏥 Prioritize health investments to maintain quality of life.")

    if insights:
        for insight in insights:
            st.warning(insight)
    else:
        st.success("🎯 Your current trajectory looks promising! Keep up the good work.")

    # -------------------- PERSONALIZED RECOMMENDATIONS --------------------
    st.subheader("🎯 Personalized Action Plan")

    recommendations = []

    # Health recommendations
    if sleep < 7:
        recommendations.append("🌙 **Sleep**: Aim for 7-9 hours nightly. Consider sleep tracking apps.")
    if exercise < 3:
        recommendations.append("🏃 **Exercise**: Target 150 minutes of moderate activity weekly.")
    if learning < 5:
        recommendations.append("📚 **Learning**: Dedicate 1 hour daily to skill development.")

    # Financial recommendations
    if savings < 20:
        recommendations.append("💵 **Savings**: Increase to 20-30% of income through automated transfers.")
    if investments < 10:
        recommendations.append("📊 **Investments**: Start with index funds or ETFs for long-term growth.")

    # Career recommendations
    if experience < 5 and career_field == "Technology":
        recommendations.append("💻 **Career**: Focus on in-demand skills like AI, cloud computing.")
    elif primary_goal == "Entrepreneurship":
        recommendations.append("🚀 **Entrepreneurship**: Network with mentors and validate business ideas.")

    # Display recommendations
    if recommendations:
        for rec in recommendations:
            st.info(rec)
    else:
        st.success("✅ Your habits are already optimized! Focus on consistency.")

    # -------------------- EXPORT RESULTS --------------------
    st.subheader("📤 Export Your Results")

    # Create summary DataFrame
    summary_df = pd.DataFrame({
        'Year': results['years'],
        'Monthly Income': results['income'],
        'Monthly Savings': results['savings'],
        'Monthly Investments': results['investments'],
        'Net Worth': results['net_worth'],
        'Health Score': results['health'],
        'Career Satisfaction': results['career']
    })

    csv = summary_df.to_csv(index=False)
    st.download_button(
        label="📊 Download Full Report (CSV)",
        data=csv,
        file_name="futureme_ai_simulation.csv",
        mime="text/csv"
    )

else:
    st.info("👈 Adjust your parameters in the sidebar and click **Run Advanced Simulation** to see your future projections!")

# -------------------- FOOTER --------------------
st.markdown("---")
st.caption("FutureMe AI • Advanced Simulation Engine • Powered by Machine Learning")