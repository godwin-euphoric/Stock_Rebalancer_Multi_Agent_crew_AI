from crewai import Task
from agents.summary_agent import summary_agent 

summarize_task = Task(
    description=(
        "Generate a final, client-ready Portfolio Rebalancing Report. "
        "The report must clearly integrate and explain the following three components:\n\n"
        
        "1. **Core Recommendation (The Plan):** The specific Buy/Sell/Hold actions from the Rebalancing Agent: \n"
        "2. **Strategic Rationale:** The key financial metrics (e.g., high volatility) and the User's Risk Profile  that drove the recommendations:\n"
        "3. **Plan Evaluation:** The result of the quality check, including the Evaluation Score and Feedback: \n\n"
        
        "**Report Structure Requirements:**\n"
        "A. Start with a clear section on the **Overall Strategy**.\n"
        "B. Clearly state the **Evaluation Status** (PASS/FAIL) and the score.\n"
        "C. Provide a bulleted or numbered list of the *key* transactions with plain-language justifications."
    ),
   
    expected_output="""
        A professional, multi-paragraph report formatted for easy reading. The report must include
        a high-level strategy overview, a summary of the recommended actions with justifications, 
        and a final validation statement referencing the evaluation score.
    """,
     agent=summary_agent
)

