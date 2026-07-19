import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path

# -------------------------------------------------
# PAGE CONFIG
# -------------------------------------------------
st.set_page_config(
    page_title="SmartCommerce Analytics Dashboard",
    page_icon="🛒",
    layout="wide"
)

st.title("🛒 SmartCommerce Analytics Dashboard")
st.markdown("### ReadyNest Project 5")

# -------------------------------------------------
# LOAD DATA
# -------------------------------------------------
BASE_DIR = Path(__file__).parent

DATA_DIR = BASE_DIR / "data" / "cleaned"

orders = pd.read_csv(DATA_DIR / "cleaned_orders.csv")
payments = pd.read_csv(DATA_DIR / "cleaned_payments.csv")
products = pd.read_csv(DATA_DIR / "cleaned_products.csv")
reviews = pd.read_csv(DATA_DIR / "cleaned_reviews.csv")
customers = pd.read_csv(DATA_DIR / "cleaned_customers.csv")
sellers = pd.read_csv(DATA_DIR / "cleaned_sellers.csv")

# -------------------------------------------------
# DATA PREPARATION
# -------------------------------------------------
orders["order_purchase_timestamp"] = pd.to_datetime(
    orders["order_purchase_timestamp"]
)

orders["Year"] = orders["order_purchase_timestamp"].dt.year
orders["Month"] = orders["order_purchase_timestamp"].dt.month_name()

# -------------------------------------------------
# SIDEBAR
# -------------------------------------------------
st.sidebar.header("📌 Filters")

selected_year = st.sidebar.selectbox(
    "Select Year",
    sorted(orders["Year"].dropna().unique())
)

filtered_orders = orders[
    orders["Year"] == selected_year
]

# -------------------------------------------------
# KPI SECTION
# -------------------------------------------------
total_orders = len(filtered_orders)

delivered_orders = (
    filtered_orders["order_status"]
    .eq("delivered")
    .sum()
)

payment_total = payments["payment_value"].sum()

avg_payment = payments["payment_value"].mean()

col1, col2, col3, col4 = st.columns(4)

col1.metric(
    "Total Orders",
    f"{total_orders:,}"
)

col2.metric(
    "Delivered Orders",
    f"{delivered_orders:,}"
)

col3.metric(
    "Total Revenue",
    f"₹ {payment_total:,.2f}"
)

col4.metric(
    "Average Payment",
    f"₹ {avg_payment:,.2f}"
)

st.divider()
# =====================================================
# ORDER STATUS ANALYSIS
# =====================================================

st.subheader("📦 Order Status Analysis")

status_count = (
    filtered_orders["order_status"]
    .value_counts()
    .reset_index()
)

status_count.columns = ["Order Status", "Count"]

fig_status = px.bar(
    status_count,
    x="Order Status",
    y="Count",
    color="Order Status",
    text="Count",
    title="Orders by Status"
)

fig_status.update_layout(
    xaxis_title="Order Status",
    yaxis_title="Number of Orders",
    template="plotly_white"
)

st.plotly_chart(fig_status, use_container_width=True)

st.divider()

# =====================================================
# PAYMENT ANALYTICS
# =====================================================

st.subheader("💳 Payment Analytics")

payment_summary = (
    payments.groupby("payment_type")["payment_value"]
    .sum()
    .reset_index()
)

payment_summary.columns = ["Payment Type", "Total Payment"]

col1, col2 = st.columns(2)

with col1:

    fig_payment = px.pie(
        payment_summary,
        names="Payment Type",
        values="Total Payment",
        hole=0.45,
        title="Payment Type Distribution"
    )

    st.plotly_chart(fig_payment, use_container_width=True)

with col2:

    fig_payment_bar = px.bar(
        payment_summary,
        x="Payment Type",
        y="Total Payment",
        color="Payment Type",
        text_auto=".2s",
        title="Revenue by Payment Type"
    )

    fig_payment_bar.update_layout(
        template="plotly_white"
    )

    st.plotly_chart(
        fig_payment_bar,
        use_container_width=True
    )

