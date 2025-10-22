from dotenv import load_dotenv
import os
from crewai import LLM

# Load environment variables
load_dotenv()
USER_HOLDINGS_CSV_PATH = os.getenv("USER_HOLDINGS_CSV_PATH")
USER_INFO_CSV_PATH = os.getenv("USER_INFO_CSV_PATH")
GROQ_API_KEY = os.getenv("GROQ_API_KEY")

llm_model = LLM(
    model="groq/llama-3.1-8b-instant",
    temperature=0.3,
    max_completion_tokens=512,
    top_p=0.9
)