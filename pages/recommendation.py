import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(layout="wide")

st.title("🎯 AI Recommendation Engine")

df = pd.read_csv(
    "data/customer_churn_dataset-training-master.csv"
)

# High Risk Customers

high_risk = df[
    (df["Churn"] == 1)
]

high_value = df.sort_values(
    "Total Spend",
    ascending=False
).head(20)

loyal_customers = df[
    df["Tenure"] > df["Tenure"].median()
]

c1,c2,c3,c4 = st.columns(4)

c1.metric(
    "High Risk",
    len(high_risk)
)

c2.metric(
    "Loyal Customers",
    len(loyal_customers)
)

c3.metric(
    "Top Customers",
    len(high_value)
)

c4.metric(
    "Retention Score",
    f"{100-(df['Churn'].mean()*100):.2f}%"
)

st.divider()

st.subheader("⚠ Retention Actions")

st.warning(
    "Offer discount coupons to customers with high churn probability."
)

st.info(
    "Send personalized emails to inactive customers."
)

st.success(
    "Provide loyalty rewards to long-term customers."
)

st.success(
    "Upgrade premium plans for high-spending customers."
)

st.divider()

col1,col2 = st.columns(2)

with col1:

    churn_data = (
        df["Churn"]
        .value_counts()
        .reset_index()
    )

    churn_data.columns = [
        "Status",
        "Count"
    ]

    churn_data["Status"] = churn_data[
        "Status"
    ].map(
        {
            0:"Active",
            1:"Churned"
        }
    )

    fig = px.pie(
        churn_data,
        names="Status",
        values="Count",
        title="Customer Health"
    )

    st.plotly_chart(
        fig,
        width='stretch'
    )

with col2:

    fig = px.histogram(
        high_value,
        x="Total Spend",
        title="Top Customer Spending"
    )

    st.plotly_chart(
        fig,
        width='stretch'
    )

st.subheader("🏆 Top Revenue Customers")

st.dataframe(
    high_value[
        [
            "CustomerID",
            "Total Spend",
            "Tenure"
        ]
    ],
    width='stretch'
)