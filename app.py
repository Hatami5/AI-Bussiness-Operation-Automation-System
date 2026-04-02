import streamlit as st
from modules import order_manager, payment_tracker, ai_assistant, analytics, payment_agent

st.set_page_config(page_title="AI Business Automation", layout="wide")

st.title(" AI Business Operations Dashboard")

menu = st.sidebar.selectbox(
    "Select Module",
    ["Order Manager", "Payment Tracker", "AI Customer Assistant", "Analytics", "Payment Agent"]
)

if menu == "Order Manager":
    order_manager.run()

elif menu == "Payment Tracker":
    payment_tracker.run()

elif menu == "AI Customer Assistant":
    ai_assistant.run()

elif menu == "Analytics":
    analytics.run()
elif menu == "Payment Agent":
    payment_agent.run()