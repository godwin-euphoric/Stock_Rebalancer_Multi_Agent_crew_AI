from crewai import Task
from agents.planner_agent import planner_agent

# The planner_agent will be used to analyze the risk profile and define metrics.
plan_task = Task(
    description=(
        "Analyze the user's risk profile to determine and define the most relevant "
        "portfolio metrics that should be computed for this specific profile. "
        "For example, a 'High-Risk' profile would heavily focus on volatility and maximum drawdown, "
        "while a 'Low-Risk' profile would prioritize capital preservation metrics and stable returns."
    ),
    expected_output="A single, structured JSON object following this format: "
                    "{'metrics': ['metric_1', 'metric_2', 'metric_3'], 'rationale': 'A concise explanation of why these specific metrics were chosen based on the user\\'s risk profile.'}",
    agent=planner_agent
)