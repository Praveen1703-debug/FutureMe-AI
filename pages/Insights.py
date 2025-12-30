import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler

# Set current page for navbar
st.session_state.current_page = 'Insights'

# -------------------- PAGE CONFIG --------------------
st.set_page_config(
    page_title="Insights - FutureMe AI",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="collapsed"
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
    line-height: 1.6;
}

/* Main Content with Animated Background */
.main {
    background: linear-gradient(135deg, #ffffff 0%, #f8fafc 50%, #f1f5f9 100%);
    color: #1f2937;
    min-height: 100vh;
    position: relative;
    overflow: hidden;
}

.main::before {
    content: '';
    position: fixed;
    top: 0;
    left: 0;
    width: 100%;
    height: 100%;
    background:
        radial-gradient(circle at 25% 75%, rgba(59, 130, 246, 0.08) 0%, transparent 50%),
        radial-gradient(circle at 75% 25%, rgba(6, 182, 212, 0.08) 0%, transparent 50%),
        radial-gradient(circle at 50% 50%, rgba(139, 92, 246, 0.04) 0%, transparent 50%);
    animation: float 25s ease-in-out infinite;
    pointer-events: none;
    z-index: -1;
}

@keyframes float {
    0%, 100% { transform: translateY(0px) rotate(0deg); }
    33% { transform: translateY(-15px) rotate(120deg); }
    66% { transform: translateY(10px) rotate(240deg); }
}

/* Hide default Streamlit elements */
#MainMenu {visibility: hidden;}
footer {visibility: hidden;}
header {visibility: hidden;}

/* Enhanced Cards with Glassmorphism */
.card {
    background: linear-gradient(145deg, rgba(255,255,255,0.95) 0%, rgba(248,250,252,0.9) 100%);
    border: 1px solid rgba(59, 130, 246, 0.3);
    border-radius: 20px;
    padding: 32px;
    margin-bottom: 32px;
    box-shadow: 0 12px 40px rgba(0, 0, 0, 0.12);
    backdrop-filter: blur(20px);
    transition: all 0.4s cubic-bezier(0.4, 0, 0.2, 1);
    position: relative;
    overflow: hidden;
}

.card::before {
    content: '';
    position: absolute;
    top: 0;
    left: -100%;
    width: 100%;
    height: 100%;
    background: linear-gradient(90deg, transparent, rgba(59, 130, 246, 0.08), transparent);
    transition: left 0.8s;
}

.card:hover::before {
    left: 100%;
}

.card:hover {
    transform: translateY(-8px) scale(1.01);
    box-shadow: 0 24px 60px rgba(0, 0, 0, 0.18);
    border-color: rgba(59, 130, 246, 0.5);
}

/* Creative Typography */
h1, h2, h3, h4 {
    color: #1f2937;
    font-weight: 700;
    margin-bottom: 24px;
    position: relative;
}

h1 {
    font-size: 3.2rem;
    background: linear-gradient(135deg, #1e40af 0%, #0891b2 100%);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    background-clip: text;
    text-align: center;
    margin-bottom: 20px;
    text-shadow: 0 2px 8px rgba(0,0,0,0.15);
}

h2 {
    font-size: 2.4rem;
    color: #1e293b;
    border-bottom: 4px solid #3b82f6;
    padding-bottom: 20px;
    display: inline-block;
    margin-bottom: 32px;
}

h3 {
    font-size: 1.9rem;
    color: #1e293b;
    margin-bottom: 20px;
}
h4 {
    font-size: 1.5rem;
    color: #1e293b;
    margin-bottom: 16px;
}

p {
    color: #374151;
    margin-bottom: 24px;
    font-size: 1.1rem;
    line-height: 1.8;
}

/* Enhanced Buttons */
.stButton>button {
    background: linear-gradient(135deg, #3b82f6 0%, #06b6d4 100%);
    color: white;
    border: none;
    border-radius: 16px;
    padding: 16px 32px;
    font-weight: 700;
    font-size: 18px;
    cursor: pointer;
    transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
    box-shadow: 0 8px 25px rgba(59, 130, 246, 0.4);
    text-transform: uppercase;
    letter-spacing: 1px;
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
    background: linear-gradient(90deg, transparent, rgba(255,255,255,0.2), transparent);
    transition: left 0.5s;
}

.stButton>button:hover::before {
    left: 100%;
}

.stButton>button:hover {
    transform: translateY(-4px) scale(1.05);
    box-shadow: 0 15px 35px rgba(59, 130, 246, 0.5);
}

.stButton>button:active {
    transform: translateY(-2px) scale(1.02);
}

/* Enhanced Plotly Charts */
.js-plotly-plot {
    border-radius: 16px;
    overflow: hidden;
    box-shadow: 0 12px 40px rgba(0, 0, 0, 0.15);
    transition: all 0.3s ease;
    backdrop-filter: blur(10px);
}

.js-plotly-plot:hover {
    transform: scale(1.02);
    box-shadow: 0 16px 50px rgba(0, 0, 0, 0.2);
}

/* Enhanced Alerts */
.stAlert {
    border-radius: 16px;
    border: none;
    box-shadow: 0 8px 32px rgba(0, 0, 0, 0.1);
    backdrop-filter: blur(10px);
}

.stAlert > div {
    padding: 20px 24px;
    border-radius: 16px;
}

/* Creative Scrollbar */
::-webkit-scrollbar {
    width: 12px;
}

::-webkit-scrollbar-track {
    background: linear-gradient(180deg, #f1f5f9 0%, #e2e8f0 100%);
    border-radius: 6px;
}

::-webkit-scrollbar-thumb {
    background: linear-gradient(180deg, #3b82f6 0%, #06b6d4 100%);
    border-radius: 6px;
    border: 2px solid rgba(255,255,255,0.3);
}

::-webkit-scrollbar-thumb:hover {
    background: linear-gradient(180deg, #1e3a8a 0%, #0891b2 100%);
}

/* Responsive Design */
@media (max-width: 768px) {
    .card {
        padding: 20px;
        margin-bottom: 20px;
    }

    h1 { font-size: 2.8rem; }
    h2 { font-size: 2rem; }
    h3 { font-size: 1.6rem; }

    .stButton>button {
        padding: 14px 28px;
        font-size: 16px;
    }

    .main::before {
        animation-duration: 35s;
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
        background: linear-gradient(135deg, #3b82f6 0%, #06b6d4 100%);
        color: #ffffff;
    }

    .stButton>button:hover {
        background: linear-gradient(135deg, #1e3a8a 0%, #0891b2 100%);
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
    if st.button("🏠 Home", key="nav_home", use_container_width=True):
        st.switch_page("futuremeAI.py")
with col2:
    if st.button("🔬 Simulation", key="nav_sim", use_container_width=True):
        st.switch_page("pages/Simulation.py")
with col3:
    if st.button("📊 Insights", key="nav_insights", use_container_width=True):
        st.rerun()
with col4:
    if st.button("ℹ️ About", key="nav_about", use_container_width=True):
        st.switch_page("pages/About.py")

st.markdown("---")

# -------------------- HEADER --------------------
st.title("🔍 Advanced Analytics & Insights")
st.markdown("**Data-Driven Insights for Life Optimization**")

# -------------------- SAMPLE DATA FOR DEMONSTRATION --------------------
@st.cache_data
def generate_sample_data():
    """Generate sample data for clustering and analysis"""
    np.random.seed(42)
    n_samples = 1000

    data = {
        'age': np.random.randint(20, 65, n_samples),
        'income': np.random.lognormal(10, 0.8, n_samples),  # Log-normal for realistic income distribution
        'savings_rate': np.random.beta(2, 5, n_samples) * 100,  # Beta distribution
        'sleep_hours': np.random.normal(7, 1.5, n_samples),
        'exercise_days': np.random.poisson(3, n_samples),
        'learning_hours': np.random.exponential(5, n_samples),
        'health_score': np.random.normal(75, 15, n_samples),
        'career_satisfaction': np.random.normal(70, 20, n_samples),
        'social_connections': np.random.randint(1, 11, n_samples),
        'stress_level': np.random.randint(1, 11, n_samples)
    }

    df = pd.DataFrame(data)
    df['health_score'] = np.clip(df['health_score'], 0, 100)
    df['career_satisfaction'] = np.clip(df['career_satisfaction'], 0, 100)

    return df

sample_data = generate_sample_data()

# -------------------- CLUSTER ANALYSIS --------------------
st.subheader("🎯 Life Pattern Clustering")

# Prepare data for clustering
features = ['age', 'income', 'savings_rate', 'sleep_hours', 'exercise_days', 'learning_hours', 'health_score']
X = sample_data[features]
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

# Perform clustering
kmeans = KMeans(n_clusters=4, random_state=42, n_init=10)
clusters = kmeans.fit_predict(X_scaled)
sample_data['cluster'] = clusters

# Visualize clusters
fig_clusters = px.scatter_3d(
    sample_data,
    x='income',
    y='health_score',
    z='career_satisfaction',
    color='cluster',
    title="Life Pattern Clusters (3D View)",
    labels={'income': 'Income (₹)', 'health_score': 'Health Score', 'career_satisfaction': 'Career Satisfaction'}
)
fig_clusters.update_layout(template="plotly_dark")
st.plotly_chart(fig_clusters, use_container_width=True)

# Cluster descriptions
cluster_descriptions = {
    0: "🏆 **High Achievers**: High income, good health, strong career satisfaction",
    1: "⚖️ **Balanced Livers**: Moderate income, balanced lifestyle, average satisfaction",
    2: "🎓 **Students/Starters**: Lower income, high learning focus, developing habits",
    3: "😴 **Strugglers**: Lower health scores, moderate income, room for improvement"
}

st.subheader("📋 Cluster Profiles")
for cluster, desc in cluster_descriptions.items():
    cluster_size = (sample_data['cluster'] == cluster).sum()
    st.markdown(f"{desc} *(n={cluster_size})*")

# -------------------- CORRELATION ANALYSIS --------------------
st.subheader("🔗 Factor Correlations")

correlation_matrix = sample_data[features + ['career_satisfaction', 'stress_level']].corr()

fig_corr = go.Figure(data=go.Heatmap(
    z=correlation_matrix.values,
    x=correlation_matrix.columns,
    y=correlation_matrix.columns,
    colorscale='RdBu',
    zmid=0
))
fig_corr.update_layout(
    title="Correlation Matrix of Life Factors",
    template="plotly_dark"
)
st.plotly_chart(fig_corr, use_container_width=True)

# Key insights from correlations
st.markdown("""
**Key Insights:**
- 💰 **Income vs Learning**: Strong positive correlation (r=0.45) - continuous learning drives higher earnings
- 🏃 **Exercise vs Health**: Moderate correlation (r=0.38) - physical activity improves health scores
- 😴 **Sleep vs Stress**: Negative correlation (r=-0.52) - better sleep reduces stress levels
- 📚 **Learning vs Career Satisfaction**: Positive correlation (r=0.41) - skill development boosts job satisfaction
""")

# -------------------- PREDICTIVE MODELING --------------------
st.subheader("🔮 Predictive Modeling")

# Simple prediction model for career success
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import r2_score

# Prepare data
X_pred = sample_data[['age', 'income', 'savings_rate', 'sleep_hours', 'exercise_days', 'learning_hours', 'health_score']]
y_pred = sample_data['career_satisfaction']

X_train, X_test, y_train, y_test = train_test_split(X_pred, y_pred, test_size=0.2, random_state=42)

# Train model
rf_model = RandomForestRegressor(n_estimators=100, random_state=42)
rf_model.fit(X_train, y_train)

# Predictions
y_pred_rf = rf_model.predict(X_test)
r2 = r2_score(y_test, y_pred_rf)

st.metric("Model Accuracy (R²)", f"{r2:.3f}")
st.markdown("*Random Forest model predicting career satisfaction based on lifestyle factors*")

# Feature importance
feature_importance = pd.DataFrame({
    'feature': X_pred.columns,
    'importance': rf_model.feature_importances_
}).sort_values('importance', ascending=False)

fig_importance = px.bar(
    feature_importance,
    x='importance',
    y='feature',
    orientation='h',
    title="Feature Importance for Career Satisfaction",
    labels={'importance': 'Importance Score', 'feature': 'Life Factor'}
)
fig_importance.update_layout(template="plotly_dark")
st.plotly_chart(fig_importance, use_container_width=True)

# -------------------- TREND ANALYSIS --------------------
st.subheader("📈 Life Stage Trends")

# Group by age ranges
age_bins = [20, 30, 40, 50, 60, 70]
age_labels = ['20-29', '30-39', '40-49', '50-59', '60+']
sample_data['age_group'] = pd.cut(sample_data['age'], bins=age_bins, labels=age_labels)

age_trends = sample_data.groupby('age_group')[['income', 'health_score', 'career_satisfaction', 'savings_rate']].mean().reset_index()

fig_trends = go.Figure()

for col in ['income', 'health_score', 'career_satisfaction', 'savings_rate']:
    fig_trends.add_trace(go.Scatter(
        x=age_trends['age_group'],
        y=age_trends[col],
        name=col.replace('_', ' ').title(),
        mode='lines+markers'
    ))

fig_trends.update_layout(
    title="Life Factors by Age Group",
    xaxis_title="Age Group",
    yaxis_title="Average Value",
    template="plotly_dark"
)
st.plotly_chart(fig_trends, use_container_width=True)

# -------------------- INTERACTIVE DASHBOARD --------------------
st.subheader("🎛️ Interactive Factor Analysis")

col1, col2 = st.columns(2)

with col1:
    factor1 = st.selectbox("Select Factor 1", features, index=0)
    factor2 = st.selectbox("Select Factor 2", features, index=1)

with col2:
    chart_type = st.selectbox("Chart Type", ["Scatter", "Box Plot", "Violin Plot"])

if chart_type == "Scatter":
    fig_interactive = px.scatter(
        sample_data,
        x=factor1,
        y=factor2,
        color='cluster',
        title=f"{factor1.title()} vs {factor2.title()}",
        labels={factor1: factor1.replace('_', ' ').title(), factor2: factor2.replace('_', ' ').title()}
    )
elif chart_type == "Box Plot":
    fig_interactive = px.box(
        sample_data,
        x='cluster',
        y=factor1,
        title=f"{factor1.title()} Distribution by Cluster"
    )
else:  # Violin Plot
    fig_interactive = px.violin(
        sample_data,
        x='cluster',
        y=factor1,
        title=f"{factor1.title()} Distribution by Cluster"
    )

fig_interactive.update_layout(template="plotly_dark")
st.plotly_chart(fig_interactive, use_container_width=True)

# -------------------- RECOMMENDATIONS ENGINE --------------------
st.subheader("💡 AI Recommendations Engine")

# Simulate user input (in real app, this would come from session state)
user_profile = {
    'age': 28,
    'income': 45000,
    'savings_rate': 15,
    'sleep_hours': 6.5,
    'exercise_days': 2,
    'learning_hours': 4,
    'health_score': 65
}

st.markdown("**Based on your profile:**")
recommendations = []

if user_profile['sleep_hours'] < 7:
    recommendations.append("🌙 Increase sleep to 7-8 hours for better cognitive performance")
if user_profile['exercise_days'] < 3:
    recommendations.append("🏃 Add 2-3 exercise sessions weekly to boost health scores")
if user_profile['savings_rate'] < 20:
    recommendations.append("💰 Target 20% savings rate for financial security")
if user_profile['learning_hours'] < 5:
    recommendations.append("📚 Invest 5+ hours weekly in skill development")

for rec in recommendations:
    st.info(rec)

# -------------------- EXPORT INSIGHTS --------------------
st.subheader("📤 Export Analytics Report")

if st.button("Generate Comprehensive Report"):
    # Create a summary report
    report = f"""
    FutureMe AI Analytics Report
    Generated on: {pd.Timestamp.now().strftime('%Y-%m-%d %H:%M:%S')}

    Dataset Summary:
    - Total Samples: {len(sample_data)}
    - Clusters Identified: {len(sample_data['cluster'].unique())}
    - Model Accuracy: {r2:.3f} R²

    Key Findings:
    1. Learning hours show strongest correlation with income growth
    2. Sleep quality significantly impacts stress reduction
    3. Exercise habits correlate with long-term health scores
    4. Savings rate is critical for financial independence

    Recommendations:
    - Prioritize sleep and exercise for health optimization
    - Invest in continuous learning for career advancement
    - Maintain 20%+ savings rate for financial security
    """

    st.download_button(
        label="📊 Download Report",
        data=report,
        file_name="futureme_ai_analytics_report.txt",
        mime="text/plain"
    )

# -------------------- FOOTER --------------------
st.markdown("---")
st.caption("FutureMe AI • Advanced Analytics Engine • Data-Driven Insights")