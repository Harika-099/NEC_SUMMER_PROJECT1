import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="Dashboard", layout="wide")

st.title("📊 Customer Analytics Dashboard")

df = pd.read_csv(
    "data/customer_churn_dataset-training-master.csv"
)

# KPIs
c1, c2, c3, c4 = st.columns(4)

c1.metric("Total Customers", len(df))
c2.metric("Average Age", round(df["Age"].mean(), 1))
c3.metric("Revenue", f"${df['Total Spend'].sum():,.0f}")
c4.metric("Churn Rate", f"{df['Churn'].mean()*100:.2f}%")

st.divider()

col1, col2 = st.columns(2)

with col1:
    fig = px.pie(
        df,
        names="Gender",
        title="Gender Distribution"
    )
    st.plotly_chart(fig, width='stretch')

with col2:
    fig = px.histogram(
        df,
        x="Age",
        title="Age Distribution"
    )
    st.plotly_chart(fig, width='stretch')

col3, col4 = st.columns(2)

with col3:
    fig = px.bar(
        df["Subscription Type"]
        .value_counts()
        .reset_index(),
        x="Subscription Type",
        y="count",
        title="Subscription Type"
    )
    st.plotly_chart(fig, width='stretch')

with col4:
    fig = px.scatter(
        df,
        x="Tenure",
        y="Total Spend",
        color="Churn",
        title="Tenure vs Spending"
    )
    st.plotly_chart(fig, width='stretch')

st.subheader("Customer Dataset")

st.dataframe(df, width='stretch')