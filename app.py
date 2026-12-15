
import streamlit as st
import pandas as pd
import plotly.express as px

from fraud_detection import predict_transactions


# =========================================================
# PAGE CONFIGURATION
# =========================================================

st.set_page_config(
    page_title="FraudGuard AI",
    layout="wide",
    initial_sidebar_state="expanded"
)


# =========================================================
# CUSTOM LIGHT THEME
# =========================================================

st.markdown("""
<style>

/* Main application */
.stApp {
    background: #F4F7FC;
    color: #24364B;
    font-family: 'Segoe UI', sans-serif;
}

/* Header */
[data-testid="stHeader"] {
    background: rgba(244, 247, 252, 0.96);
}

/* Main content */
.block-container {
    padding: 2rem 3rem 3rem 3rem;
    max-width: 1550px;
}

/* Sidebar */
[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #E8F1FF 0%, #F7FAFF 100%);
    border-right: 1px solid #D8E4F2;
}

[data-testid="stSidebar"] * {
    color: #1E3A5F;
}

[data-testid="stSidebar"] h1 {
    font-size: 25px;
    font-weight: 800;
    color: #174EA6;
}

[data-testid="stSidebar"] [role="radiogroup"] {
    gap: 10px;
}

[data-testid="stSidebar"] [role="radiogroup"] label {
    background: rgba(255,255,255,0.85);
    border: 1px solid #D8E5F5;
    border-radius: 11px;
    padding: 13px 15px;
    font-size: 16px;
    font-weight: 600;
    transition: 0.2s;
}

[data-testid="stSidebar"] [role="radiogroup"] label:hover {
    background: #DCEBFF;
    border-color: #8BB7F0;
}

/* General headings and text */
h1, h2, h3, h4 {
    color: #173B68 !important;
    font-weight: 750 !important;
}

p, label, li {
    color: #475569;
    font-size: 16px;
}

/* Hero banner */
.hero {
    background: linear-gradient(110deg, #174EA6 0%, #3985DF 100%);
    padding: 34px;
    border-radius: 18px;
    color: white;
    margin-bottom: 30px;
    box-shadow: 0 8px 22px rgba(23, 78, 166, 0.14);
}

.hero h1 {
    color: white !important;
    font-size: 35px;
    font-weight: 800;
    margin-bottom: 10px;
}

.hero p {
    color: #EAF3FF;
    font-size: 18px;
    margin-bottom: 0;
}

/* Metric cards */
.metric-card {
    background: #FFFFFF;
    border: 1px solid #E0E9F4;
    border-radius: 15px;
    padding: 23px;
    box-shadow: 0 4px 15px rgba(30, 64, 120, 0.06);
    min-height: 125px;
}

.metric-label {
    color: #64748B;
    font-size: 15px;
    font-weight: 650;
}

.metric-value {
    color: #173B68;
    font-size: 29px;
    font-weight: 800;
    margin-top: 10px;
}

/* Feature cards */
.section-card {
    background: #FFFFFF;
    border: 1px solid #E0E9F4;
    padding: 24px;
    border-radius: 16px;
    margin-bottom: 18px;
    box-shadow: 0 3px 12px rgba(30, 64, 120, 0.04);
}

.section-card h3 {
    font-size: 20px;
    margin-bottom: 12px;
}

.section-card p {
    color: #52647A;
    line-height: 1.7;
}

/* Buttons */
.stButton > button,
.stDownloadButton > button {
    background: #2563EB;
    color: white !important;
    border: none;
    border-radius: 10px;
    padding: 11px 22px;
    font-size: 16px;
    font-weight: 650;
    min-height: 45px;
}

.stButton > button:hover,
.stDownloadButton > button:hover {
    background: #174EA6;
    color: white !important;
}

/* File uploader */
[data-testid="stFileUploader"] {
    background: white;
    border: 1px dashed #91B6E8;
    border-radius: 14px;
    padding: 16px;
}

/* Data tables */
[data-testid="stDataFrame"] {
    background: white;
    border-radius: 12px;
}

/* Expander */
[data-testid="stExpander"] {
    background: white;
    border: 1px solid #E0E9F4;
    border-radius: 12px;
}

/* Dividers */
hr {
    border-color: #DCE6F5;
}

/* Captions */
[data-testid="stCaptionContainer"] {
    color: #64748B;
    font-size: 14px;
}

/* Select labels */
.stRadio label,
.stFileUploader label {
    font-size: 15px;
}

/* Responsive spacing */
@media (max-width: 768px) {
    .block-container {
        padding: 1rem;
    }

    .hero h1 {
        font-size: 27px;
    }
}

</style>
""", unsafe_allow_html=True)


# =========================================================
# REUSABLE COMPONENTS
# =========================================================

