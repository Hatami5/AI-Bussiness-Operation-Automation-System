import streamlit as st
import pandas as pd

def run():
    st.header(" Payment Tracker")

    df = pd.read_csv("payments.csv")

    st.write(df)

    paid = df[df["status"] == "paid"].shape[0]
    pending = df[df["status"] == "pending"].shape[0]

    st.metric("Paid Orders", paid)
    st.metric("Pending Payments", pending)