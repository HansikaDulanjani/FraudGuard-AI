
import streamlit as st
import pandas as pd
import plotly.express as px

from fraud_detection import predict_transactions


# ==========================================
# PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="FraudGuard AI",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="expanded"
)


# ==========================================
# CUSTOM LIGHT THEME
# ==========================================

st.markdown("""
<style>

/* Main application */
.stApp {
    background: #F4F7FC;
    color: #1E293B;
}

[data-testid="stHeader"] {
    background: rgba(244,247,252,0.95);
}

/* Main content */
.block-container {
    padding: 2rem 3rem 3rem 3rem;
    max-width: 1500px;
}

/* Sidebar */
[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #EAF2FF 0%, #F5F8FF 100%);
    border-right: 1px solid #DCE6F5;
}

[data-testid="stSidebar"] * {
    color: #1E3A5F !important;
}

[data-testid="stSidebar"] h1 {
    font-size: 25px;
    font-weight: 800;
}

/* Text */
h1, h2, h3 {
    color: #173B68 !important;
    font-weight: 750 !important;
}

p, label, li {
    font-size: 16px;
    color: #475569;
}

/* Header */
.hero {
    background: linear-gradient(110deg, #174EA6, #3985DF);
    padding: 30px;
    border-radius: 18px;
    color: white;
    margin-bottom: 28px;
}

.hero h1 {
    color: white !important;
    font-size: 34px;
    margin-bottom: 8px;
}

.hero p {
    color: #E6F1FF;
    font-size: 17px;
}

/* Metric cards */
.metric-card {
    background: white;
    border: 1px solid #E2EAF5;
    border-radius: 15px;
    padding: 22px;
    box-shadow: 0 4px 14px rgba(30,64,120,0.06);
    min-height: 125px;
}

.metric-label {
    color: #64748B;
    font-size: 15px;
    font-weight: 600;
}

.metric-value {
    color: #173B68;
    font-size: 30px;
    font-weight: 800;
    margin-top: 9px;
}

/* Section cards */
.section-card {
    background: white;
    border: 1px solid #E2EAF5;
    padding: 23px;
    border-radius: 16px;
    margin-bottom: 18px;
}

/* Navigation radio buttons */
[data-testid="stSidebar"] [role="radiogroup"] {
    gap: 9px;
}

[data-testid="stSidebar"] [role="radiogroup"] label {
    background: rgba(255,255,255,0.7);
    border: 1px solid #D8E5F5;
    border-radius: 10px;
    padding: 12px 14px;
    font-weight: 650;
    transition: 0.2s;
}

[data-testid="stSidebar"] [role="radiogroup"] label:hover {
    background: #DCEBFF;
}

/* Buttons */
.stButton > button,
.stDownloadButton > button {
    background: #2563EB;
    color: white !important;
    border: none;
    border-radius: 10px;
    padding: 10px 22px;
    font-size: 16px;
    font-weight: 650;
    min-height: 44px;
}

.stButton > button:hover,
.stDownloadButton > button:hover {
    background: #174EA6;
    color: white !important;
}

/* Upload area */
[data-testid="stFileUploader"] {
    background: white;
    border: 1px dashed #91B6E8;
    border-radius: 14px;
    padding: 15px;
}

/* Tables */
[data-testid="stDataFrame"] {
    background: white;
    border-radius: 12px;
}

/* Dividers */
hr {
    border-color: #DCE6F5;
}

/* Info text */
.small-note {
    color: #64748B;
    font-size: 14px;
}

</style>
""", unsafe_allow_html=True)


# ==========================================
# REUSABLE COMPONENTS
# ==========================================

def metric_card(label, value, icon):
    st.markdown(f"""
    <div class="metric-card">
        <div class="metric-label">{icon} &nbsp; {label}</div>
        <div class="metric-value">{value}</div>
    </div>
    """, unsafe_allow_html=True)


def page_header(title, description):
    st.markdown(f"""
    <div class="hero">
        <h1>{title}</h1>
        <p>{description}</p>
    </div>
    """, unsafe_allow_html=True)


# ==========================================
# SIDEBAR NAVIGATION
# ==========================================

with st.sidebar:

    st.markdown("# 🛡️ FraudGuard AI")

    st.caption("INTELLIGENT FRAUD MONITORING")

    st.divider()

    page = st.radio(
        "MAIN MENU",
        ["🏠  Dashboard", "📊  Transaction Analysis", "ℹ️  About"],
        label_visibility="visible"
    )

    st.divider()

    st.markdown("### 🔒 Platform Status")

    st.success("Detection engine ready")

    st.caption("Machine Learning • Risk Assessment")


# ==========================================
# DASHBOARD HOME
# ==========================================

