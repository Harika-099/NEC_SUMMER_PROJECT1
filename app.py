
import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import joblib

st.set_page_config(
    page_title="AI Driven Customer Analytics",
    page_icon="🎯",
    layout="wide"
)

st.title("🎯 AI Driven Customer Analytics & Churn Prediction Platform")

# =====================
# LOAD DATA
# =====================

@st.cache_data
def load_data():
    return pd.read_csv(
        "data/customer_churn_dataset-training-master.csv"
    )

df = load_data()

# =====================
# SIDEBAR
# =====================

st.sidebar.title("⚙ Controls")

gender_filter = st.sidebar.multiselect(
    "Gender",
    df["Gender"].unique(),
    default=df["Gender"].unique()
)

subscription_filter = st.sidebar.multiselect(
    "Subscription Type",
    df["Subscription Type"].unique(),
    default=df["Subscription Type"].unique()
)

filtered_df = df[
    (df["Gender"].isin(gender_filter))
    &
    (df["Subscription Type"].isin(subscription_filter))
]

# =====================
# KPI CARDS
# =====================

total_customers = len(filtered_df)

churned = len(
    filtered_df[
        filtered_df["Churn"] == 1
    ]
)

active = total_customers - churned

churn_rate = (
    churned / total_customers * 100
)

revenue = filtered_df["Total Spend"].sum()

c1, c2, c3, c4 = st.columns(4)

c1.metric(
    "Customers",
    f"{total_customers:,}"
)

c2.metric(
    "Churned",
    f"{churned:,}"
)

c3.metric(
    "Active",
    f"{active:,}"
)

c4.metric(
    "Revenue",
    f"${revenue:,.0f}"
)

st.divider()

# =====================
# CHARTS
# =====================

col1, col2 = st.columns(2)

with col1:

    fig = px.pie(
        filtered_df,
        names="Churn",
        title="Customer Churn Distribution"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

with col2:

    fig = px.histogram(
        filtered_df,
        x="Age",
        title="Age Distribution"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

# =====================
# SEGMENTATION
# =====================

st.subheader("👥 Customer Segmentation")

high_value = filtered_df[
    filtered_df["Total Spend"]
    >
    filtered_df["Total Spend"].quantile(0.75)
]

medium_value = filtered_df[
    (
        filtered_df["Total Spend"]
        >
        filtered_df["Total Spend"].quantile(0.40)
    )
    &
    (
        filtered_df["Total Spend"]
        <=
        filtered_df["Total Spend"].quantile(0.75)
    )
]

low_value = filtered_df[
    filtered_df["Total Spend"]
    <=
    filtered_df["Total Spend"].quantile(0.40)
]

s1, s2, s3 = st.columns(3)

s1.metric(
    "High Value",
    len(high_value)
)

s2.metric(
    "Medium Value",
    len(medium_value)
)

s3.metric(
    "Low Value",
    len(low_value)
)

segment_df = pd.DataFrame({
    "Segment":[
        "High Value",
        "Medium Value",
        "Low Value"
    ],
    "Customers":[
        len(high_value),
        len(medium_value),
        len(low_value)
    ]
})

fig = px.pie(
    segment_df,
    names="Segment",
    values="Customers",
    title="Customer Segmentation"
)

st.plotly_chart(
    fig,
    use_container_width=True
)

# =====================
# BUSINESS INSIGHTS
# =====================

st.subheader("📊 Business Insights")

avg_spend = filtered_df[
    "Total Spend"
].mean()

avg_tenure = filtered_df[
    "Tenure"
].mean()

avg_usage = filtered_df[
    "Usage Frequency"
].mean()

b1, b2, b3 = st.columns(3)

b1.metric(
    "Average Spend",
    f"${avg_spend:.0f}"
)

b2.metric(
    "Average Tenure",
    f"{avg_tenure:.1f}"
)

b3.metric(
    "Average Usage",
    f"{avg_usage:.1f}"
)

# =====================
# REVENUE ANALYSIS
# =====================

st.subheader("💰 Revenue Analysis")

revenue_data = (
    filtered_df
    .groupby("Subscription Type")
    ["Total Spend"]
    .sum()
    .reset_index()
)

fig = px.bar(
    revenue_data,
    x="Subscription Type",
    y="Total Spend",
    title="Revenue By Subscription"
)

st.plotly_chart(
    fig,
    use_container_width=True
)

# =====================
# TOP CUSTOMERS
# =====================

st.subheader("🏆 Top Spending Customers")

top_customers = (
    filtered_df
    .sort_values(
        "Total Spend",
        ascending=False
    )
    .head(20)
)

st.dataframe(
    top_customers[
        [
            "CustomerID",
            "Total Spend",
            "Tenure",
            "Subscription Type"
        ]
    ],
    use_container_width=True
)

# =====================
# RECOMMENDATIONS
# =====================

st.subheader("🎯 AI Recommendations")

if churn_rate > 50:

    st.error("""
    High churn detected.

    • Launch retention campaign

    • Offer discounts

    • Improve support service

    • Engage inactive customers
    """)

elif churn_rate > 25:

    st.warning("""
    Moderate churn detected.

    • Loyalty rewards

    • Personalized offers

    • Customer engagement emails
    """)

else:

    st.success("""
    Customer base is healthy.

    • Upsell premium plans

    • Referral programs

    • Maintain engagement
    """)

