import streamlit as st
import pandas as pd

from utils.data_loader import load_orders

def run():
    st.header(" Order Management")

    df = pd.DataFrame(load_orders())

    if df is not None and not df.empty:
        st.write(df)

        st.success("Orders loaded successfully!")