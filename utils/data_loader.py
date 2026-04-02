import pandas as pd
import os

ORDERS_FILE = "orders.csv"
PAYMENTS_FILE = "payments.csv"


def load_orders():
    """Load orders data"""
    if os.path.exists(ORDERS_FILE):
        return pd.read_csv(ORDERS_FILE)
    else:
        return pd.DataFrame()


def load_payments():
    """Load payments data"""
    if os.path.exists(PAYMENTS_FILE):
        return pd.read_csv(PAYMENTS_FILE)
    else:
        return pd.DataFrame()


def save_orders(df):
    """Save orders data"""
    df.to_csv(ORDERS_FILE, index=False)


def save_payments(df):
    """Save payments data"""
    df.to_csv(PAYMENTS_FILE, index=False)