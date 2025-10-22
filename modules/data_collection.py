import pandas as pd
from config.settings import USER_HOLDINGS_CSV_PATH, USER_INFO_CSV_PATH
#Read both CSV files
holdings_df = pd.read_csv(USER_HOLDINGS_CSV_PATH)
user_df = pd.read_csv(USER_INFO_CSV_PATH)

#Build the final portfolio dictionary
portfolio_dict = {}

def data_collection():
   for acc_id in user_df['account_id'].unique():
            user_df_filtered=user_df[user_df['account_id']==acc_id]
            holdings_df_filtered=holdings_df[holdings_df['account_id']==acc_id]
            user_info = user_df_filtered.iloc[0]
            # it converts the dataframe one record columns and values into series with column name as key and values as values
            portfolio_dict[acc_id] = {
                "user_name": user_info["user_name"],
                "risk_profile": user_info["risk_profile"],
                "cash_balance": float (user_info["cash"]),
                "holdings": holdings_df_filtered[["ticker", "quantity", "cost_basis"]].to_dict(orient="records")
            }
   return portfolio_dict
"""
✅ Final Portfolio Dictionary:
{
    "U1001": {
        "user_name": "Kumar",
        "risk_profile": "moderate",
        "cash_balance": 25000.0,
        "holdings": [
            {"ticker": "AAPL", "quantity": 10, "cost_basis": 150},
            {"ticker": "TSLA", "quantity": 5, "cost_basis": 700},
            {"ticker": "GOOG", "quantity": 8, "cost_basis": 1200},
            {"ticker": "MSFT", "quantity": 6, "cost_basis": 250},
            {"ticker": "AMZN", "quantity": 12, "cost_basis": 130},
            {"ticker": "INFY", "quantity": 15, "cost_basis": 1500},
            {"ticker": "TCS", "quantity": 10, "cost_basis": 3300},
            {"ticker": "HDFCBANK", "quantity": 20, "cost_basis": 1600},
            {"ticker": "RELIANCE", "quantity": 12, "cost_basis": 2600}
        ]
    },
    "U1002": {
        "user_name": "Prem",
        "risk_profile": "conservative",
        "cash_balance": 18000.0,
        "holdings": [
            {"ticker": "AAPL", "quantity": 20, "cost_basis": 300},
            {"ticker": "TSLA", "quantity": 5, "cost_basis": 700},
            {"ticker": "GOOG", "quantity": 8, "cost_basis": 1200},
            {"ticker": "MSFT", "quantity": 12, "cost_basis": 500},
            {"ticker": "AMZN", "quantity": 12, "cost_basis": 130},
            {"ticker": "INFY", "quantity": 15, "cost_basis": 1500},
            {"ticker": "TCS", "quantity": 10, "cost_basis": 3300},
            {"ticker": "HDFCBANK", "quantity": 20, "cost_basis": 1600},
            {"ticker": "RELIANCE", "quantity": 12, "cost_basis": 2600}
        ]
    }
}
"""