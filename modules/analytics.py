import streamlit as st
import pandas as pd
import plotly.express as px

def run():
    st.header(" Business Insights")

    df = pd.read_csv("payments.csv")

    chart = px.pie(df, names="status", title="Payment Distribution")

    st.plotly_chart(chart)