if page == "🏠  Dashboard":

    page_header(
        "Welcome to FraudGuard AI 🛡️",
        "Intelligent transaction monitoring and fraud risk assessment."
    )

    st.subheader("Platform Overview")

    col1, col2, col3 = st.columns(3)

    with col1:
        metric_card("Detection Engine", "Random Forest", "🤖")

    with col2:
        metric_card("Processing Mode", "Batch Analysis", "📁")

    with col3:
        metric_card("Risk Assessment", "0–100 Score", "🎯")

    st.write("")

    st.subheader("What FraudGuard AI Provides")

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("""
        <div class="section-card">
            <h3>🔍 Intelligent Detection</h3>
            <p>Analyse transaction data using a trained
            Random Forest machine learning model to identify
            potentially fraudulent activities.</p>
        </div>
        """, unsafe_allow_html=True)

        st.markdown("""
        <div class="section-card">
            <h3>📈 Risk Monitoring</h3>
            <p>Generate fraud probability estimates and classify
            transactions into Low, Medium and High risk categories.</p>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown("""
        <div class="section-card">
            <h3>📊 Visual Analytics</h3>
            <p>Explore detection summaries, transaction
            classifications and analytical visualizations.</p>
        </div>
        """, unsafe_allow_html=True)

        st.markdown("""
        <div class="section-card">
            <h3>📥 Exportable Reports</h3>
            <p>Download transaction analysis results for
            further investigation and analyst review.</p>
        </div>
        """, unsafe_allow_html=True)

    st.info(
        "Start by selecting Transaction Analysis from the sidebar "
        "to upload a transaction dataset."
    )


# ==========================================
# TRANSACTION ANALYSIS
# ==========================================

elif page == "📊  Transaction Analysis":

    page_header(
        "Transaction Analysis",
        "Upload, analyse and identify potentially fraudulent transactions."
    )

    st.subheader("Upload Transaction Dataset")

    st.write(
        "Upload a CSV file containing the required transaction features."
    )

    uploaded_file = st.file_uploader(
        "Choose your transaction CSV file",
        type=["csv"],
        help="The dataset must contain the 30 features used during model training."
    )

    if uploaded_file is not None:

        try:

            df = pd.read_csv(uploaded_file)

            st.success(
                f"Dataset uploaded successfully! "
                f"{len(df):,} transactions detected."
            )

            col1, col2 = st.columns(2)

            with col1:
                st.markdown(f"""
                <div class="metric-card">
                    <div class="metric-label">📁 Total Transactions</div>
                    <div class="metric-value">{len(df):,}</div>
                </div>
                """, unsafe_allow_html=True)

            with col2:
                st.markdown(f"""
                <div class="metric-card">
                    <div class="metric-label">📋 Dataset Columns</div>
                    <div class="metric-value">{len(df.columns)}</div>
                </div>
                """, unsafe_allow_html=True)

            st.write("")

            with st.expander("Preview Uploaded Dataset", expanded=True):
                st.dataframe(
                    df.head(10),
                    use_container_width=True
                )

            st.write("")

            if st.button(
                "🚀 Run Fraud Detection",
                type="primary",
                use_container_width=True
            ):

                with st.spinner("Analysing transaction data..."):

                    results = predict_transactions(df)

                st.session_state["fraud_results"] = results

                st.success("Fraud detection completed successfully!")

            if "fraud_results" in st.session_state:

                results = st.session_state["fraud_results"]

                fraud_count = (
                    results["Prediction"] == "Fraud"
                ).sum()

                legitimate_count = (
                    results["Prediction"] == "Legitimate"
                ).sum()

                high_risk_count = (
                    results["Risk Level"] == "High"
                ).sum()

                medium_risk_count = (
                    results["Risk Level"] == "Medium"
                ).sum()

                low_risk_count = (
                    results["Risk Level"] == "Low"
                ).sum()

                st.divider()

                st.subheader("Detection Summary")

                c1, c2, c3 = st.columns(3)

                with c1:
                    metric_card(
                        "Total Transactions",
                        f"{len(results):,}",
                        "📊"
                    )

                with c2:
                    metric_card(
                        "Potential Fraud",
                        f"{fraud_count:,}",
                        "🚨"
                    )

                with c3:
                    metric_card(
                        "High Risk",
                        f"{high_risk_count:,}",
                        "⚠️"
                    )

                st.write("")

                st.subheader("Fraud Detection Results")

                display_columns = [
                    col for col in [
                        "Time",
                        "Amount",
                        "Fraud Probability (%)",
                        "Prediction",
                        "Risk Score",
                        "Risk Level"
                    ] if col in results.columns
                ]

                st.dataframe(
                    results[display_columns],
                    use_container_width=True,
                    height=400
                )

                st.divider()

                st.subheader("Transaction Analytics")

                chart1, chart2 = st.columns(2)

                with chart1:

                    classification_data = pd.DataFrame({
                        "Category": [
                            "Legitimate",
                            "Potential Fraud"
                        ],
                        "Count": [
                            legitimate_count,
                            fraud_count
                        ]
                    })

                    fig1 = px.pie(
                        classification_data,
                        names="Category",
                        values="Count",
                        hole=0.55,
                        color="Category",
                        color_discrete_map={
                            "Legitimate": "#3B82F6",
                            "Potential Fraud": "#EF4444"
                        },
                        title="Transaction Classification"
                    )

                    fig1.update_layout(
                        paper_bgcolor="white",
                        plot_bgcolor="white",
                        font_color="#173B68"
                    )

                    st.plotly_chart(
                        fig1,
                        use_container_width=True
                    )

                with chart2:

                    risk_data = pd.DataFrame({
                        "Risk Level": ["Low", "Medium", "High"],
                        "Transactions": [
                            low_risk_count,
                            medium_risk_count,
                            high_risk_count
                        ]
                    })

                    fig2 = px.bar(
                        risk_data,
                        x="Risk Level",
                        y="Transactions",
                        color="Risk Level",
                        color_discrete_map={
                            "Low": "#22C55E",
                            "Medium": "#F59E0B",
                            "High": "#EF4444"
                        },
                        title="Transaction Risk Distribution"
                    )

                    fig2.update_layout(
                        paper_bgcolor="white",
                        plot_bgcolor="white",
                        font_color="#173B68",
                        showlegend=False
                    )

                    st.plotly_chart(
                        fig2,
                        use_container_width=True
                    )

                st.divider()

                st.subheader("Export Analysis Report")

                csv = results.to_csv(index=False).encode("utf-8")

                st.download_button(
                    "📥 Download Analysis Results",
                    data=csv,
                    file_name="fraud_detection_results.csv",
                    mime="text/csv",
                    use_container_width=True
                )

                st.caption(
                    "Predictions are decision-support indicators and "
                    "should be reviewed by a human analyst."
                )

        except Exception as e:

            st.error(f"Unable to process the uploaded file: {e}")

    else:

        st.markdown("""
        <div class="section-card">
            <h3>📂 Ready for Analysis?</h3>
            <p>Upload a transaction dataset to begin fraud
            detection and risk assessment.</p>
            <p class="small-note">
            Supported format: CSV
            </p>
        </div>
        """, unsafe_allow_html=True)


# ==========================================
# ABOUT PAGE
# ==========================================

elif page == "ℹ️  About":

    page_header(
        "About FraudGuard AI",
        "Building smarter financial security through intelligent analytics."
    )

    st.markdown("""
    <div class="section-card">
        <h2>🛡️ Our Platform</h2>
        <p>
        FraudGuard AI is an intelligent fraud detection and risk
        monitoring platform designed to help identify potentially
        suspicious financial transactions through machine learning
        and analytical techniques.
        </p>
        <p>
        The platform analyses transaction characteristics,
        estimates fraud probabilities and generates risk scores
        to support financial monitoring and investigation.
        </p>
    </div>
    """, unsafe_allow_html=True)

    st.subheader("Core Capabilities")

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("""
        <div class="section-card">
            <h3>🤖 Machine Learning Detection</h3>
            <p>A trained Random Forest model analyses
            credit card transaction features to estimate
            potential fraud.</p>
        </div>

        <div class="section-card">
            <h3>🎯 Risk Assessment</h3>
            <p>Transactions receive a risk score from
            0 to 100 and are grouped into Low, Medium
            and High risk levels.</p>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown("""
        <div class="section-card">
            <h3>📊 Analytical Dashboard</h3>
            <p>Visual summaries and charts help analysts
            understand transaction classifications and
            risk distribution.</p>
        </div>

        <div class="section-card">
            <h3>📥 Report Generation</h3>
            <p>Exportable results support further
            investigation and decision-making.</p>
        </div>
        """, unsafe_allow_html=True)

    st.subheader("Technology Stack")

    technologies = [
        ("Python", "Core programming language"),
        ("Pandas & NumPy", "Data processing and analysis"),
        ("Scikit-learn", "Machine learning"),
        ("Random Forest", "Fraud prediction model"),
        ("Streamlit", "Interactive web application"),
        ("Plotly", "Data visualization")
    ]

    tech_df = pd.DataFrame(
        technologies,
        columns=["Technology", "Purpose"]
    )

    st.dataframe(
        tech_df,
        use_container_width=True,
        hide_index=True
    )

    st.subheader("Risk Classification")

    risk_col1, risk_col2, risk_col3 = st.columns(3)

    with risk_col1:
        st.success("LOW RISK\n\n0–39")

    with risk_col2:
        st.warning("MEDIUM RISK\n\n40–69")

    with risk_col3:
        st.error("HIGH RISK\n\n70–100")

    st.info(
        "FraudGuard AI is a decision-support prototype. "
        "Its predictions do not automatically block transactions "
        "or replace professional investigation."
    )
