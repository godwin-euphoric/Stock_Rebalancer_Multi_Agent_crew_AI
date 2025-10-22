from crewai import Task
from agents.rebalance_agent import rebalance_agent

rebalance_task = Task(
    description=(
        "You must perform a detailed portfolio rebalancing analysis and provide a final, "
        "actionable transaction plan using the following four critical pieces of information:\n\n"
        
        "1. **Current Holdings (Stock/Quantity):** {holdings}\n"
        "2. **Calculated Metrics (Risk/Return):** it is available in the ouput of metric agent \n"
        "3. **User Cash Balance:** ${cash_balance}\n"
        "4. **User Risk Profile:** {risk_profile} (e.g., 'Aggressive' or 'Conservative')\n\n"
        
        "**Your Plan Must Include:**\n"
        "a) **Rationale:** Explain *why* the portfolio needs rebalancing based on the metrics and risk profile.\n"
        "b) **Transaction List:** A specific list of *Buy*, *Sell*, or *Hold* actions, including the **ticker symbol** and the **exact quantity** of shares for each transaction. \n"
        "c) **Post-Transaction Cash:** Calculate the estimated cash balance after executing the recommended buys/sells. Your total buys CANNOT exceed the current cash balance.\n"
    ),
    expected_output="""
        A structured, multi-section response:
        
        ### Rebalancing Rationale
        [Detailed explanation based on metrics and risk profile]
        
        ### Recommended Transaction List
        [
          {"action": "SELL", "ticker": "TSLA", "quantity": 10, "reason": "High volatility, reduced target weight."},
          {"action": "BUY", "ticker": "SPY", "quantity": 50, "reason": "Increase low-cost, diversified exposure."},
          {"action": "HOLD", "ticker": "MSFT", "quantity": 100, "reason": "Weight is within target range."}
        ]
        
        ### Post-Transaction Summary
        - Estimated Transaction Cost: $X,XXX.XX
        - Remaining Cash Balance: $Y,YYY.YY
    """,
    agent=rebalance_agent
)