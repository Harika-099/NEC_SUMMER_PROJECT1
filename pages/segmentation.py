import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(layout="wide")

st.title("👥 Customer Segmentation Analysis")

df = pd.read_csv(
    "data/customer_churn_dataset-training-master.csv"
)

# Create Segments

df["Segment"] = pd.qcut(
    df["Total Spend"],
    q=4,
    labels=[
        "Low Value",
        "Medium Value",
        "High Value",
        "VIP Customers"
    ]
)

# Metrics

c1, c2, c3, c4 = st.columns(4)

c1.metric(
    "Total Customers",
    len(df)
)

c2.metric(
    "VIP Customers",
    len(df[df["Segment"]=="VIP Customers"])
)

c3.metric(
    "High Value",
    len(df[df["Segment"]=="High Value"])
)

c4.metric(
    "Revenue",
    f"${df['Total Spend'].sum():,.0f}"
)

st.divider()

col1,col2 = st.columns(2)

with col1:

    fig = px.pie(
        df,
        names="Segment",
        title="Customer Segment Distribution",
        hole=0.4
    )

    st.plotly_chart(
        fig,
        width='stretch'
    )

with col2:

    segment_revenue = (
        df.groupby("Segment")["Total Spend"]
        .sum()
        .reset_index()
    )

    fig = px.bar(
        segment_revenue,
        x="Segment",
        y="Total Spend",
        title="Revenue by Segment"
    )

    st.plotly_chart(
        fig,
        width='stretch'
    )

st.subheader("🏆 VIP Customers")

vip = (
    df[df["Segment"]=="VIP Customers"]
    .sort_values(
        "Total Spend",
        ascending=False
    )
)

st.dataframe(
    vip[
        [
            "CustomerID",
            "Total Spend",
            "Tenure"
        ]
    ].head(50),
    width='stretch'
)