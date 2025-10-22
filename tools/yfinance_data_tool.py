from crewai.tools import tool
import yfinance as yf
import pandas as pd
import json
from datetime import datetime, timedelta
from typing import List

@tool("YFinance Historical Data Fetcher")
def fetch_stock_history(symbols: List[str], lookback_period_years: int = 5) -> str:
    """
    Fetches the last N years of historical adjusted close prices from Yahoo Finance
    for a given list of stock tickers."""

  
    end_date = datetime.now()
    start_date = end_date - timedelta(days=365.25 * lookback_period_years)

    data = yf.download(symbols, start=start_date, end=end_date)
    
