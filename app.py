
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# ================= PAGE CONFIG =================
st.set_page_config(
    page_title="RETAILPULSE | Customer Intelligence",
    page_icon="📊",
    layout="wide"
)

# ================= CUSTOM DESIGN =================
st.markdown("""
<style>

/* BACKGROUND */
.stApp {
    background-color: #F3F6FA;
}

/* MAIN AREA */
[data-testid="stMain"] {
    background-color: #F3F6FA;
}

/* MAIN HEADINGS */
[data-testid="stMain"] h1,
[data-testid="stMain"] h2,
[data-testid="stMain"] h3,
[data-testid="stMain"] h4 {
    color: #102A43 !important;
    -webkit-text-fill-color: #102A43 !important;
    font-weight: 800 !important;
    opacity: 1 !important;
}

/* MAIN PARAGRAPHS */
[data-testid="stMain"] p,
[data-testid="stMain"] label,
[data-testid="stMain"] li {
    color: #334E68 !important;
    -webkit-text-fill-color: #334E68 !important;
    opacity: 1 !important;
}

/* MAIN TEXT CONTAINERS */
[data-testid="stMain"] [data-testid="stMarkdownContainer"] {
    color: #334E68 !important;
}

/* SIDEBAR */
[data-testid="stSidebar"] {
    background-color: #102A43 !important;
}

[data-testid="stSidebar"] h1,
[data-testid="stSidebar"] h2,
[data-testid="stSidebar"] h3,
[data-testid="stSidebar"] p,
[data-testid="stSidebar"] label,
[data-testid="stSidebar"] span {
    color: #FFFFFF !important;
    -webkit-text-fill-color: #FFFFFF !important;
    opacity: 1 !important;
}

/* SIDEBAR RADIO */
[data-testid="stSidebar"] [role="radiogroup"] label {
    color: #FFFFFF !important;
    -webkit-text-fill-color: #FFFFFF !important;
}

/* SIDEBAR INFO */
[data-testid="stSidebar"] [data-testid="stAlert"] {
    background-color: #176B68 !important;
}

[data-testid="stSidebar"] [data-testid="stAlert"] p {
    color: #FFFFFF !important;
}

/* KPI CARDS */
[data-testid="stMetric"] {
    background-color: #FFFFFF !important;
    border: 1px solid #DCE5ED !important;
    border-radius: 12px !important;
    padding: 20px !important;
}

/* KPI LABEL */
[data-testid="stMetricLabel"],
[data-testid="stMetricLabel"] p {
    color: #486581 !important;
    -webkit-text-fill-color: #486581 !important;
}

/* KPI VALUE */
[data-testid="stMetricValue"],
[data-testid="stMetricValue"] div {
    color: #102A43 !important;
    -webkit-text-fill-color: #102A43 !important;
    font-weight: 800 !important;
}

/* BUTTONS */
.stButton button {
    background-color: #176B68 !important;
    color: #FFFFFF !important;
    border: none !important;
    border-radius: 8px !important;
}

.stButton button p {
    color: #FFFFFF !important;
    -webkit-text-fill-color: #FFFFFF !important;
}

/* DOWNLOAD BUTTON */
.stDownloadButton button {
    background-color: #176B68 !important;
    color: #FFFFFF !important;
}

.stDownloadButton button p {
    color: #FFFFFF !important;
    -webkit-text-fill-color: #FFFFFF !important;
}

/* DATAFRAME */
[data-testid="stDataFrame"] {
    background-color: #FFFFFF !important;
}

/* DIVIDER */
hr {
    border-color: #CBD5E1 !important;
}

</style>
""", unsafe_allow_html=True)


# ================= FILE PATHS =================
BASE_DIR = Path(__file__).resolve().parent
REPORTS_DIR = BASE_DIR / "reports"

SEGMENTS_FILE = REPORTS_DIR / "customer_segments.csv"
PREDICTIONS_FILE = REPORTS_DIR / "clv_predictions.csv"
RFM_FILE = REPORTS_DIR / "rfm_analysis.csv"


# ================= LOAD DATA =================
@st.cache_data
def load_data():

    segments = pd.read_csv(SEGMENTS_FILE)
    predictions = pd.read_csv(PREDICTIONS_FILE)
    rfm = pd.read_csv(RFM_FILE)

    return segments, predictions, rfm


# ================= READ DATA =================
try:

    data, predictions, rfm = load_data()

except FileNotFoundError as error:

    st.error(f"Required report file not found: {error}")
    st.stop()

except Exception as error:

    st.error(f"Unable to load data: {error}")
    st.stop()


# ================= SIDEBAR =================
st.sidebar.title("📊 RETAILPULSE")

st.sidebar.caption("Customer Analytics Platform")

st.sidebar.divider()

