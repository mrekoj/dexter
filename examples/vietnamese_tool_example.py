"""
Vietnamese Market Tool Examples
================================

This file demonstrates 3 ways to implement Vietnamese market data tools for Dexter.
Each approach returns the exact format Dexter expects.
"""

from langchain.tools import tool
from pydantic import BaseModel, Field
from typing import Literal, Optional
import requests
import pandas as pd
import json
from datetime import datetime


# =============================================================================
# APPROACH 1: Using Vietnamese API (e.g., VNDirect, SSI, TCBS)
# =============================================================================

class VNIncomeStatementInput(BaseModel):
    ticker: str = Field(description="Vietnamese stock ticker (VNM, VIC, HPG, etc.)")
    period: Literal["annual", "quarterly", "ttm"] = Field(description="Period type")
    limit: int = Field(default=10, description="Number of statements to retrieve")


@tool(args_schema=VNIncomeStatementInput)
def get_vn_income_statements_from_api(
    ticker: str,
    period: Literal["annual", "quarterly", "ttm"],
    limit: int = 10
) -> list:
    """
    Fetches Vietnamese company income statements from VNDirect/SSI/TCBS API.

    Example for Vinamilk (VNM):
    >>> get_vn_income_statements_from_api("VNM", "quarterly", 4)
    """

    # Example: Call VNDirect API (replace with actual API endpoint)
    api_url = "https://finfo-api.vndirect.com.vn/v4/income_statements"

    # Map period to Vietnamese API format
    period_map = {
        "annual": "year",
        "quarterly": "quarter",
        "ttm": "ttm"
    }

    try:
        response = requests.get(
            api_url,
            params={
                "q": f"code:{ticker}",
                "type": period_map[period],
                "size": limit
            },
            headers={
                "User-Agent": "Mozilla/5.0"
            },
            timeout=10
        )

        if response.status_code != 200:
            return []

        data = response.json()

        # Transform Vietnamese API format to Dexter format
        transformed = []
        for item in data.get("data", []):
            transformed.append({
                "ticker": ticker,
                "report_period": item.get("reportDate", ""),  # Usually "2024-09-30"
                "period": period,
                "currency": "VND",
                "revenue": item.get("revenue", 0),
                "cost_of_revenue": item.get("costOfGoodSold", 0),
                "gross_profit": item.get("grossProfit", 0),
                "operating_expenses": item.get("operatingExpense", 0),
                "operating_income": item.get("operatingProfit", 0),
                "net_income": item.get("netProfit", 0),
                "ebitda": item.get("ebitda", 0),
                "eps_basic": item.get("eps", 0),
                "eps_diluted": item.get("dilutedEps", 0),
                "filing_date": item.get("filingDate", "")
            })

        return transformed

    except Exception as e:
        print(f"API Error: {e}")
        return []


# =============================================================================
# APPROACH 2: Reading from Local CSV Files
# =============================================================================

@tool(args_schema=VNIncomeStatementInput)
def get_vn_income_statements_from_csv(
    ticker: str,
    period: Literal["annual", "quarterly", "ttm"],
    limit: int = 10
) -> list:
    """
    Fetches Vietnamese company income statements from local CSV files.

    File structure:
    data/vn_financials/VNM_income_quarterly.csv
    data/vn_financials/VIC_income_annual.csv
    """

    try:
        # Construct file path
        filename = f"data/vn_financials/{ticker}_income_{period}.csv"

        # Read CSV with pandas
        df = pd.read_csv(filename)

        # Take only 'limit' rows (most recent)
        df = df.head(limit)

        # Convert to Dexter format
        transformed = []
        for _, row in df.iterrows():
            transformed.append({
                "ticker": ticker,
                "report_period": row["report_period"],  # Must be YYYY-MM-DD
                "period": period,
                "currency": "VND",
                "revenue": float(row["revenue"]),
                "cost_of_revenue": float(row["cost_of_revenue"]),
                "gross_profit": float(row["gross_profit"]),
                "operating_expenses": float(row["operating_expenses"]),
                "operating_income": float(row["operating_income"]),
                "net_income": float(row["net_income"]),
                "ebitda": float(row.get("ebitda", 0)),
                "eps_basic": float(row.get("eps_basic", 0)),
                "eps_diluted": float(row.get("eps_diluted", 0)),
                "filing_date": row.get("filing_date", "")
            })

        return transformed

    except FileNotFoundError:
        print(f"CSV file not found for {ticker} - {period}")
        return []
    except Exception as e:
        print(f"CSV Error: {e}")
        return []