st.divider()
# =====================================================
# PRODUCT ANALYTICS
# =====================================================

st.subheader("📦 Product Analytics")

top_categories = (
    products["product_category_name"]
    .fillna("Unknown")
    .value_counts()
    .head(10)
    .reset_index()
)

top_categories.columns = ["Category", "Products"]

fig_products = px.bar(
    top_categories,
    x="Products",
    y="Category",
    orientation="h",
    color="Products",
    text="Products",
    title="Top 10 Product Categories"
)

fig_products.update_layout(
    template="plotly_white",
    yaxis={"categoryorder": "total ascending"}
)

st.plotly_chart(fig_products, use_container_width=True)

st.divider()

# =====================================================
# CUSTOMER REVIEW ANALYTICS
# =====================================================

st.subheader("⭐ Customer Reviews")

review_summary = (
    reviews["review_score"]
    .value_counts()
    .sort_index()
    .reset_index()
)

review_summary.columns = ["Rating", "Count"]

col1, col2 = st.columns(2)

with col1:

    fig_reviews = px.bar(
        review_summary,
        x="Rating",
        y="Count",
        color="Rating",
        text="Count",
        title="Review Score Distribution"
    )

    fig_reviews.update_layout(template="plotly_white")

    st.plotly_chart(fig_reviews, use_container_width=True)

with col2:

    avg_rating = reviews["review_score"].mean()

    st.metric(
        "Average Review Rating",
        f"{avg_rating:.2f} ⭐"
    )

    st.metric(
        "Total Reviews",
        f"{len(reviews):,}"
    )

st.divider()

# =====================================================
# SELLER ANALYTICS
# =====================================================

st.subheader("🏪 Seller Analytics")

top_states = (
    sellers["seller_state"]
    .value_counts()
    .head(10)
    .reset_index()
)

top_states.columns = ["State", "Sellers"]

fig_states = px.bar(
    top_states,
    x="State",
    y="Sellers",
    color="Sellers",
    text="Sellers",
    title="Top Seller States"
)

fig_states.update_layout(
    template="plotly_white"
)

st.plotly_chart(fig_states, use_container_width=True)

st.divider()
# =====================================================
# MONTHLY ORDER TREND
# =====================================================

st.subheader("📈 Monthly Orders Trend")

monthly_orders = (
    filtered_orders
    .groupby(filtered_orders["order_purchase_timestamp"].dt.to_period("M"))
    .size()
    .reset_index(name="Orders")
)

monthly_orders["Month"] = monthly_orders[
    "order_purchase_timestamp"
].astype(str)

fig_monthly = px.line(
    monthly_orders,
    x="Month",
    y="Orders",
    markers=True,
    title="Monthly Orders Trend"
)

fig_monthly.update_layout(
    template="plotly_white",
    xaxis_title="Month",
    yaxis_title="Number of Orders"
)

st.plotly_chart(fig_monthly, use_container_width=True)

st.divider()

# =====================================================
# DATASET PREVIEW
# =====================================================

st.subheader("📄 Orders Dataset Preview")

st.dataframe(
    filtered_orders.head(20),
    use_container_width=True
)

st.divider()

# =====================================================
# QUICK DATA SUMMARY
# =====================================================

st.subheader("📊 Dataset Summary")

summary_col1, summary_col2, summary_col3 = st.columns(3)

summary_col1.metric(
    "Customers",
    f"{customers.shape[0]:,}"
)

summary_col2.metric(
    "Products",
    f"{products.shape[0]:,}"
)

summary_col3.metric(
    "Sellers",
    f"{sellers.shape[0]:,}"
)

st.divider()

# =====================================================
# FOOTER
# =====================================================

st.markdown("---")

st.markdown(
    """
    ### 📌 SmartCommerce Analytics Dashboard

    **Developed by:** Jaspreet Kaur

    **Project:** ReadyNest Project 5

    **Tools Used:**
    - Python
    - Pandas
    - Plotly
    - Streamlit

    """
)