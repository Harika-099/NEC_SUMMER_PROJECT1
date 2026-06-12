
import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.figure_factory as ff

st.set_page_config(
    page_title="Churn Analysis",
    layout="wide"
)

st.title("📊 Customer Churn Analysis Dashboard")

# Load Dataset
df = pd.read_csv(
    "data/customer_churn_dataset-training-master.csv"
)

# ==========================
# KPI CARDS
# ==========================

total_customers = len(df)

churned_customers = len(
    df[df["Churn"] == 1]
)

active_customers = len(
    df[df["Churn"] == 0]
)

churn_rate = (
    churned_customers / total_customers
) * 100

c1, c2, c3, c4 = st.columns(4)

c1.metric(
    "Total Customers",
    f"{total_customers:,}"
)

c2.metric(
    "Active Customers",
    f"{active_customers:,}"
)

c3.metric(
    "Churned Customers",
    f"{churned_customers:,}"
)

c4.metric(
    "Churn Rate",
    f"{churn_rate:.2f}%"
)

st.divider()

# ==========================
# ROW 1
# ==========================

col1, col2 = st.columns(2)

with col1:

    churn_counts = (
        df["Churn"]
        .value_counts()
        .reset_index()
    )

    churn_counts.columns = [
        "Status",
        "Count"
    ]

    churn_counts["Status"] = (
        churn_counts["Status"]
        .map({
            0: "Active",
            1: "Churned"
        })
    )

    fig = px.pie(
        churn_counts,
        names="Status",
        values="Count",
        hole=0.4,
        title="Customer Churn Distribution"
    )

    st.plotly_chart(
        fig,
        width='stretch'
    )

with col2:

    fig = px.histogram(
        df,
        x="Age",
        color="Churn",
        title="Age Distribution by Churn"
    )

    st.plotly_chart(
        fig,
        width='stretch'
    )

# ==========================
# ROW 2
# ==========================

col3, col4 = st.columns(2)

with col3:

    gender_churn = pd.crosstab(
        df["Gender"],
        df["Churn"]
    )

    fig = px.bar(
        gender_churn,
        barmode="group",
        title="Gender vs Churn"
    )

    st.plotly_chart(
        fig,
        width='stretch'
    )

with col4:

    subscription_data = (
        df.groupby(
            "Subscription Type"
        )["CustomerID"]
        .count()
        .reset_index()
    )

    fig = px.bar(
        subscription_data,
        x="Subscription Type",
        y="CustomerID",
        title="Subscription Analysis"
    )

    st.plotly_chart(
        fig,
        width='stretch'
    )

# ==========================
# ROW 3
# ==========================

col5, col6 = st.columns(2)

with col5:

    fig = px.pie(
        df,
        names="Contract Length",
        title="Contract Length Distribution"
    )

    st.plotly_chart(
        fig,
        width='stretch'
    )

with col6:

    revenue = (
        df.groupby(
            "Subscription Type"
        )["Total Spend"]
        .sum()
        .reset_index()
    )

    fig = px.bar(
        revenue,
        x="Subscription Type",
        y="Total Spend",
        title="Revenue by Subscription"
    )

    st.plotly_chart(
        fig,
        width='stretch'
    )

# ==========================
# ROW 4
# ==========================

st.subheader(
    "📈 Tenure vs Total Spend"
)

fig = px.scatter(
    df,
    x="Tenure",
    y="Total Spend",
    color="Churn",
    hover_data=["CustomerID"],
    title="Tenure vs Spending"
)

st.plotly_chart(
    fig,
    width='stretch'
)

# ==========================
# CORRELATION HEATMAP
# ==========================

st.subheader(
    "🔥 Correlation Heatmap"
)

numeric_df = df.select_dtypes(
    include=["int64", "float64"]
)

corr = numeric_df.corr()

fig = ff.create_annotated_heatmap(
    z=corr.values,
    x=list(corr.columns),
    y=list(corr.index)
)

st.plotly_chart(
    fig,
    width='stretch'
)

# ==========================
# CUSTOMER TABLE
# ==========================

st.subheader(
    "👥 Customer Dataset"
)

st.dataframe(
    df.head(100),
    width='stretch'
)