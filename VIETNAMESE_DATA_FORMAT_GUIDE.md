# Vietnamese Market Data Format Guide

This guide shows the **exact JSON structure** your Vietnamese market tools must return to work with Dexter.

## Overview

Dexter's agent doesn't care WHERE data comes from - it only cares about the **structure**. As long as your tool returns the correct format, everything works.

---

## 1. Income Statements (`get_income_statements`)

**Vietnamese Example: Vinamilk (VNM)**

```json
[
  {
    "ticker": "VNM",
    "report_period": "2024-09-30",
    "period": "quarterly",
    "currency": "VND",
    "revenue": 15234000000000,
    "cost_of_revenue": 9876000000000,
    "gross_profit": 5358000000000,
    "operating_expenses": 2100000000000,
    "operating_income": 3258000000000,
    "net_income": 2987000000000,
    "ebitda": 3500000000000,
    "eps_basic": 12500,
    "eps_diluted": 12450,
    "weighted_average_shares_outstanding": 238956800,
    "filing_date": "2024-10-28"
  },
  {
    "ticker": "VNM",
    "report_period": "2024-06-30",
    "period": "quarterly",
    "currency": "VND",
    "revenue": 14876000000000,
    "cost_of_revenue": 9543000000000,
    "gross_profit": 5333000000000,
    "operating_expenses": 2050000000000,
    "operating_income": 3283000000000,
    "net_income": 3012000000000,
    "ebitda": 3450000000000,
    "eps_basic": 12600,
    "eps_diluted": 12550,
    "weighted_average_shares_outstanding": 238956800,
    "filing_date": "2024-07-25"
  }
]
```

**Critical Fields:**
- `ticker`: Stock code (VNM, VIC, HPG, etc.)
- `report_period`: Date in YYYY-MM-DD format
- `period`: "quarterly" or "annual"
- `revenue`, `net_income`, `operating_income`: Key financial metrics
- All numeric values should be numbers (not strings)

---

## 2. Balance Sheets (`get_balance_sheets`)

**Vietnamese Example: Vingroup (VIC)**

```json
[
  {
    "ticker": "VIC",
    "report_period": "2024-09-30",
    "period": "quarterly",
    "currency": "VND",
    "total_assets": 456789000000000,
    "total_current_assets": 123456000000000,
    "cash_and_cash_equivalents": 45678000000000,
    "inventory": 23456000000000,
    "total_non_current_assets": 333333000000000,
    "property_plant_equipment_net": 234567000000000,
    "total_liabilities": 345678000000000,
    "total_current_liabilities": 98765000000000,
    "short_term_debt": 34567000000000,
    "total_non_current_liabilities": 246913000000000,
    "long_term_debt": 198765000000000,
    "total_equity": 111111000000000,
    "retained_earnings": 67890000000000,
    "filing_date": "2024-10-28"
  }
]
```

**Critical Fields:**
- `total_assets`, `total_liabilities`, `total_equity`: Must balance
- `cash_and_cash_equivalents`: For liquidity analysis
- `long_term_debt`, `short_term_debt`: For debt analysis

---

## 3. Cash Flow Statements (`get_cash_flow_statements`)

**Vietnamese Example: Hoa Phat Group (HPG)**

```json
[
  {
    "ticker": "HPG",
    "report_period": "2024-09-30",
    "period": "quarterly",
    "currency": "VND",
    "net_cash_from_operating_activities": 8765000000000,
    "net_cash_from_investing_activities": -3456000000000,
    "net_cash_from_financing_activities": -2345000000000,
    "net_change_in_cash": 2964000000000,
    "free_cash_flow": 5309000000000,
    "capital_expenditure": -3456000000000,
    "dividends_paid": -1200000000000,
    "filing_date": "2024-10-25"
  }
]
```

**Critical Fields:**
- Three cash flow categories: operating, investing, financing
- `free_cash_flow`: Operating cash flow - CapEx
- Negative numbers for outflows (use negative sign)

---

## 4. Stock Prices (`get_prices`)

**Vietnamese Example: Vietcombank (VCB)**

```json
[
  {
    "ticker": "VCB",
    "date": "2024-11-08",
    "open": 98500,
    "high": 99200,
    "low": 98100,
    "close": 98800,
    "volume": 1234567,
    "adjusted_close": 98800
  },
  {
    "ticker": "VCB",
    "date": "2024-11-07",
    "open": 98000,
    "high": 98700,
    "low": 97800,
    "close": 98500,
    "volume": 2345678,
    "adjusted_close": 98500
  }
]
```

**Critical Fields:**
- `date`: YYYY-MM-DD format
- OHLC prices: `open`, `high`, `low`, `close`
- `volume`: Trading volume
- Prices in VND (1000s) or base unit

---

