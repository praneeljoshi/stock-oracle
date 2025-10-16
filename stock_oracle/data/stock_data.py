"""Functions for retrieving stock price data and technical indicators."""
import yfinance as yf
import pandas as pd
import numpy as np
import logging
from datetime import datetime

# Get logger for this module
logger = logging.getLogger('stock_oracle.data.stock')

def get_yfinance_data(ticker="NVDA", period="1y", interval="1d"):
    """Get comprehensive stock data including price history, technical indicators, and news"""
    try:
        logger.info(f"FUNCTION CALL: get_yfinance_data(ticker={ticker}, period={period}, interval={interval})")
        
        # Get ticker data
        stock = yf.Ticker(ticker)
        hist = stock.history(period=period, interval=interval)
        
        if hist.empty:
            logger.warning(f"No historical data available for {ticker}")
            return {
                "ticker": ticker,
                "last_updated": datetime.now().strftime("%Y-%m-%d %H:%M"),
                "error": "No historical data available"
            }
        
        # Calculate moving averages
        hist['MA20'] = hist['Close'].rolling(window=20).mean()
        hist['MA50'] = hist['Close'].rolling(window=50).mean()
        hist['MA200'] = hist['Close'].rolling(window=200).mean()
        
        # Calculate MACD
        hist['EMA12'] = hist['Close'].ewm(span=12, adjust=False).mean()
        hist['EMA26'] = hist['Close'].ewm(span=26, adjust=False).mean()
        hist['MACD'] = hist['EMA12'] - hist['EMA26']
        hist['MACD_Signal'] = hist['MACD'].ewm(span=9, adjust=False).mean()
        hist['MACD_Hist'] = hist['MACD'] - hist['MACD_Signal']
        
        # Calculate RSI using Wilder's smoothing method
        delta = hist['Close'].diff()
        gain = delta.where(delta > 0, 0)
        loss = -delta.where(delta < 0, 0)
        
        # First 14-day averages using SMA
        first_avg_gain = gain.rolling(window=14).mean().iloc[13]
        first_avg_loss = loss.rolling(window=14).mean().iloc[13]
        
        # Initialize the arrays for EMA calculation
        avg_gain = pd.Series(index=hist.index, dtype=float)
        avg_loss = pd.Series(index=hist.index, dtype=float)
        avg_gain.iloc[13] = first_avg_gain
        avg_loss.iloc[13] = first_avg_loss
        
        # Use Wilder's smoothing for subsequent values
        for i in range(14, len(gain)):
            avg_gain.iloc[i] = (avg_gain.iloc[i-1] * 13 + gain.iloc[i]) / 14
            avg_loss.iloc[i] = (avg_loss.iloc[i-1] * 13 + loss.iloc[i]) / 14
        
        # Calculate RSI
        rs = np.where(avg_loss != 0, avg_gain / avg_loss, 100)
        hist['RSI'] = 100 - (100 / (1 + rs))
        
        # Get recent news
        news = stock.news
        
        # Format news for readability
        formatted_news = []
        for article in news[:5]:  # Limit to 5 most recent articles
            formatted_news.append({
                "publisher": article.get('publisher', 'Unknown'),
                "title": article.get('title', 'No title'),
                "link": article.get('link', '')
            })
        
        # Get the last 30 trading days of technical indicators
        last_30_days = hist.tail(30).copy()
        
        # Format the historical technical indicators
        historical_indicators = []
        for date, row in last_30_days.iterrows():
            historical_indicators.append({
                "date": date.strftime("%Y-%m-%d"),
                "close": float(row['Close']) if not pd.isna(row['Close']) else None,
                "ma20": float(row['MA20']) if not pd.isna(row['MA20']) else None,
                "ma50": float(row['MA50']) if not pd.isna(row['MA50']) else None,
                "ma200": float(row['MA200']) if not pd.isna(row['MA200']) else None,
                "rsi": float(row['RSI']) if not pd.isna(row['RSI']) else None,
                "macd": float(row['MACD']) if not pd.isna(row['MACD']) else None,
                "macd_signal": float(row['MACD_Signal']) if not pd.isna(row['MACD_Signal']) else None,
                "macd_hist": float(row['MACD_Hist']) if not pd.isna(row['MACD_Hist']) else None
            })
        
        return {
            "ticker": ticker,
            "last_updated": datetime.now().strftime("%Y-%m-%d %H:%M"),
            "last_price": float(hist['Close'].iloc[-1]),
            "technical_indicators": {
                "ma20": float(hist['MA20'].iloc[-1]) if not pd.isna(hist['MA20'].iloc[-1]) else None,
                "ma50": float(hist['MA50'].iloc[-1]) if not pd.isna(hist['MA50'].iloc[-1]) else None,
                "ma200": float(hist['MA200'].iloc[-1]) if not pd.isna(hist['MA200'].iloc[-1]) else None,
                "rsi": float(hist['RSI'].iloc[-1]) if not pd.isna(hist['RSI'].iloc[-1]) else None,
                "macd": float(hist['MACD'].iloc[-1]) if not pd.isna(hist['MACD'].iloc[-1]) else None,
                "macd_signal": float(hist['MACD_Signal'].iloc[-1]) if not pd.isna(hist['MACD_Signal'].iloc[-1]) else None,
                "macd_hist": float(hist['MACD_Hist'].iloc[-1]) if not pd.isna(hist['MACD_Hist'].iloc[-1]) else None
            },
            "historical_indicators": historical_indicators,
            "price_history": hist.tail().to_dict('records'),
            "news": formatted_news
        }
    except Exception as e:
        logger.error(f"Error fetching data for {ticker}: {str(e)}")
        return {
            "ticker": ticker,
            "last_updated": datetime.now().strftime("%Y-%m-%d %H:%M"),
            "error": str(e)
        }