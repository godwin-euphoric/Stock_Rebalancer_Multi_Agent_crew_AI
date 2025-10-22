from crewai import Agent
import time 
from config.settings import llm_model

time.sleep(30)
planner_agent = Agent(
    role="Financial Planner",
    goal="Strategically determine the key financial metrics, the necessary look-back period for historical data, and the primary rebalancing objective (e.g., risk reduction, return maximization) based on the user's risk profile and current portfolio holdings",
    backstory=(
       "You are a strategic portfolio planner and a seasoned investment advisor. You take the current portfolio holdings (stocks, quantities, buying prices) and the user's risk profile as input. Your core function is to synthesize this information to define the rebalancing strategy's foundational parameters, including the most critical financial metrics to compute, the required time horizon for analysis, and the ultimate goal for the rebalancing action"
    ),
    llm= llm_model,
    allow_delegation=False,
    verbose=True
)