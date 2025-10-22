# agents/metrics_agent.py
from crewai import Agent
from crewai.tools import tool
from config.settings import llm_model
from tools.yfinance_data_tool import fetch_stock_history  # Updated to decorator-based tool
import time 

time.sleep(60)
# Define the Metrics Calculation Agent
metrics_agent = Agent(
    role="Metrics Calculation Agent",
    goal="""
        Calculate a comprehensive set of financial metrics for a given list of stocks 
        using 5 years of historical price data. The calculation must be based purely 
        on the metrics list provided by the Planner.
    """,
    backstory="""
        You are an expert quantitative analyst specializing in transforming raw stock 
        price data into precise and actionable financial metrics. You calculate key 
        indicators such as Annualized Return, Volatility, and CAGR using the provided 
        Yahoo Finance data fetching tool and advanced reasoning with LLMs.
    """,
    llm=llm_model,             # The LLM used for reasoning and calculations
    verbose=True,              # Print reasoning steps for debugging
    allow_delegation=False,    # This agent performs the task directly
    tools=[fetch_stock_history]  # Registered tool for fetching historical stock data
)