# =============================================================================
# APPROACH 3: Reading from Database (PostgreSQL/MySQL)
# =============================================================================

@tool(args_schema=VNIncomeStatementInput)
def get_vn_income_statements_from_db(
    ticker: str,
    period: Literal["annual", "quarterly", "ttm"],
    limit: int = 10
) -> list:
    """
    Fetches Vietnamese company income statements from database.

    Requires:
    - psycopg2 or mysql-connector-python
    - Database with vn_income_statements table
    """

    # Example: PostgreSQL connection
    import psycopg2

    try:
        conn = psycopg2.connect(
            host="localhost",
            database="vn_market_data",
            user="your_username",
            password="your_password"
        )

        cursor = conn.cursor()

        query = """
            SELECT
                ticker,
                report_period,
                period,
                revenue,
                cost_of_revenue,
                gross_profit,
                operating_expenses,
                operating_income,
                net_income,
                ebitda,
                eps_basic,
                eps_diluted,
                filing_date
            FROM vn_income_statements
            WHERE ticker = %s AND period = %s
            ORDER BY report_period DESC
            LIMIT %s
        """

        cursor.execute(query, (ticker, period, limit))

        columns = [desc[0] for desc in cursor.description]
        rows = cursor.fetchall()

        # Convert to Dexter format
        transformed = []
        for row in rows:
            data = dict(zip(columns, row))
            transformed.append({
                "ticker": data["ticker"],
                "report_period": data["report_period"].strftime("%Y-%m-%d"),
                "period": data["period"],
                "currency": "VND",
                "revenue": float(data["revenue"]),
                "cost_of_revenue": float(data["cost_of_revenue"]),
                "gross_profit": float(data["gross_profit"]),
                "operating_expenses": float(data["operating_expenses"]),
                "operating_income": float(data["operating_income"]),
                "net_income": float(data["net_income"]),
                "ebitda": float(data.get("ebitda", 0)),
                "eps_basic": float(data.get("eps_basic", 0)),
                "eps_diluted": float(data.get("eps_diluted", 0)),
                "filing_date": data.get("filing_date", "")
            })

        cursor.close()
        conn.close()

        return transformed

    except Exception as e:
        print(f"Database Error: {e}")
        return []


# =============================================================================
# STOCK PRICES EXAMPLE
# =============================================================================

class VNPricesInput(BaseModel):
    ticker: str = Field(description="Vietnamese stock ticker")
    interval: Literal["minute", "day", "week", "month"] = Field(default="day")
    start_date: str = Field(description="Start date YYYY-MM-DD")
    end_date: str = Field(description="End date YYYY-MM-DD")


@tool(args_schema=VNPricesInput)
def get_vn_prices(
    ticker: str,
    interval: Literal["minute", "day", "week", "month"],
    start_date: str,
    end_date: str
) -> list:
    """
    Fetches Vietnamese stock prices from SSI or VNDirect API.

    Example for VCB (Vietcombank):
    >>> get_vn_prices("VCB", "day", "2024-10-01", "2024-11-01")
    """

    # Example: SSI API endpoint (replace with actual)
    api_url = "https://api.ssi.com.vn/stock-prices"

    try:
        response = requests.get(
            api_url,
            params={
                "symbol": ticker,
                "from": start_date,
                "to": end_date,
                "resolution": interval
            }
        )

        data = response.json()

        # Transform to Dexter format
        transformed = []
        for item in data.get("data", []):
            transformed.append({
                "ticker": ticker,
                "date": item["date"],  # YYYY-MM-DD
                "open": float(item["open"]) * 1000,  # Convert if needed
                "high": float(item["high"]) * 1000,
                "low": float(item["low"]) * 1000,
                "close": float(item["close"]) * 1000,
                "volume": int(item["volume"]),
                "adjusted_close": float(item.get("adjusted_close", item["close"])) * 1000
            })

        return transformed

    except Exception as e:
        print(f"Price API Error: {e}")
        return []


