# tasks/metrics_task.py
from crewai import Task
from agents.metrics_agent import metrics_agent

metrics_task = Task(
    description=f"""
        1. **Retrieve Data:** Use the 'YFinance Historical Data Fetcher' tool to get 5 years of 
           Adjusted Close prices for the stocks listed in the following JSON:
           {{stocks}}

        2. **Calculate Metrics:** Based on the historical data returned by the tool, 
           calculate *all* metrics listed in the previous planner output JSON.
                      
           DO NOT hardcode any calculations. Use your internal knowledge and the 
           historical price data to calculate the required metrics.

        3. **Format Output:** Present the final results as a clean, structured JSON 
           object where the keys are the stock tickers and the values are the calculated metrics.
    """,
    expected_output="""
        A single JSON object containing the calculated financial metrics for each stock 
        ticker over the 5-year period. Example metrics:
        {
          "AAPL": {
            "Annualized Return": "18.5%",
            "Volatility": "25.1%"
          },
          "MSFT": {
            "Annualized Return": "20.2%",
            "Volatility": "22.4%"
          }
        }
    """,
    agent=metrics_agent  
)
