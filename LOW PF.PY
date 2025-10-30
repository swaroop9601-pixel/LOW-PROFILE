import streamlit as st
import pandas as pd

# Title
st.set_page_config(page_title="Investment Portfolio Dashboard", layout="centered")
st.title("💰 Investment Portfolio Dashboard")
st.markdown("### Overview of Asset Allocation, Risk, and Reward")

# Data
data = {
    "ASSET": [
        "Government Securities (Gilt Funds)",
        "Fix Deposit",
        "Arbitrage Funds",
        "Liquid Funds",
        "Corporate Bonds",
        "Gold ETFs",
        "Dividend Paying Stock (Blue Chip)"
    ],
    "RISK": ["Very Low", "Very Low", "Very Low", "Very Low", "Low", "Low", "Low"],
    "REWARD": [6.5, 6.0, 7.0, 6.0, 6.75, 5.5, 5.5],
    "TIME FOR INVESTMENT": ["3-5 years", "5 years", "1-2 years", "0-1 year", "2-5 years", "3+ years", "5+ years"],
    "PERCENTAGE": [20, 20, 15, 5, 18, 12, 10]
}

df = pd.DataFrame(data)

# Display Data
st.dataframe(df, use_container_width=True)

# Pie Chart - Asset Allocation
st.markdown("### 📊 Portfolio Allocation by Percentage")
st.bar_chart(df.set_index("ASSET")["PERCENTAGE"])

# Average Reward
avg_reward = df["REWARD"].mean()
st.metric(label="Average Expected Reward", value=f"{avg_reward:.2f}%")

# Risk Distribution
risk_counts = df["RISK"].value_counts()
st.markdown("### ⚖️ Risk Distribution")
st.bar_chart(risk_counts)

# Footer
st.markdown("---")
st.markdown("📈 *Created with Streamlit by [Your Name]*")

