import streamlit as st
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

st.title("Sales Data Visualization Dashboard")

# Create dataset
data = {
    "Month": [
        "Jan", "Feb", "Mar", "Apr", "May",
        "Jun", "Jul", "Aug", "Sep", "Oct"
    ],
    "Sales": [
        12000, 15000, 18000, 14000, 22000,
        25000, 21000, 28000, 30000, 32000
    ],
    "Profit": [
        2000, 3000, 3500, 2500, 5000,
        5500, 4500, 6000, 6500, 7000
    ]
}

df = pd.DataFrame(data)

st.subheader("Sales Dataset")
st.dataframe(df)

# Sales bar chart
st.subheader("Monthly Sales Bar Chart")

fig1, ax1 = plt.subplots()
sns.barplot(data=df, x="Month", y="Sales", ax=ax1)
ax1.set_title("Monthly Sales")
plt.xticks(rotation=45)
st.pyplot(fig1)
plt.close(fig1)

# Sales line chart
st.subheader("Sales Trend")

fig2, ax2 = plt.subplots()
sns.lineplot(data=df, x="Month", y="Sales", marker="o", ax=ax2)
ax2.set_title("Monthly Sales Trend")
plt.xticks(rotation=45)
st.pyplot(fig2)
plt.close(fig2)

# Distribution plot
st.subheader("Sales Distribution")

fig3, ax3 = plt.subplots()
sns.histplot(data=df, x="Sales", kde=True, ax=ax3)
ax3.set_title("Distribution of Sales")
st.pyplot(fig3)
plt.close(fig3)

# Box plot
st.subheader("Sales Box Plot")

fig4, ax4 = plt.subplots()
sns.boxplot(data=df, y="Sales", ax=ax4)
st.pyplot(fig4)
plt.close(fig4)

# Correlation heatmap
st.subheader("Correlation Analysis")

fig5, ax5 = plt.subplots()
sns.heatmap(
    df[["Sales", "Profit"]].corr(),
    annot=True,
    cmap="coolwarm",
    ax=ax5
)
st.pyplot(fig5)
plt.close(fig5)

# Regression plot
st.subheader("Sales and Profit Relationship")

fig6, ax6 = plt.subplots()
sns.regplot(data=df, x="Sales", y="Profit", ax=ax6)
st.pyplot(fig6)
plt.close(fig6)