page = st.sidebar.radio(
    "Navigation",
    [
        "Dashboard",
        "Customer Insights",
        "Model Results"
    ]
)

st.sidebar.divider()

st.sidebar.info(
    "AI-Based Customer Lifetime Value Analytics"
)


# ================= HEADER =================
st.title("📊 RETAILPULSE")

st.subheader("Customer Intelligence & Business Analytics")

st.write(
    "Understand customers. Discover patterns. "
    "Make better business decisions."
)


# ================= DASHBOARD =================
if page == "Dashboard":

    st.header("Business Overview")

    total_customers = len(data)

    if "Monetary" in data.columns:

        total_revenue = data["Monetary"].sum()
        average_spend = data["Monetary"].mean()

    else:

        total_revenue = 0
        average_spend = 0

    # KPI CARDS
    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Total Customers",
        f"{total_customers:,}"
    )

    col2.metric(
        "Total Historical Revenue",
        f"£{total_revenue:,.2f}"
    )

    col3.metric(
        "Average Customer Spend",
        f"£{average_spend:,.2f}"
    )

    st.divider()

    # CHARTS
    left, right = st.columns(2)

    with left:

        st.subheader("Customer Segmentation")

        if "Segment" in data.columns:

            segment_counts = data["Segment"].value_counts()

            fig, ax = plt.subplots(figsize=(7, 4))

            segment_counts.plot(
                kind="bar",
                ax=ax,
                color=[
                    "#176B68",
                    "#F28C75",
                    "#8D83C7",
                    "#E6B85C"
                ]
            )

            ax.set_title(
                "Customer Distribution",
                color="#102A43"
            )

            ax.set_xlabel("Customer Segment")
            ax.set_ylabel("Number of Customers")

            ax.tick_params(axis="x", rotation=25)

            fig.tight_layout()

            st.pyplot(fig)

            plt.close(fig)

    with right:

        st.subheader("Top Customers by Spending")

        if "Monetary" in data.columns:

            top_customers = data.nlargest(
                10,
                "Monetary"
            )

            fig, ax = plt.subplots(figsize=(7, 4))

            ax.bar(
                top_customers["CustomerID"].astype(str),
                top_customers["Monetary"],
                color="#F28C75"
            )

            ax.set_title(
                "Top 10 Customers",
                color="#102A43"
            )

            ax.set_xlabel("Customer ID")
            ax.set_ylabel("Historical Spend (£)")

            ax.tick_params(axis="x", rotation=45)

            fig.tight_layout()

            st.pyplot(fig)

            plt.close(fig)

    st.divider()

    st.subheader("Customer Data Preview")

    st.dataframe(
        data.head(10),
        use_container_width=True,
        hide_index=True
    )


# ================= CUSTOMER INSIGHTS =================
elif page == "Customer Insights":

    st.header("🔎 Individual Customer Insights")

    st.write(
        "Search using a Customer ID to view customer information."
    )

    customer_id = st.number_input(
        "Enter Customer ID",
        min_value=1,
        step=1
    )

    if st.button("Search Customer"):

        customer_ids = pd.to_numeric(
            rfm["CustomerID"],
            errors="coerce"
        )

        customer = rfm[
            customer_ids == customer_id
        ]

        if not customer.empty:

            st.success("Customer Found!")

            display_columns = [
                column
                for column in [
                    "CustomerID",
                    "Recency",
                    "Frequency",
                    "Monetary",
                    "Segment"
                ]
                if column in customer.columns
            ]

            st.dataframe(
                customer[display_columns],
                use_container_width=True,
                hide_index=True
            )

            if "Monetary" in customer.columns:

                spend = customer.iloc[0]["Monetary"]

                st.metric(
                    "Customer Historical Spend",
                    f"£{spend:,.2f}"
                )

        else:

            st.warning("Customer ID not found.")

    st.divider()

    st.subheader("All Customer Records")

    st.dataframe(
        rfm.head(100),
        use_container_width=True,
        hide_index=True
    )


# ================= MODEL RESULTS =================
elif page == "Model Results":

    st.header("🤖 Model Performance")

    col1, col2 = st.columns(2)

    col1.metric(
        "R² Score",
        "0.686"
    )

    col2.metric(
        "Mean Absolute Error",
        "£780.67"
    )

    st.info(
        "These metrics belong to the current historical-spend "
        "baseline model. They do not establish future customer "
        "lifetime value prediction accuracy."
    )

    st.divider()

    st.subheader("Customer Predictions")

    st.dataframe(
        predictions.head(100),
        use_container_width=True,
        hide_index=True
    )

    st.download_button(
        label="Download Predictions CSV",
        data=predictions.to_csv(index=False),
        file_name="clv_predictions.csv",
        mime="text/csv"
    )


# ================= FOOTER =================
st.divider()

st.caption(
    "RETAILPULSE | Customer Intelligence & Business Analytics"
)
