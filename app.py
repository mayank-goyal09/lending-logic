import streamlit as st
import numpy as np
import pandas as pd
import joblib

# ---------- LOAD MODEL & METADATA ----------
model = joblib.load("models/naive_bayes_lending_logic.pkl")
final_features = joblib.load("models/final_features.pkl")

# ---------- PAGE CONFIG ----------
st.set_page_config(
    page_title="Lending Logic | Loan Approval Engine",
    page_icon="💰",
    layout="centered",
    initial_sidebar_state="collapsed",
)

# ---------- THEME (DARK BLUE & BLACK) ----------
st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

    html, body, [class*="css"] {
        font-family: 'Inter', sans-serif;
    }

    .stApp {
        background: radial-gradient(circle at top left, #111827 0%, #020617 45%, #020617 100%);
        color: #e5e7eb;
    }

    .block-container {
        max-width: 900px;
        padding-top: 1.5rem;
    }

    /* Hide default header bar */
    [data-testid="stHeader"] {background: transparent;}
    header {background: transparent;}

    /* Hero */
    .hero-card {
        background: linear-gradient(135deg, #0f172a 0%, #020617 60%);
        border-radius: 22px;
        padding: 18px 22px;
        display: flex;
        align-items: center;
        justify-content: space-between;
        box-shadow: 0 18px 40px rgba(15,23,42,0.9);
        border: 1px solid rgba(59,130,246,0.4);
        margin-bottom: 18px;
    }
    .hero-left {
        display: flex;
        gap: 14px;
        align-items: center;
    }
    .hero-icon {
        font-size: 2.3rem;
        padding: 10px;
        border-radius: 16px;
        background: radial-gradient(circle at 30% 20%, #22c55e 0, #22c55e 15%, #0f172a 55%);
        box-shadow: 0 0 30px rgba(34,197,94,0.6);
    }
    .hero-title {
        font-size: 1.6rem;
        font-weight: 800;
        letter-spacing: 0.04em;
        color: #e5e7eb;
    }
    .hero-sub {
        font-size: 0.87rem;
        color: #9ca3af;
    }
    .hero-tag {
        display: inline-block;
        margin-top: 6px;
        font-size: 0.75rem;
        color: #e5e7eb;
        background: rgba(37,99,235,0.25);
        border-radius: 999px;
        padding: 3px 10px;
        border: 1px solid rgba(129,140,248,0.6);
    }
    .hero-badge {
        font-size: 0.8rem;
        padding: 6px 12px;
        border-radius: 999px;
        background: rgba(22,163,74,0.15);
        border: 1px solid #22c55e;
        color: #bbf7d0;
        text-align: center;
    }

    /* Panels */
    .glass-panel {
        background: radial-gradient(circle at top left, rgba(15,23,42,0.95) 0%, rgba(15,23,42,0.92) 60%);
        border-radius: 18px;
        padding: 18px 20px;
        border: 1px solid rgba(31,41,55,0.9);
        box-shadow: 0 14px 30px rgba(0,0,0,0.9);
        margin-bottom: 18px;
    }

    .panel-title {
        font-size: 1.05rem;
        font-weight: 700;
        color: #e5e7eb;
        margin-bottom: 4px;
    }
    .panel-sub {
        font-size: 0.8rem;
        color: #9ca3af;
        margin-bottom: 12px;
    }

    /* Inputs */
    .stNumberInput > div > div > input {
        background-color: #020617 !important;
        border-radius: 10px !important;
        border: 1px solid #1e293b !important;
        color: #e5e7eb !important;
    }
    .stNumberInput label {
        color: #9ca3af !important;
        font-size: 0.86rem;
    }

    /* Button */
    .stButton > button {
        width: 100%;
        background: linear-gradient(120deg, #22c55e, #4ade80);
        color: #020617;
        font-weight: 800;
        border-radius: 999px;
        border: none;
        padding: 0.7rem 1.6rem;
        font-size: 0.95rem;
        box-shadow: 0 10px 24px rgba(34,197,94,0.45);
    }
    .stButton > button:hover {
        background: #16a34a;
        color: #020617;
    }

    /* Result card */
    .result-card {
        border-radius: 18px;
        padding: 16px 18px;
        margin-top: 10px;
        margin-bottom: 8px;
        border: 1px solid rgba(55,65,81,0.9);
        background: radial-gradient(circle at top left, #0b1120 0%, #020617 60%);
        box-shadow: 0 14px 40px rgba(0,0,0,0.9);
    }
    .result-title {
        font-size: 1.15rem;
        font-weight: 700;
        margin-bottom: 6px;
        color: #e5e7eb;
    }
    .result-label {
        font-size: 0.85rem;
        color: #9ca3af;
    }
    .result-approved {
        font-size: 1.45rem;
        font-weight: 800;
        color: #22c55e;
    }
    .result-rejected {
        font-size: 1.45rem;
        font-weight: 800;
        color: #f97373;
    }
    .result-prob {
        font-size: 0.9rem;
        color: #e5e7eb;
    }

    .rule-reason {
        margin-top: 6px;
        font-size: 0.9rem;
        color: #fecaca;
    }

    /* Caption */
    .fine-print {
        font-size: 0.75rem;
        color: #6b7280;
    }

    </style>
    """,
    unsafe_allow_html=True,
)

# ---------- HERO HEADER ----------
st.markdown(
    """
    <div class="hero-card">
        <div class="hero-left">
            <div class="hero-icon">🏦</div>
            <div>
                <div class="hero-title">Lending Logic</div>
                <div class="hero-sub">Internal loan approval engine powered by Naïve Bayes & rule-based risk checks.</div>
                <div class="hero-tag">Risk Analytics · Credit Screening · Prototype</div>
            </div>
        </div>
        <div class="hero-badge">
            Model v1.0 · Sandbox<br/>
            Not for production decisions
        </div>
    </div>
    """,
    unsafe_allow_html=True,
)

# ---------- SIDEBAR INFO ----------
with st.sidebar:
    st.markdown("### 🧠 Model Overview")
    st.markdown(
        """
- **Core model:** Gaussian Naïve Bayes  
- **Feature space:** 9 log‑scaled financial attributes  
- **Layered logic:** ML score + deterministic **risk rules**  
- **Use case:** Early‑stage triage for retail loan applications  
        """
    )
    st.markdown("### ⚠ Disclaimer")
    st.caption(
        "This interface is a demo for analytics and learning only. "
        "It does not constitute real credit underwriting."
    )

# ---------- USER INPUTS ----------
st.markdown(
    """
    <div class="glass-panel">
        <div class="panel-title">📥 Applicant Financial Profile</div>
        <div class="panel-sub">Capture the core parameters used by the credit engine. Values are illustrative only.</div>
    """,
    unsafe_allow_html=True,
)

col1, col2 = st.columns(2)

with col1:
    income_annum = st.number_input(
        "Annual Income (₹)", min_value=0.0, step=5000.0, value=500000.0
    )
    loan_amount = st.number_input(
        "Requested Loan Amount (₹)", min_value=0.0, step=10000.0, value=200000.0
    )
    loan_term = st.number_input(
        "Loan Tenure (days / months, as trained)", min_value=1.0, step=1.0, value=365.0
    )
    cibil_score = st.number_input(
        "CIBIL Score", min_value=300.0, max_value=900.0, step=1.0, value=750.0
    )

with col2:
    no_of_dependents = st.number_input("Number of Dependents", min_value=0, step=1, value=0)
    residential_assets_value = st.number_input(
        "Residential Assets Value (₹)", min_value=0.0, step=50000.0, value=500000.0
    )
    commercial_assets_value = st.number_input(
        "Commercial Assets Value (₹)", min_value=0.0, step=50000.0, value=0.0
    )
    luxury_assets_value = st.number_input(
        "Luxury Assets Value (₹)", min_value=0.0, step=50000.0, value=0.0
    )
    bank_asset_value = st.number_input(
        "Bank Asset Value (₹)", min_value=0.0, step=50000.0, value=200000.0
    )

st.markdown("</div>", unsafe_allow_html=True)

# ---------- BUILD FEATURE VECTOR ----------
def build_feature_row():
    data = {
        "no_of_dependents": no_of_dependents,
        "income_annum": income_annum,
        "loan_amount": loan_amount,
        "loan_term": loan_term,
        "cibil_score": cibil_score,
        "residential_assets_value": residential_assets_value,
        "commercial_assets_value": commercial_assets_value,
        "luxury_assets_value": luxury_assets_value,
        "bank_asset_value": bank_asset_value,
    }
    df = pd.DataFrame([data])

    # log features
    df["no_of_dependents_log"] = np.log1p(df["no_of_dependents"])
    df["income_annum_log"] = np.log1p(df["income_annum"])
    df["loan_amount_log"] = np.log1p(df["loan_amount"])
    df["loan_term_log"] = np.log1p(df["loan_term"])
    df["cibil_score_log"] = np.log1p(df["cibil_score"])

    # residential assets shift + log
    min_val = 0
    shift = 1 - min_val if min_val <= 0 else 0
    df["residential_assets_value_shifted"] = df["residential_assets_value"] + shift
    df["residential_assets_value_log"] = np.log(df["residential_assets_value_shifted"])

    df["commercial_assets_value_log"] = np.log1p(df["commercial_assets_value"])
    df["luxury_assets_value_log"] = np.log1p(df["luxury_assets_value"])
    df["bank_asset_value_log"] = np.log1p(df["bank_asset_value"])

    X_row = df[final_features].copy()
    return X_row


# ---------- SIMPLE RISK RULES ----------
def rule_based_reject():
    # 1. Zero income but wants a loan
    if income_annum <= 0 and loan_amount > 0:
        return "Declared income is zero while a positive loan amount is requested."

    # 2. Very high loan-to-income ratio
    if income_annum > 0:
        lti = loan_amount / income_annum
        if lti > 20:
            return f"Loan‑to‑income ratio is unusually high ({lti:.1f}× of annual income)."

    # 3. Very low CIBIL
    if cibil_score < 550:
        return f"CIBIL score {cibil_score:.0f} is below the minimum policy threshold."

    return None


# ---------- PREDICTION ----------
st.markdown(
    """
    <div class="glass-panel" style="margin-top: 0.5rem;">
        <div class="panel-title">🔍 Run Approval Simulation</div>
        <div class="panel-sub">The engine combines ML probability with rule-based overrides to flag high‑risk profiles.</div>
    """,
    unsafe_allow_html=True,
)

if st.button("Run Lending Logic Decision"):
    X_row = build_feature_row()
    rule_reason = rule_based_reject()

    st.markdown('<div class="result-card">', unsafe_allow_html=True)

    if rule_reason is not None:
        st.markdown('<div class="result-title">Decision Summary</div>', unsafe_allow_html=True)
        st.markdown(
            '<div class="result-label">Outcome (Rule Layer)</div>',
            unsafe_allow_html=True,
        )
        st.markdown(
            '<div class="result-rejected">LIKELY REJECTED ❌</div>',
            unsafe_allow_html=True,
        )
        st.markdown(
            f'<div class="rule-reason">Reason: {rule_reason}</div>',
            unsafe_allow_html=True,
        )
    else:
        pred = model.predict(X_row)[0]
        proba = model.predict_proba(X_row)[0]

        label = "Approved" if pred == 1 else "Rejected"
        prob_approved = float(proba[1])
        prob_rejected = float(proba[0])

        st.markdown('<div class="result-title">Decision Summary</div>', unsafe_allow_html=True)
        st.markdown(
            '<div class="result-label">Outcome (Model Layer)</div>',
            unsafe_allow_html=True,
        )

        if pred == 1:
            st.markdown(
                '<div class="result-approved">LIKELY APPROVED ✅</div>',
                unsafe_allow_html=True,
            )
            st.markdown(
                f'<div class="result-prob">Model probability of approval: <b>{prob_approved:.2f}</b></div>',
                unsafe_allow_html=True,
            )
        else:
            st.markdown(
                '<div class="result-rejected">LIKELY REJECTED ❌</div>',
                unsafe_allow_html=True,
            )
            st.markdown(
                f'<div class="result-prob">Model probability of rejection: <b>{prob_rejected:.2f}</b></div>',
                unsafe_allow_html=True,
            )

    st.markdown("</div>", unsafe_allow_html=True)

    st.markdown(
        '<p class="fine-print">This sandbox does not constitute financial advice or a production‑grade credit policy. '
        'Always combine model outputs with full KYC, bureau data, and human oversight.</p>',
        unsafe_allow_html=True,
    )

st.markdown("</div>", unsafe_allow_html=True)

# ---------- FOOTER WITH LINKS ----------
st.markdown(
    """
    <hr style="margin-top:2.5rem; border-color:#1f2937;">
    <div style="text-align:center; padding:0.8rem 0; color:#6b7280; font-size:0.82rem;">
        <div style="margin-bottom:4px; color:#9ca3af;">
            © 2025 Lending Logic · Built by <span style="color:#e5e7eb; font-weight:600;">Mayank Goyal</span>
        </div>
        <div>
            <a href="https://www.linkedin.com/in/mayank-goyal-4b8756363" target="_blank"
               style="color:#60a5fa; text-decoration:none; margin-right:18px;">
                🔗 LinkedIn
            </a>
            <a href="https://github.com/mayank-goyal09" target="_blank"
               style="color:#a5b4fc; text-decoration:none;">
                💻 GitHub
            </a>
        </div>
    </div>
    """,
    unsafe_allow_html=True,
)
