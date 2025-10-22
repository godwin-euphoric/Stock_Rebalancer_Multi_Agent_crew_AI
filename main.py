# main.py
import pandas as pd

#Patch globally before CrewAI is imported or used
from modules.data_collection import data_collection
from crew.crew_agent import portfolio_crew


def main():
    portfolio=data_collection()
    print(portfolio)
    print("***")
    for acc_id, details in portfolio.items():
        print(f"\n🚀 Running Crew for Account: {acc_id}")
        inputs = {
            "user_name": details["user_name"],
            "risk_profile": details["risk_profile"],
            "cash_balance": details["cash_balance"],
            "holdings": details["holdings"],
                 }
        inputs["stocks"]= [holding["ticker"] for holding in details["holdings"]]
        print(inputs)

        try:
         result = portfolio_crew.kickoff(inputs=inputs)
         print("\n✅ Crew completed successfully!")
         print("🔍 Result:", result)
        except Exception as e:
         print("❌ Crew execution failed:", e)


if __name__ == "__main__":
    main()