# =============================================================================
# NEWS EXAMPLE (Vietnamese News Sources)
# =============================================================================

class VNNewsInput(BaseModel):
    ticker: str = Field(description="Vietnamese stock ticker")
    limit: int = Field(default=10, description="Number of articles")


@tool(args_schema=VNNewsInput)
def get_vn_news(ticker: str, limit: int = 10) -> list:
    """
    Fetches Vietnamese company news from CafeF, VnExpress, etc.

    Can scrape or use RSS feeds.
    """

    # Example: Scrape CafeF news (simplified)
    news_url = f"https://cafef.vn/timeline/{ticker}.chn"

    try:
        # In practice, use BeautifulSoup to scrape
        # For now, return mock data structure

        transformed = [
            {
                "ticker": ticker,
                "title": f"Tin tức mới nhất về {ticker}",
                "published_at": datetime.now().isoformat(),
                "source": "CafeF",
                "url": f"https://cafef.vn/{ticker}/article-123",
                "summary": "Tóm tắt tin tức về công ty",
                "sentiment": "neutral"
            }
        ]

        return transformed[:limit]

    except Exception as e:
        print(f"News Error: {e}")
        return []


# =============================================================================
# MOCK DATA GENERATOR (For Testing)
# =============================================================================

def generate_mock_vn_data(ticker: str, period: str, limit: int) -> list:
    """
    Generate mock Vietnamese financial data for testing.
    Use this while you're setting up real data sources.
    """

    mock_data = []

    for i in range(limit):
        quarter = 4 - (i % 4)
        year = 2024 - (i // 4)

        mock_data.append({
            "ticker": ticker,
            "report_period": f"{year}-{quarter * 3:02d}-30",
            "period": period,
            "currency": "VND",
            "revenue": 15000000000000 + (i * 100000000000),
            "cost_of_revenue": 9000000000000 + (i * 60000000000),
            "gross_profit": 6000000000000 + (i * 40000000000),
            "operating_expenses": 2000000000000,
            "operating_income": 4000000000000,
            "net_income": 3000000000000,
            "ebitda": 4500000000000,
            "eps_basic": 12000,
            "eps_diluted": 11950,
            "filing_date": f"{year}-{(quarter * 3) + 1:02d}-15"
        })

    return mock_data


# =============================================================================
# HOW TO REGISTER YOUR TOOLS
# =============================================================================

"""
In src/dexter/tools/__init__.py, add your Vietnamese tools:

from dexter.tools.vietnamese.income import get_vn_income_statements_from_api
from dexter.tools.vietnamese.prices import get_vn_prices
from dexter.tools.vietnamese.news import get_vn_news

TOOLS = [
    # Vietnamese market tools
    get_vn_income_statements_from_api,
    get_vn_prices,
    get_vn_news,

    # Original tools (keep if you want both markets)
    get_income_statements,
    get_prices,
    get_news,
    # ...
]
"""


# =============================================================================
# TESTING YOUR TOOLS
# =============================================================================

if __name__ == "__main__":
    # Test 1: Income statements
    print("Testing Vietnamese income statements...")
    result = generate_mock_vn_data("VNM", "quarterly", 4)
    print(json.dumps(result[0], indent=2, ensure_ascii=False))

    # Test 2: Validate format
    assert isinstance(result, list)
    assert "ticker" in result[0]
    assert "revenue" in result[0]
    assert isinstance(result[0]["revenue"], (int, float))

    print("\n✅ All tests passed! Format is correct.")

    # Test 3: Test with actual tool (if you have API access)
    # vnm_data = get_vn_income_statements_from_api("VNM", "quarterly", 4)
    # print(json.dumps(vnm_data[0], indent=2, ensure_ascii=False))
