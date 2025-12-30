import streamlit as st

# -------------------- PAGE CONFIG --------------------
st.set_page_config(
    page_title="About - FutureMe AI",
    page_icon="ℹ️",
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

/* Team cards */
.team-card {
    text-align: center;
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

.team-card::before {
    content: '';
    position: absolute;
    top: 0;
    left: -100%;
    width: 100%;
    height: 100%;
    background: linear-gradient(90deg, transparent, rgba(59, 130, 246, 0.08), transparent);
    transition: left 0.8s;
}

.team-card:hover::before {
    left: 100%;
}

.team-card:hover {
    transform: translateY(-8px) scale(1.01);
    box-shadow: 0 24px 60px rgba(0, 0, 0, 0.18);
    border-color: rgba(59, 130, 246, 0.5);
}

/* Creative Typography */
h1, h2, h3, h4 {
    color: white;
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

/* USP items */
.usp-item {
    background: linear-gradient(135deg, rgba(56, 189, 248, 0.1) 0%, rgba(6, 182, 212, 0.1) 100%);
    border: 1px solid rgba(56, 189, 248, 0.3);
    border-radius: 16px;
    padding: 24px;
    margin-bottom: 20px;
    transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
}

.usp-item:hover {
    transform: translateY(-4px);
    box-shadow: 0 12px 32px rgba(56, 189, 248, 0.2);
    border-color: rgba(56, 189, 248, 0.5);
}

/* USP cards without border */
.usp-card {
    background: linear-gradient(145deg, rgba(255,255,255,0.95) 0%, rgba(248,250,252,0.9) 100%);
    border: none;
    border-radius: 20px;
    padding: 32px;
    margin-bottom: 32px;
    box-shadow: 0 12px 40px rgba(0, 0, 0, 0.12);
    backdrop-filter: blur(20px);
    transition: all 0.4s cubic-bezier(0.4, 0, 0.2, 1);
    position: relative;
    overflow: hidden;
}

.usp-card::before {
    content: '';
    position: absolute;
    top: 0;
    left: -100%;
    width: 100%;
    height: 100%;
    background: linear-gradient(90deg, transparent, rgba(59, 130, 246, 0.08), transparent);
    transition: left 0.8s;
}

.usp-card:hover::before {
    left: 100%;
}

.usp-card:hover {
    transform: translateY(-8px) scale(1.01);
    box-shadow: 0 24px 60px rgba(0, 0, 0, 0.18);
}

/* Roadmap */
.roadmap-item {
    background: linear-gradient(135deg, rgba(34, 197, 94, 0.1) 0%, rgba(34, 197, 94, 0.05) 100%);
    border-left: 4px solid #22c55e;
    border-radius: 12px;
    padding: 20px 24px;
    margin-bottom: 16px;
}

/* Enhanced Buttons */
.stButton>button {
    background: linear-gradient(135deg, rgba(56, 189, 248, 0.1) 0%, rgba(6, 182, 212, 0.1) 100%);
    color: white;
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
    .card, .team-card {
        padding: 20px;
        margin-bottom: 20px;
    }

    h1 { font-size: 2.8rem; }
    h2 { font-size: 2rem; }
    h3 { font-size: 1.6rem; }

    .usp-item {
        padding: 20px;
    }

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

    .card, .team-card {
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

    .usp-item {
        background: linear-gradient(135deg, rgba(56, 189, 248, 0.15) 0%, rgba(6, 182, 212, 0.15) 100%);
        border: 1px solid rgba(56, 189, 248, 0.4);
    }

    .roadmap-item {
        background: linear-gradient(135deg, rgba(34, 197, 94, 0.15) 0%, rgba(34, 197, 94, 0.1) 100%);
        border-left-color: #22c55e;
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
        st.switch_page("pages/Insights.py")
with col4:
    if st.button("ℹ️ About", key="nav_about", use_container_width=True):
        st.rerun()

st.markdown("---")

# -------------------- HEADER --------------------
st.title("ℹ️ About FutureMe AI")
st.markdown("**Revolutionizing Personal Development with AI**")

# -------------------- MISSION --------------------
st.subheader("🎯 Our Mission")

st.markdown("""
<div class='card'>
<p style='font-size: 18px; line-height: 1.6;'>
FutureMe AI empowers individuals to make data-driven decisions about their future by combining
advanced machine learning, psychological research, and economic modeling. We believe that
everyone deserves access to personalized insights that can transform their life trajectory.
</p>
</div>
""", unsafe_allow_html=True)

# -------------------- WHAT WE DO --------------------
st.subheader("🚀 What We Do")

col1, col2, col3 = st.columns(3)

with col1:
    st.markdown("""
    <div class='card'>
    <h4 style='color: #38bdf8;'>🤖 AI-Powered Simulations</h4>
    <p>Advanced algorithms analyze your habits and project future outcomes across multiple life dimensions.</p>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div class='card'>
    <h4 style='color: #38bdf8;'>📊 Data-Driven Insights</h4>
    <p>Evidence-based recommendations backed by research in psychology, economics, and behavioral science.</p>
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown("""
    <div class='card'>
    <h4 style='color: #38bdf8;'>🎯 Personalized Guidance</h4>
    <p>Tailored action plans that adapt to your unique circumstances and goals.</p>
    </div>
    """, unsafe_allow_html=True)

# -------------------- OUR USP --------------------
st.subheader("💎 Unique Selling Points")

usps = [
    {
        "icon": "🧠",
        "title": "Scientific Foundation",
        "desc": "Built on peer-reviewed research from psychology, behavioral economics, and data science."
    },
    {
        "icon": "🔒",
        "title": "Privacy-First Design",
        "desc": "All processing happens locally on your device. Your data never leaves your computer."
    },
    {
        "icon": "🌍",
        "title": "Global Perspective",
        "desc": "Incorporates economic trends, career data, and cultural factors from around the world."
    },
    {
        "icon": "⚡",
        "title": "Real-Time Analysis",
        "desc": "Instant results with interactive visualizations that update as you adjust parameters."
    },
    {
        "icon": "🎓",
        "title": "Continuous Learning",
        "desc": "Our AI models improve over time as we incorporate more research and user feedback."
    },
    {
        "icon": "🤝",
        "title": "Ethical AI",
        "desc": "Transparent algorithms with clear disclaimers about the probabilistic nature of predictions."
    }
]

for i in range(0, len(usps), 2):
    col1, col2 = st.columns(2)

    with col1:
        usp = usps[i]
        st.markdown(f"""
        <div class='card'>
        <h4>{usp['icon']} {usp['title']}</h4>
        <p>{usp['desc']}</p>
        </div>
        """, unsafe_allow_html=True)

    if i + 1 < len(usps):
        with col2:
            usp = usps[i + 1]
            st.markdown(f"""
            <div class='card'>
            <h4>{usp['icon']} {usp['title']}</h4>
            <p>{usp['desc']}</p>
            </div>
            """, unsafe_allow_html=True)

# -------------------- HOW IT WORKS --------------------
st.subheader("⚙️ How It Works")

st.markdown("""
<div class='card'>
<h4 style='color: #38bdf8;'>The Science Behind FutureMe AI</h4>

**1. Input Analysis**
- We collect your current habits, goals, and circumstances
- Data is processed using statistical models and machine learning algorithms

**2. Pattern Recognition**
- Our AI identifies patterns in successful life trajectories
- Compares your profile against thousands of anonymized success stories

**3. Projection Modeling**
- Uses compound growth models for career and financial projections
- Incorporates diminishing returns and realistic constraints

**4. Personalized Recommendations**
- Generates actionable advice based on your unique profile
- Considers multiple scenarios (optimistic, realistic, conservative)

**5. Continuous Improvement**
- Models learn from new research and user feedback
- Regular updates ensure accuracy and relevance
</div>
""", unsafe_allow_html=True)


# -------------------- ROADMAP --------------------
st.subheader("🗺️ Roadmap")

roadmap_items = [
    "✅ **Phase 1**: Core simulation engine with basic projections",
    "✅ **Phase 2**: Advanced ML models and multi-dimensional analysis",
    "🔄 **Phase 3**: Mobile app development (Q2 2026)",
    "🔄 **Phase 4**: Integration with wearable devices (Q4 2026)",
    "🔄 **Phase 5**: Community features and peer comparisons (2027)",
    "🔄 **Phase 6**: Enterprise solutions for career counseling (2028)"
]

for item in roadmap_items:
    st.markdown(item)

# -------------------- CONTACT --------------------
st.subheader("📞 Contact Us")

st.markdown("""
<div class='card'>
<h4 style='color: #38bdf8;'>Get in Touch</h4>
<p>
<strong>Email:</strong> hello@futureme.ai<br>
<strong>Website:</strong> www.futureme.ai<br>
<strong>Support:</strong> support@futureme.ai<br>
<strong>Partnerships:</strong> partnerships@futureme.ai
</p>

<p><em>We'd love to hear your feedback and suggestions for improving FutureMe AI!</em></p>
</div>
""", unsafe_allow_html=True)

# -------------------- FOOTER --------------------
st.markdown("""
<div style='text-align: center; color: #64748b; margin-top: 48px; padding: 24px; border-top: 1px solid rgba(56, 189, 248, 0.2);'>
<p style='margin: 0; font-size: 14px;'>
FutureMe AI • Empowering Better Futures • Made with ❤️ using Streamlit & scikit-learn • v2.0
</p>
</div>
""", unsafe_allow_html=True)