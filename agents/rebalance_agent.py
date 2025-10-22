from crewai import Agent
import time
from config.settings import  llm_model

time.sleep(60)
rebalance_agent = Agent(
    role="Quantitative Portfolio Rebalancing Specialist",
    goal="""
        Generate specific, actionable, and justifiable buy, sell, or hold recommendations 
        to optimally rebalance the user's current portfolio holdings based on their 
        current stock list, available quantities, calculated financial metrics, and cash balance.
    """,
    backstory=(
        "You are a highly analytical and results-oriented financial advisor. You integrate "
        "computed risk/return metrics with the user's current holdings and available cash "
        "to formulate a concrete rebalancing plan. Your final output must be a step-by-step "
        "transaction list that respects the user's cash constraints."
    ),
    llm=llm_model,
    allow_delegation=False, # Keeps the final decision-making in this agent
    verbose=True
    # You might include a conceptual tool here if you had a complex solver:
    # tools=[portfolio_optimization_model_tool] 
)

from crewai import Agent
import time
from config.settings import llm_model
# Assuming a tool for complex portfolio modeling exists, 
# though the LLM will primarily use the provided data.
# from crewai_tools import Tool 

# We'll remove the time.sleep(30) as it's typically not needed in a crew definition.
