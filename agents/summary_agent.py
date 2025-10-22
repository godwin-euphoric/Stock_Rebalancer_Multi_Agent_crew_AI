# agents/summary_agent.py
import time
from crewai import Agent
from config.settings import llm_model

time.sleep(60)
summary_agent= Agent(
    role="Portfolio Summary Analyst",
    goal=(
        "Summarize the rebalancing recommendations into a clear, human-readable explanation. "
        "Include the main reasoning behind each action (why buy/sell/hold was suggested)."
    ),
    backstory=(
        "You are an experienced investment strategist who prepares final summaries for investors. "
        "You take complex rebalancing outputs and explain them simply — focusing on reasoning, "
        "risk adjustment, and expected outcomes."
    ),
    llm=llm_model,
    allow_delegation=False,
    verbose=True
)