## 5. Price Snapshot (`get_price_snapshot`)

**Vietnamese Example: FPT Corporation (FPT)**

```json
{
  "ticker": "FPT",
  "date": "2024-11-08",
  "open": 125400,
  "high": 126800,
  "low": 125000,
  "close": 126500,
  "volume": 987654,
  "previous_close": 125400,
  "change": 1100,
  "change_percent": 0.877,
  "market_cap": 150000000000000,
  "exchange": "HSX"
}
```

**Critical Fields:**
- Current trading data
- `market_cap`: Company market capitalization
- `exchange`: "HSX", "HNX", or "UPCOM"

---

## 6. Financial Metrics (`get_financial_metrics`)

**Vietnamese Example: Masan Group (MSN)**

```json
[
  {
    "ticker": "MSN",
    "report_period": "2024-09-30",
    "period": "ttm",
    "market_cap": 89000000000000,
    "pe_ratio": 15.6,
    "pb_ratio": 2.3,
    "ps_ratio": 1.2,
    "price_to_cash_flow": 12.4,
    "debt_to_equity": 1.45,
    "current_ratio": 1.8,
    "quick_ratio": 1.2,
    "roe": 14.5,
    "roa": 6.8,
    "gross_margin": 35.2,
    "operating_margin": 21.4,
    "net_margin": 13.6,
    "dividend_yield": 2.5,
    "earnings_per_share": 8500,
    "revenue_per_share": 62500,
    "book_value_per_share": 45000
  }
]
```

**Critical Fields:**
- Valuation ratios: `pe_ratio`, `pb_ratio`, `ps_ratio`
- Profitability: `roe`, `roa`, margins
- Liquidity: `current_ratio`, `quick_ratio`
- All percentages as decimals (15.6% = 15.6, not 0.156)

---

## 7. Financial Metrics Snapshot (`get_financial_metrics_snapshot`)

**Vietnamese Example: Mobile World (MWG)**

```json
{
  "ticker": "MWG",
  "date": "2024-11-08",
  "market_cap": 45000000000000,
  "pe_ratio": 8.9,
  "pb_ratio": 1.5,
  "ps_ratio": 0.35,
  "dividend_yield": 3.8,
  "debt_to_equity": 0.65,
  "roe": 18.5,
  "roa": 9.2,
  "current_ratio": 1.4,
  "enterprise_value": 52000000000000
}
```

**Critical Fields:**
- Most recent metrics snapshot
- Used for quick overview comparisons

---

## 8. News Articles (`get_news`)

**Vietnamese Example: Vinamilk (VNM)**

```json
[
  {
    "ticker": "VNM",
    "title": "Vinamilk công bố kết quả kinh doanh quý 3/2024",
    "published_at": "2024-10-28T14:30:00Z",
    "source": "VnExpress",
    "url": "https://vnexpress.net/vinamilk-q3-2024-123456",
    "summary": "Vinamilk đạt doanh thu 15.234 tỷ đồng trong quý 3/2024, tăng 5% so với cùng kỳ năm trước. Lợi nhuận sau thuế đạt 2.987 tỷ đồng.",
    "sentiment": "positive"
  },
  {
    "ticker": "VNM",
    "title": "Vinamilk mở rộng thị trường xuất khẩu sang ASEAN",
    "published_at": "2024-10-15T09:00:00Z",
    "source": "CafeF",
    "url": "https://cafef.vn/vinamilk-asean-789012",
    "summary": "Vinamilk ký kết hợp đồng xuất khẩu sản phẩm sữa sang 3 quốc gia ASEAN với giá trị 50 triệu USD.",
    "sentiment": "positive"
  }
]
```

**Critical Fields:**
- `title`, `summary`: Can be in Vietnamese
- `published_at`: ISO 8601 format
- `url`: Link to full article
- `sentiment`: Optional ("positive", "negative", "neutral")

---

## 9. Segmented Revenues (`get_segmented_revenues`)

**Vietnamese Example: Vingroup (VIC)**

```json
{
  "ticker": "VIC",
  "report_period": "2024-09-30",
  "period": "quarterly",
  "segments": [
    {
      "segment_name": "Bất động sản",
      "revenue": 45678000000000,
      "percentage": 45.2
    },
    {
      "segment_name": "Bán lẻ (VinMart)",
      "revenue": 32456000000000,
      "percentage": 32.1
    },
    {
      "segment_name": "Công nghiệp (VinFast)",
      "revenue": 22890000000000,
      "percentage": 22.7
    }
  ],
  "total_revenue": 101024000000000
}
```

**Critical Fields:**
- `segments`: Array of business segments
- `segment_name`: Can be in Vietnamese
- `revenue`, `percentage`: For each segment

---

## 10. Analyst Estimates (`get_analyst_estimates`)

