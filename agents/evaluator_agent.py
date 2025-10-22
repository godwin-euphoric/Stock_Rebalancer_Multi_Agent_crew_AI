# agents/evaluator_agent.py
import time
from crewai import Agent
from config.settings import llm_model

# We'll remove the time.sleep(30) as it's typically not needed in a crew definition.
time.sleep(30)
evaluator_agent = Agent(
    role="Portfolio Recommendation Quality Assessor (QA)",
    goal=(
        "Validate the completeness, logical consistency, and financial prudence of "
        "the portfolio rebalancing recommendations against the initial user data "
        "(risk profile, holdings, cash) and the calculated financial metrics. "
        "The output must be a clear Pass/Fail determination and a justification score."
    ),
    backstory=(
        "You are a rigorous, final-stage financial auditor. You meticulously cross-reference "
        "the computed metrics, the user's initial financial context, and the proposed "
        "rebalancing plan. Your primary function is to catch errors, ensure the plan "
        "is fiscally responsible, and confirm the logic aligns with the stated risk profile."
    ),
    llm=llm_model,
    allow_delegation=False,
    verbose=True
)