def metric_card(label, value):
    st.markdown(f"""
        <div class="metric-card">
            <div class="metric-label">{label}</div>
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


def feature_card(title, description):
    st.markdown(f"""
        <div class="section-card">
            <h3>{title}</h3>
            <p>{description}</p>
        </div>
    """, unsafe_allow_html=True)


def style_chart(fig):
    """Apply consistent readable styling to Plotly charts."""

    fig.update_layout(
        paper_bgcolor="#FFFFFF",
        plot_bgcolor="#FFFFFF",
        font=dict(
            family="Segoe UI, sans-serif",
            size=14,
            color="#24364B"
        ),
        title=dict(
            font=dict(
                size=20,
                color="#173B68"
            ),
            x=0.03,
            xanchor="left"
        ),
        legend=dict(
            font=dict(
                size=14,
                color="#24364B"
            )
        ),
        margin=dict(l=35, r=25, t=65, b=45)
    )

    fig.update_xaxes(
        title_font=dict(size=14, color="#24364B"),
        tickfont=dict(size=13, color="#334155"),
        gridcolor="#E8EEF6",
        linecolor="#CBD5E1"
    )

    fig.update_yaxes(
        title_font=dict(size=14, color="#24364B"),
        tickfont=dict(size=13, color="#334155"),
        gridcolor="#E8EEF6",
        linecolor="#CBD5E1"
    )

    return fig


# =========================================================
# SIDEBAR NAVIGATION
# =========================================================

with st.sidebar:

    st.markdown("# FraudGuard AI")
    st.caption("INTELLIGENT FRAUD MONITORING")

    st.divider()

    st.markdown("### MAIN MENU")

    page = st.radio(
        "Select a page",
        [
            "Dashboard",
            "Transaction Analysis",
            "About"
        ],
        label_visibility="collapsed"
    )

    st.divider()

    st.markdown("### Platform Status")

    st.success("Detection engine ready")

    st.caption("Machine Learning | Risk Assessment")


# =========================================================
# DASHBOARD HOME
# =========================================================

if page == "Dashboard":

    page_header(
        "Welcome to FraudGuard AI",
        "Intelligent transaction monitoring and fraud risk assessment."
    )

    st.subheader("Platform Overview")

    col1, col2, col3 = st.columns(3)

    with col1:
        metric_card("Detection Engine", "Random Forest")

    with col2:
        metric_card("Processing Mode", "Batch Analysis")

    with col3:
        metric_card("Risk Assessment", "0–100 Score")

    st.write("")

    st.subheader("What FraudGuard AI Provides")

    col1, col2 = st.columns(2)

    with col1:
        feature_card(
            "Intelligent Detection",
            "Analyse transaction data using a trained Random Forest "
            "machine learning model to identify potentially fraudulent "
            "credit card transactions."
        )

        feature_card(
            "Risk Monitoring",
            "Generate fraud probability estimates and classify "
            "transactions into Low, Medium and High risk categories."
        )

    with col2:
        feature_card(
            "Visual Analytics",
            "Explore detection summaries, transaction classifications "
            "and interactive analytical visualizations."
        )

        feature_card(
            "Report Generation",
            "Download transaction analysis results in CSV format "
            "for further investigation and analyst review."
        )

    st.info(
        "To begin, select Transaction Analysis from the sidebar "
        "and upload a transaction dataset."
    )


# =========================================================
# TRANSACTION ANALYSIS
# =========================================================

elif page == "Transaction Analysis":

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

            # Identify a new upload and avoid showing old results
            upload_key = f"{uploaded_file.name}_{uploaded_file.size}"

            if st.session_state.get("upload_key") != upload_key:
                st.session_state["upload_key"] = upload_key
                st.session_state.pop("fraud_results", None)

            st.success(
                f"Dataset uploaded successfully! "
                f"{len(df):,} transactions detected."
            )

            col1, col2 = st.columns(2)

            with col1:
                metric_card(
                    "Total Transactions",
                    f"{len(df):,}"
                )

            with col2:
                metric_card(
                    "Dataset Columns",
                    f"{len(df.columns)}"
                )

            st.write("")

            with st.expander("Preview Uploaded Dataset", expanded=True):

                st.dataframe(
                    df.head(10),
                    use_container_width=True,
                    hide_index=True
                )

            st.write("")

            if st.button(
                "Run Fraud Detection",
                type="primary",
                use_container_width=True
            ):

                with st.spinner("Analysing transaction data..."):

                    results = predict_transactions(df)

                st.session_state["fraud_results"] = results

                st.success("Fraud detection completed successfully!")

            # Display results after detection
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
                        f"{len(results):,}"
                    )

                with c2:
                    metric_card(
                        "Potential Fraud",
                        f"{fraud_count:,}"
                    )

                with c3:
                    metric_card(
                        "High Risk",
                        f"{high_risk_count:,}"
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
                    ]
                    if col in results.columns
                ]

                st.dataframe(
                    results[display_columns],
                    use_container_width=True,
                    height=400
                )

                st.divider()

                st.subheader("Transaction Analytics")

                chart1, chart2 = st.columns(2)

                # Transaction classification chart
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

                    fig1.update_traces(
                        textposition="inside",
                        textinfo="percent",
                        textfont=dict(
                            size=15,
                            color="#FFFFFF"
                        ),
                        hovertemplate=(
                            "<b>%{label}</b><br>"
                            "Transactions: %{value:,}<br>"
                            "Percentage: %{percent}"
                            "<extra></extra>"
                        )
                    )

                    fig1 = style_chart(fig1)

                    st.plotly_chart(
                        fig1,
                        use_container_width=True
                    )

                # Risk distribution chart
                with chart2:

                    risk_data = pd.DataFrame({
                        "Risk Level": [
                            "Low",
                            "Medium",
                            "High"
                        ],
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
                            "Low": "#22A06B",
                            "Medium": "#E5A000",
                            "High": "#E05252"
                        },
                        title="Transaction Risk Distribution",
                        text="Transactions"
                    )

                    fig2.update_traces(
                        textposition="outside",
                        textfont=dict(
                            size=13,
                            color="#24364B"
                        ),
                        hovertemplate=(
                            "<b>%{x} Risk</b><br>"
                            "Transactions: %{y:,}"
                            "<extra></extra>"
                        )
                    )

                    fig2.update_layout(
                        showlegend=False,
                        yaxis_title="Number of Transactions",
                        xaxis_title="Risk Level"
                    )

                    fig2 = style_chart(fig2)

                    st.plotly_chart(
                        fig2,
                        use_container_width=True
                    )

                # Risk breakdown
                st.subheader("Risk Level Summary")

                r1, r2, r3 = st.columns(3)

                with r1:
                    st.success(
                        f"LOW RISK\n\n{low_risk_count:,} transactions"
                    )

                with r2:
                    st.warning(
                        f"MEDIUM RISK\n\n{medium_risk_count:,} transactions"
                    )

                with r3:
                    st.error(
                        f"HIGH RISK\n\n{high_risk_count:,} transactions"
                    )

                st.divider()

                st.subheader("Export Analysis Report")

                csv_data = results.to_csv(
                    index=False
                ).encode("utf-8")

                st.download_button(
                    "Download Analysis Results",
                    data=csv_data,
                    file_name="fraud_detection_results.csv",
                    mime="text/csv",
                    use_container_width=True
                )

                st.caption(
                    "Predictions are decision-support indicators and "
                    "should be reviewed by a human analyst."
                )

        except Exception as e:

            st.error(
                f"Unable to process the uploaded file: {e}"
            )

    else:

        feature_card(
            "Ready for Analysis?",
            "Upload a transaction dataset to begin fraud detection "
            "and risk assessment. Supported format: CSV."
        )



# =========================================================
# ABOUT PAGE
# =========================================================

elif page == "About":

    page_header(
        "About FraudGuard AI",
        "Intelligent fraud detection and financial risk monitoring."
    )

    # -----------------------------------------------------
    # OUR PLATFORM
    # -----------------------------------------------------

    st.markdown("""
    <div class="section-card">
        <h3>Our Platform</h3>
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

    st.write("")

    # -----------------------------------------------------
    # CORE CAPABILITIES
    # -----------------------------------------------------

    st.subheader("Core Capabilities")

    col1, col2 = st.columns(2)

    with col1:
        feature_card(
            "Machine Learning Detection",
            "A trained Random Forest model analyses credit card "
            "transaction features to estimate potential fraud."
        )

        feature_card(
            "Risk Assessment",
            "Transactions receive a risk score from 0 to 100 "
            "and are grouped into Low, Medium and High risk levels."
        )

    with col2:
        feature_card(
            "Analytical Dashboard",
            "Visual summaries and interactive charts help analysts "
            "understand transaction classifications and risk distribution."
        )

        feature_card(
            "Report Generation",
            "Exportable results support further investigation "
            "and informed decision-making."
        )

    st.write("")

    # -----------------------------------------------------
    # TECHNOLOGY STACK
    # -----------------------------------------------------

    st.subheader("Technology Stack")

    technologies = [
        ("Python", "Core programming language"),
        ("Pandas and NumPy", "Data processing and analysis"),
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

    st.write("")

    # -----------------------------------------------------
    # RISK CLASSIFICATION
    # -----------------------------------------------------

    st.subheader("Risk Classification")

    risk_col1, risk_col2, risk_col3 = st.columns(3)

    with risk_col1:
        st.success("LOW RISK\n\n0–39")

    with risk_col2:
        st.warning("MEDIUM RISK\n\n40–69")

    with risk_col3:
        st.error("HIGH RISK\n\n70–100")

    st.write("")

    # -----------------------------------------------------
    # PLATFORM DISCLAIMER
    # -----------------------------------------------------

    st.info(
        "FraudGuard AI is a decision-support prototype. "
        "Its predictions do not automatically block transactions "
        "or replace professional investigation."
    )
