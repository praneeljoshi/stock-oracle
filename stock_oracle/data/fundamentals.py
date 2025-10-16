"""Functions for retrieving fundamental data for stocks."""
import yfinance as yf
import pandas as pd
import logging
from datetime import datetime

# Get logger for this module
logger = logging.getLogger('stock_oracle.data.fundamentals')

def get_fundamentals(ticker="NVDA"):
    """
    Get comprehensive fundamental data for a given stock ticker using yfinance.
    
    Args:
        ticker (str): Stock ticker symbol (e.g., 'AAPL', 'NVDA')
        
    Returns:
        dict: Dictionary containing fundamental data including valuation metrics,
              profitability metrics, growth metrics, and financial statements
    """
    try:
        logger.info(f"FUNCTION CALL: get_fundamentals(ticker={ticker})")
        
        # Create Ticker object
        stock = yf.Ticker(ticker)
        
        # Get stock info and financials
        info = stock.info
        
        # Get financial statements
        try:
            income_stmt = stock.income_stmt
        except:
            income_stmt = None
            
        try:
            balance_sheet = stock.balance_sheet
        except:
            balance_sheet = None
            
        try:
            cash_flow = stock.cashflow
        except:
            cash_flow = None
        
        # Get earnings data (this is deprecated, we'll get income data from income_stmt)
        # Instead of using earnings attribute, extract net income from income statement
        earnings_data = {}
        if income_stmt is not None and not income_stmt.empty:
            # Try to get Net Income row if available
            try:
                net_income_row = income_stmt.loc['Net Income']
                # Convert to dict with years as keys
                earnings_data = {str(col.year): float(val) for col, val in zip(net_income_row.index, net_income_row.values) if not pd.isna(val)}
            except:
                pass
        
        # Compile fundamentals dictionary
        fundamentals = {
            "ticker": ticker,
            "last_updated": datetime.now().strftime("%Y-%m-%d %H:%M"),
            
            # Valuation metrics
            "valuation": {
                "market_cap": info.get('marketCap'),
                "enterprise_value": info.get('enterpriseValue'),
                "trailing_pe": info.get('trailingPE'),
                "forward_pe": info.get('forwardPE'),
                "price_to_sales": info.get('priceToSalesTrailing12Months'),
                "price_to_book": info.get('priceToBook'),
                "enterprise_to_revenue": info.get('enterpriseToRevenue'),
                "enterprise_to_ebitda": info.get('enterpriseToEbitda'),
            },
            
            # Profitability metrics
            "profitability": {
                "profit_margins": info.get('profitMargins'),
                "operating_margins": info.get('operatingMargins'),
                "gross_margins": info.get('grossMargins'),
                "ebitda_margins": info.get('ebitdaMargins'),
                "return_on_assets": info.get('returnOnAssets'),
                "return_on_equity": info.get('returnOnEquity')
            },
            
            # Growth metrics
            "growth": {
                "revenue_growth": info.get('revenueGrowth'),
                "earnings_growth": info.get('earningsGrowth'),
                "earnings_quarterly_growth": info.get('earningsQuarterlyGrowth')
            },
            
            # Financial statements (most recent quarter/year)
            "financials": {
                "earnings_history": earnings_data,
                "revenue_ttm": info.get('totalRevenue'),
                "gross_profit_ttm": info.get('grossProfits'),
                "ebitda": info.get('ebitda'),
                "net_income_ttm": info.get('netIncomeToCommon'),
                "total_cash": info.get('totalCash'),
                "total_debt": info.get('totalDebt'),
                "debt_to_equity": info.get('debtToEquity'),
                "current_ratio": info.get('currentRatio'),
                "quick_ratio": info.get('quickRatio')
            },
            
            # Dividend information
            "dividends": {
                "dividend_yield": info.get('dividendYield'),
                "dividend_rate": info.get('dividendRate'),
                "payout_ratio": info.get('payoutRatio'),
            },
            
            # Additional information
            "additional": {
                "next_earnings_date": info.get('nextEarningsDate', ''),
                "ex_dividend_date": info.get('exDividendDate', ''),
                "beta": info.get('beta'),
                "52_week_high": info.get('fiftyTwoWeekHigh'),
                "52_week_low": info.get('fiftyTwoWeekLow')
            }
        }
        
        return fundamentals
        
    except Exception as e:
        logger.error(f"Error fetching fundamentals for {ticker}: {str(e)}")
        return {
            "ticker": ticker,
            "last_updated": datetime.now().strftime("%Y-%m-%d %H:%M"),
            "error": str(e)
        }