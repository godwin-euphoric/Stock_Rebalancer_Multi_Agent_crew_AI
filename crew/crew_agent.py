from crewai import Crew
from agents.planner_agent import planner_agent
from agents.metrics_agent import metrics_agent
from agents.rebalance_agent import rebalance_agent
from agents.evaluator_agent import evaluator_agent
from agents.summary_agent import summary_agent

from tasks.plan_task import plan_task
from tasks.metrics_task import metrics_task
from tasks.rebalance_task import rebalance_task
from tasks.evaluator_task import evaluate_task
from tasks.summary_task import summarize_task

portfolio_crew=Crew(
    agents=[planner_agent,metrics_agent,rebalance_agent,evaluator_agent,
        summary_agent],
    tasks=[plan_task,metrics_task,rebalance_task,evaluate_task,
        summarize_task],
    verbose=True
)