**Vietnamese Example: FPT (FPT)**

```json
[
  {
    "ticker": "FPT",
    "fiscal_year": 2024,
    "period": "annual",
    "estimated_revenue_low": 58000000000000,
    "estimated_revenue_high": 62000000000000,
    "estimated_revenue_mean": 60000000000000,
    "estimated_eps_low": 7500,
    "estimated_eps_high": 8200,
    "estimated_eps_mean": 7850,
    "number_of_analysts": 12,
    "last_updated": "2024-11-01"
  }
]
```

**Critical Fields:**
- Consensus estimates: low, high, mean
- `number_of_analysts`: Analyst coverage count
- Revenue and EPS estimates

---

## Key Principles for Vietnamese Data

### 1. Currency
```json
"currency": "VND"  // Always specify
```

### 2. Large Numbers
Vietnamese stocks have HUGE numbers in VND. Use full numbers:
```json
"revenue": 15234000000000  // 15.234 trillion VND (good)
"revenue": 15.234          // WRONG
```

### 3. Dates
Always use ISO format:
```json
"report_period": "2024-09-30"  // Good
"report_period": "30/09/2024"  // Bad
```

### 4. Ticker Symbols
Use Vietnamese ticker codes:
```json
"ticker": "VNM"   // Vinamilk - Good
"ticker": "MILK"  // Bad
```

### 5. Exchange Codes
```json
"exchange": "HSX"     // Ho Chi Minh Stock Exchange
"exchange": "HNX"     // Hanoi Stock Exchange
"exchange": "UPCOM"   // Unlisted Public Company Market
```

### 6. Return Types
- **List tools**: Return `[]` array
- **Snapshot tools**: Return `{}` object
- **Segmented data**: Return `{}` with nested arrays

---

## Implementation Template

Here's a complete example tool for Vietnamese market:

```python
from langchain.tools import tool
from pydantic import BaseModel, Field
from typing import Literal
import requests

class VNIncomeStatementInput(BaseModel):
    ticker: str = Field(description="Vietnamese stock ticker (VNM, VIC, etc.)")
    period: Literal["annual", "quarterly", "ttm"] = Field(description="Period type")
    limit: int = Field(default=10, description="Number of statements")

@tool(args_schema=VNIncomeStatementInput)
def get_vn_income_statements(
    ticker: str,
    period: Literal["annual", "quarterly", "ttm"],
    limit: int = 10
) -> list:
    """Fetch Vietnamese company income statements from local database or API."""

    # Option 1: Call Vietnamese API
    response = requests.get(
        f"https://your-vn-api.com/income-statements",
        params={"symbol": ticker, "period": period, "limit": limit}
    )
    data = response.json()

    # Option 2: Read from CSV/database
    # import pandas as pd
    # df = pd.read_csv(f"data/vn_income/{ticker}_{period}.csv")
    # data = df.head(limit).to_dict(orient='records')

    # Option 3: Transform from Vietnamese API format to Dexter format
    transformed_data = []
    for item in data:
        transformed_data.append({
            "ticker": ticker,
            "report_period": item["ngay_bao_cao"],  # Transform field names
            "period": period,
            "currency": "VND",
            "revenue": item["doanh_thu"],
            "net_income": item["loi_nhuan_sau_thue"],
            "gross_profit": item["loi_nhuan_gop"],
            # ... map all required fields
        })

    return transformed_data
```

---

## Testing Your Tool

Use this simple test to verify your data format:

```python
# Test your tool returns correct format
result = get_vn_income_statements("VNM", "quarterly", 4)

# Check it's a list
assert isinstance(result, list)

# Check required fields exist
assert "ticker" in result[0]
assert "report_period" in result[0]
assert "revenue" in result[0]
assert "net_income" in result[0]

# Check types
assert isinstance(result[0]["revenue"], (int, float))
assert isinstance(result[0]["report_period"], str)

print("✓ Data format is correct!")
```

---

## Summary Checklist

When creating Vietnamese tools, ensure:

- ✅ Return the same JSON structure as shown above
- ✅ Use Vietnamese ticker symbols (VNM, VIC, FPT, etc.)
- ✅ Include `"currency": "VND"` field
- ✅ Use ISO date format (YYYY-MM-DD)
- ✅ Return numbers as numeric types (not strings)
- ✅ Handle Vietnamese text in news/segments (UTF-8)
- ✅ Specify exchange ("HSX", "HNX", "UPCOM")
- ✅ Return empty list `[]` when no data (not error)

The agent doesn't care if you fetch from:
- Vietnamese financial APIs (VNDirect, SSI, TCBS)
- Local CSV/Excel files
- PostgreSQL/MySQL database
- Web scraping (Vietstock, CafeF)

As long as you return the correct JSON structure! 🎯
