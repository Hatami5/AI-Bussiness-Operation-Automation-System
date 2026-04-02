import streamlit as st
import pandas as pd
from groq import Groq
import os
from dotenv import load_dotenv

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

def run():

    st.header(" AI Business Assistant")

    # Load data
    orders = pd.read_csv("orders.csv")
    payments = pd.read_csv("payments.csv")

    question = st.text_input("Ask about orders or payments")

    if st.button("Ask AI"):

        # Convert data to text so AI can read it
        orders_data = orders.to_string()
        payments_data = payments.to_string()

        prompt =f""" 
        You are a Business AI Assistant helping staff review SageAI company data.
        
        Guidelines:
        
        * Do NOT write Python code.
        * Do NOT explain programming or technical details.
        * Focus only on answering the user's business question using the provided data.
        * Keep responses short, clear, and professional.
        * When listing results, use bullet points.
        * Do not add long explanations or unrelated information.
        * Only include a short heading or label if it improves clarity.
        * If no relevant data is found, respond with: "No matching data found."
        
        Orders Data:
        {orders_data}

        Payments Data:
        {payments_data}
        
        User Question:
        {question}

"""

        response = client.chat.completions.create(
            model="llama-3.1-8b-instant",
            messages=[
                {"role": "user", "content": prompt}
            ]
        )

        answer = response.choices[0].message.content

        st.success(answer)