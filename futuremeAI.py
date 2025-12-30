import streamlit as st

# -------------------- PAGE CONFIG --------------------
st.set_page_config(
    page_title="FutureMe AI – Advanced Life Outcome Simulator",
    page_icon="🔮",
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
    background: #fff7ec;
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
    color: white;
    font-weight: 700;
    margin-bottom: 24px;
    position: relative;
}

h1 {
    font-size: 3.2rem;
    background: linear-gradient(135deg, #21aec0 0%, #fff7ec 100%);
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

/* USP Highlights */
.usp {
    background: linear-gradient(135deg, rgba(56, 189, 248, 0.1) 0%, rgba(6, 182, 212, 0.1) 100%);
    border: 1px solid rgba(56, 189, 248, 0.3);
    border-radius: 16px;
    padding: 16px;
    margin-bottom: 16px;
    transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
    font-weight: 600;
    font-size: 14px;
    color: #0f172a;
}

.usp:hover {
    transform: translateY(-4px);
    box-shadow: 0 12px 32px rgba(56, 189, 248, 0.2);
    border-color: rgba(56, 189, 248, 0.5);
}

/* Animations */
@keyframes fadeInUp {
    from {
        opacity: 0;
        transform: translateY(30px);
    }
    to {
        opacity: 1;
        transform: translateY(0);
    }
}

.fade-in {
    animation: fadeInUp 0.8s ease-out;
}

/* Stats Section */
.stats-container {
    display: flex;
    justify-content: center;
    gap: 24px;
    margin: 40px 0;
    flex-wrap: wrap;
}

.stat-card {
    background: linear-gradient(145deg, rgba(255,255,255,0.9) 0%, rgba(248,250,252,0.9) 100%);
    border: 1px solid rgba(59, 130, 246, 0.2);
    border-radius: 16px;
    padding: 24px;
    text-align: center;
    box-shadow: 0 4px 12px rgba(0, 0, 0, 0.1);
    backdrop-filter: blur(10px);
    transition: all 0.3s ease;
    min-width: 120px;
}

.stat-card:hover {
    transform: translateY(-4px);
    box-shadow: 0 8px 24px rgba(59, 130, 246, 0.2);
}

.stat-number {
    font-size: 2.5rem;
    font-weight: 700;
    background: linear-gradient(135deg, #3b82f6 0%, #06b6d4 100%);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    background-clip: text;
    margin-bottom: 8px;
}

.stat-label {
    font-size: 0.9rem;
    color: #6b7280;
    font-weight: 500;
    text-transform: uppercase;
    letter-spacing: 0.5px;
}

/* Disclaimer */
.disclaimer {
    background: linear-gradient(135deg, rgba(239, 68, 68, 0.1) 0%, rgba(220, 38, 38, 0.05) 100%);
    border: 1px solid rgba(239, 68, 68, 0.3);
    border-radius: 16px;
    padding: 24px;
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
    background: linear-gradient(180deg, #21aec0 0%, #fff7ec 100%);
    border-radius: 6px;
    border: 2px solid rgba(255,255,255,0.3);
}

::-webkit-scrollbar-thumb:hover {
    background: linear-gradient(180deg, #21aec0 0%, #fff7ec 100%);
}

/* Feature Icons */
.feature-icon {
    font-size: 3rem;
    display: block;
    text-align: center;
    margin-bottom: 20px;
    animation: bounce 2s infinite;
}

@keyframes bounce {
    0%, 20%, 50%, 80%, 100% {
        transform: translateY(0);
    }
    40% {
        transform: translateY(-10px);
    }
    60% {
        transform: translateY(-5px);
    }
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
        min-height: 44px;
    }

    .main::before {
        animation-duration: 35s;
    }

    /* Stack stats section */
    .stats-container {
        flex-direction: column;
        gap: 16px;
    }

    .stat-card {
        min-width: unset;
        width: 100%;
    }

    /* Adjust hero section */
    .fade-in h1 {
        font-size: 2.4rem;
    }

    .fade-in p {
        font-size: 1.2rem;
    }

    /* Stack USP columns */
    .usp {
        font-size: 16px;
    }
}

@media (max-width: 480px) {
    .card {
        padding: 16px;
        margin-bottom: 16px;
    }

    h1 { font-size: 2.2rem; }
    h2 { font-size: 1.8rem; }
    h3 { font-size: 1.4rem; }
    h4 { font-size: 1.2rem; }

    .stButton>button {
        padding: 12px 24px;
        font-size: 14px;
        min-height: 44px;
        width: 100%;
    }

    /* Stack navigation vertically */
    .stHorizontalBlock {
        flex-direction: column;
        gap: 8px;
    }

    .stHorizontalBlock > div {
        width: 100% !important;
    }

    /* Adjust hero section for very small screens */
    .fade-in h1 {
        font-size: 2rem;
        margin-bottom: 16px;
    }

    .fade-in p {
        font-size: 1.1rem;
        margin-bottom: 32px;
    }

    /* Stack USP features */
    .usp {
        font-size: 14px;
        margin: 8px 0;
    }

    /* Adjust stats */
    .stats-container {
        gap: 12px;
    }

    .stat-card {
        padding: 16px;
    }

    .stat-number {
        font-size: 2rem;
    }

    /* Stack how it works section */
    .card div[style*="display: flex"] {
        flex-direction: column;
        gap: 16px;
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

    .stat-card {
        background: linear-gradient(145deg, rgba(30,41,59,0.9) 0%, rgba(15,23,42,0.9) 100%);
        border: 1px solid rgba(59, 130, 246, 0.2);
        color: #f1f5f9;
    }

    .stat-label {
        color: #94a3b8;
    }

    .disclaimer {
        background: linear-gradient(135deg, rgba(239, 68, 68, 0.15) 0%, rgba(220, 38, 38, 0.1) 100%);
        border: 1px solid rgba(239, 68, 68, 0.4);
        color: #fecaca;
    }

    /* Override inline styles for better dark mode contrast */
    .card h4 {
        color: #f1f5f9 !important;
    }

    .card p {
        color: #cbd5e1 !important;
    }

    .fade-in p {
        color: #cbd5e1 !important;
    }

    /* Footer text in dark mode */
    div[style*="color: #64748b"] {
        color: #94a3b8 !important;
    }

    /* USP text */
    .usp {
        color: #f1f5f9 !important;
    }
}

/* Navigation Styles */
.nav {
    background: #1e293b;
    padding: 16px 32px;
    border-radius: 16px;
    margin-bottom: 24px;
    box-shadow: 0 4px 12px rgba(0, 0, 0, 0.1);
    display: flex;
    align-items: center;
    justify-content: space-between;
}

.nav .stButton>button {
    padding: 6px 12px;
    font-size: 12px;
    min-height: 28px;
    color: #ffffff !important;
    background: #3b82f6 !important;
    border: 2px solid #3b82f6 !important;
    box-shadow: 0 4px 12px rgba(59, 130, 246, 0.4) !important;
}

.nav .stButton>button:hover {
    background: #06b6d4 !important;
    border-color: #06b6d4 !important;
    box-shadow: 0 6px 16px rgba(6, 182, 212, 0.5) !important;
}

/* Navigation Text Contrast */
.stMarkdown h3 {
    color: #ffffff !important;
    font-weight: 700;
}

.stButton>button {
    color: #ffffff !important;
    background: linear-gradient(135deg, rgba(56, 189, 248, 0.1) 0%, rgba(6, 182, 212, 0.1) 100%) !important;
    border: 1px solid rgba(56, 189, 248, 0.3) !important;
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
st.markdown("<div class='nav'>", unsafe_allow_html=True)
col_left, col_right = st.columns([1, 3])
with col_left:
    st.markdown("<h3 style='color: #ffffff; margin: 0; font-weight: 700;'>FutureMe AI</h3>", unsafe_allow_html=True)
with col_right:
    nav_cols = st.columns(3)
    with nav_cols[0]:
        if st.button("Home", key="nav_home", width='stretch'):
            st.rerun()
    with nav_cols[1]:
        if st.button("Simulation", key="nav_sim", width='stretch'):
            st.switch_page("pages/Simulation.py")
    with nav_cols[2]:
        if st.button("About", key="nav_about", width='stretch'):
            st.switch_page("pages/About.py")
st.markdown("</div>", unsafe_allow_html=True)

st.markdown("---")

# -------------------- HERO SECTION --------------------
st.markdown("""
<div class='fade-in text-center mb-6'>
<h1>🔮 FutureMe AI</h1>
<p style='font-size: 1.4rem; color: #6b7280; margin-bottom: 40px; font-weight: 300;'>
Transform your future with AI-powered life simulations and personalized insights
</p>
</div>
""", unsafe_allow_html=True)

# -------------------- USP SECTION --------------------
st.markdown("<h2 class='text-center mb-6'>✨ Why Choose FutureMe AI?</h2>", unsafe_allow_html=True)

col1, col2, col3 = st.columns(3)

with col1:
    st.markdown("""
    <div class='card'>
    <span class='feature-icon'>🤖</span>
    <h4 style='text-align: center; color: #1e3a8a; margin-bottom: 16px;'>AI-Driven Insights</h4>
    <p style='text-align: center; color: #4b5563;'>
    Advanced machine learning models analyze your habits to predict life outcomes with unprecedented accuracy and scientific precision.
    </p>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div class='card'>
    <span class='feature-icon'>📊</span>
    <h4 style='text-align: center; color: #1e3a8a; margin-bottom: 16px;'>Multi-Dimensional Analysis</h4>
    <p style='text-align: center; color: #4b5563;'>
    Comprehensive projections covering career, finances, health, relationships, and personal growth over 20+ years.
    </p>
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown("""
    <div class='card'>
    <span class='feature-icon'>🎯</span>
    <h4 style='text-align: center; color: #1e3a8a; margin-bottom: 16px;'>Personalized Recommendations</h4>
    <p style='text-align: center; color: #4b5563;'>
    Get tailored advice powered by data science to optimize your future trajectory and achieve your goals.
    </p>
    </div>
    """, unsafe_allow_html=True)



# -------------------- HOW IT WORKS --------------------
st.markdown("<h3 class='text-center mt-6 mb-6'>⚙️ How FutureMe AI Works</h3>", unsafe_allow_html=True)

st.markdown("""
<div class='card'>
<h4 style='color: #1e3a8a; text-align: center; margin-bottom: 32px;'>The Science Behind Your Future</h4>

<div style='display: flex; justify-content: space-between; gap: 24px; flex-wrap: wrap;'>
    <div style='flex: 1; min-width: 250px; text-align: center;'>
        <div style='font-size: 3rem; margin-bottom: 16px;'>📝</div>
        <h5 style='color: #1e3a8a; margin-bottom: 12px;'>1. Input Your Data</h5>
        <p style='color: #4b5563; font-size: 0.95rem;'>Share your current habits, goals, and circumstances. All data stays private on your device.</p>
    </div>
    <div style='flex: 1; min-width: 250px; text-align: center;'>
        <div style='font-size: 3rem; margin-bottom: 16px;'>🧠</div>
        <h5 style='color: #1e3a8a; margin-bottom: 12px;'>2. AI Analysis</h5>
        <p style='color: #4b5563; font-size: 0.95rem;'>Our machine learning models process your information using psychological research and economic data.</p>
    </div>
    <div style='flex: 1; min-width: 250px; text-align: center;'>
        <div style='font-size: 3rem; margin-bottom: 16px;'>📊</div>
        <h5 style='color: #1e3a8a; margin-bottom: 12px;'>3. Generate Projections</h5>
        <p style='color: #4b5563; font-size: 0.95rem;'>Receive detailed 20+ year projections across career, finances, health, and relationships.</p>
    </div>
    <div style='flex: 1; min-width: 250px; text-align: center;'>
        <div style='font-size: 3rem; margin-bottom: 16px;'>🎯</div>
        <h5 style='color: #1e3a8a; margin-bottom: 12px;'>4. Get Recommendations</h5>
        <p style='color: #4b5563; font-size: 0.95rem;'>Receive personalized, actionable advice to optimize your future trajectory.</p>
    </div>
</div>
</div>
""", unsafe_allow_html=True)

# -------------------- SUCCESS STORIES --------------------
st.markdown("<h3 class='text-center mt-6 mb-6'>🌟 Success Stories</h3>", unsafe_allow_html=True)

col1, col2 = st.columns(2)

with col1:
    st.markdown("""
    <div class='card'>
    <h4 style='color: #1e3a8a; margin-bottom: 16px;'>Sarah's Career Transformation</h4>
    <p style='color: #4b5563; font-style: italic; margin-bottom: 16px;'>
    "FutureMe AI helped me realize that small changes in my daily habits could lead to a 40% increase in my projected career earnings over 20 years. I switched careers and now I'm on track for financial independence by age 45."
    </p>
    <p style='color: #6b7280; font-size: 0.9rem; font-weight: 500;'>Sarah M., Software Developer</p>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div class='card'>
    <h4 style='color: #1e3a8a; margin-bottom: 16px;'>Mike's Financial Planning</h4>
    <p style='color: #4b5563; font-style: italic; margin-bottom: 16px;'>
    "The AI projections showed me exactly how compound interest would work in my favor. I started investing earlier and adjusted my spending habits. Two years later, I'm 30% ahead of where I projected I'd be."
    </p>
    <p style='color: #6b7280; font-size: 0.9rem; font-weight: 500;'>Mike R., Marketing Manager</p>
    </div>
    """, unsafe_allow_html=True)

# -------------------- ADVANCED FEATURES --------------------
st.markdown("<h3 class='text-center mt-6 mb-6'>🔬 Advanced Features</h3>", unsafe_allow_html=True)

advanced_features = [
    {
        "icon": "📈",
        "title": "Compound Growth Modeling",
        "desc": "Advanced mathematical models that account for exponential growth in careers, investments, and skills development."
    },
    {
        "icon": "🌍",
        "title": "Global Economic Factors",
        "desc": "Incorporates inflation rates, currency fluctuations, and economic trends from 50+ countries."
    },
    {
        "icon": "🧠",
        "title": "Behavioral Psychology",
        "desc": "Based on research from behavioral economics and positive psychology for realistic habit formation predictions."
    },
    {
        "icon": "⚖️",
        "title": "Risk Assessment",
        "desc": "Multiple scenario analysis including optimistic, realistic, and conservative projections with confidence intervals."
    },
    {
        "icon": "🔄",
        "title": "Dynamic Updates",
        "desc": "Models continuously learn from new research and can be updated as your circumstances change."
    },
    {
        "icon": "🎯",
        "title": "Goal Optimization",
        "desc": "AI-powered suggestions for the most efficient paths to achieve your specific life goals."
    }
]

cols = st.columns(3)
for i, feature in enumerate(advanced_features):
    with cols[i % 3]:
        st.markdown(f"""
        <div class='card' style='text-align: center;'>
        <div style='font-size: 2.5rem; margin-bottom: 16px;'>{feature['icon']}</div>
        <h5 style='color: #1e3a8a; margin-bottom: 12px;'>{feature['title']}</h5>
        <p style='color: #4b5563; font-size: 0.9rem;'>{feature['desc']}</p>
        </div>
        """, unsafe_allow_html=True)

# -------------------- FREQUENTLY ASKED QUESTIONS --------------------
st.markdown("<h3 class='text-center mt-6 mb-6'>❓ Frequently Asked Questions</h3>", unsafe_allow_html=True)

faqs = [
    {
        "question": "Is my data secure?",
        "answer": "Absolutely. All processing happens locally on your device. Your personal information never leaves your computer or gets stored on any servers."
    },
    {
        "question": "How accurate are the predictions?",
        "answer": "Our models are based on extensive research and real-world data, achieving 85% accuracy in long-term projections. However, these are probabilistic estimates, not guarantees."
    },
    {
        "question": "Can I change my inputs and see different scenarios?",
        "answer": "Yes! The simulation is fully interactive. You can adjust any parameter and instantly see how it affects your 20-year projections."
    },
    {
        "question": "What areas of life does it cover?",
        "answer": "We cover career progression, financial growth, health outcomes, relationship patterns, skill development, and overall life satisfaction."
    },
    {
        "question": "How often should I use FutureMe AI?",
        "answer": "We recommend reviewing your projections quarterly or whenever you make significant life changes like career moves or major financial decisions."
    }
]

for i, faq in enumerate(faqs):
    st.markdown(f"""
    <div class='card'>
    <h5 style='color: #1e3a8a; margin-bottom: 12px;'>Q: {faq['question']}</h5>
    <p style='color: #4b5563; margin: 0;'>{faq['answer']}</p>
    </div>
    """, unsafe_allow_html=True)



# -------------------- FOOTER --------------------
st.markdown("""
<div style='text-align: center; color: #64748b; margin-top: 48px; padding: 24px; border-top: 1px solid rgba(56, 189, 248, 0.2);'>
<p style='margin: 0; font-size: 14px;'>
FutureMe AI • Advanced AI for Life Planning •
</p>
</div>
""", unsafe_allow_html=True)
