# tasks/evaluator_task.py

from crewai import Task
from agents.evaluator_agent import evaluator_agent 

evaluate_task = Task(
    description=(
        f"You must evaluate the rebalancing plan by reviewing three distinct data sets:\
           1. **User Financial Context:** ({{risk_profile}}, {{Cash Balance}}) \
           2. **Calculated Metrics: metrics calculated in Metrics agent \
           3. **Proposed Rebalance Plan: rebalance suggestion provided by rebalance agent \
            **Evaluation Criteria:** \
             A. **Alignment:** Does the Proposed Rebalance Plan (3) align with the Calculated Metrics (2) and the user Financial context (1)? \
             B. **Feasibility:** Does the plan respect the user's cash balance and available quantities? \
             C. **Logic:** Is the rationale for each transaction sound and supported by the metrics? \
             Based on these criteria, assign a quality score (0.0 to 1.0) and provide a final Pass/Fail judgment."
    ),
    agent=evaluator_agent,
    expected_output=(
        "A JSON object with the following structure:\n"
        "{\n"
        "  'evaluation_score': [numeric score between 0.0 and 1.0],\n"
        "  'evaluation_result': [string: 'PASS' or 'FAIL'],\n"
        "  'feedback_summary': [string: 'A brief, actionable summary of what worked or what needs improvement.']\n"
        "}"
    ),
)