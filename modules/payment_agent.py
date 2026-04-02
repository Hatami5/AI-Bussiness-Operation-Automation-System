import streamlit as st
import pandas as pd
from groq import Groq
import os
from dotenv import load_dotenv

from utils.data_loader import load_payments

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

def run():

    st.header(" AI Payment Reminder Agent")

    df = load_payments()

    pending = df[df["status"] == "pending"]

    st.subheader("Pending Payments")

    st.dataframe(pending)

    if st.button("Generate AI Reminder Messages"):

        for index, row in pending.iterrows():

            client_name = row["client_name"]
            amount = row["amount"]
            order_id = row["order_id"]

            prompt = f"""
Write a professional payment reminder message from SageAI .

Client Name: {client_name}
Order ID: {order_id}
Pending Amount: ${amount}

short and concise message, no more than 50 words.
The tone should be polite and professional.
"""

            response = client.chat.completions.create(
                model="llama-3.1-8b-instant",
                messages=[{"role": "user", "content": prompt}]
            )

            message = response.choices[0].message.content

            st.write(f" Message for {client_name}")
            st.success(message)