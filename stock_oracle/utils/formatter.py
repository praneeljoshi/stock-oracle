"""Functions for formatting data into readable formats."""
import os
from datetime import datetime
import logging
import pandas as pd
from ..config import CONTEXT_DIR

# Get logger for this module
logger = logging.getLogger('stock_oracle.utils.formatter')

def format_context(stock_data, fundamental_data, news_data, ticker="NVDA"):
    """Format stock data to markdown and save to a file in context directory with today's date"""
    try:
        logger.info(f"FUNCTION CALL: format_context(ticker={ticker})")
        
        # Ensure context directory exists
        if not os.path.exists(CONTEXT_DIR):
            os.makedirs(CONTEXT_DIR)
            logger.info(f"Created directory: {CONTEXT_DIR}")
        
        # Generate filename with today's date
        today = datetime.now().strftime("%Y-%m-%d")
        filename = f"{CONTEXT_DIR}/{ticker.lower()}_news_{today}.md"
        
        # Create a data object similar to what the original code expected
        data = {
            "stock_data": stock_data,
            "fundamental_data": fundamental_data,
            "news_data": news_data,
            "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M")
        }
        
        logger.info(f"Building markdown content for {ticker}")
        
        # Add stock data to markdown
        markdown_content = f"# {ticker} News Report - {today}\n\n"
        
        # Add timestamp
        markdown_content += f"*Generated on: {data.get('timestamp', today)}*\n\n"
        
        # Add stock price summary if available
        if "last_price" in stock_data and "technical_indicators" in stock_data:
            markdown_content += "## Stock Overview\n\n"
            markdown_content += f"**Current Price:** ${stock_data['last_price']:.2f}  \n"
            
            # Add technical indicators
            tech_indicators = stock_data.get('technical_indicators', {})
            if tech_indicators.get('rsi') is not None:
                markdown_content += f"**RSI:** {tech_indicators['rsi']:.2f}  \n"
            if tech_indicators.get('ma20') is not None:
                markdown_content += f"**20-Day MA:** ${tech_indicators['ma20']:.2f}  \n"
            if tech_indicators.get('ma50') is not None:
                markdown_content += f"**50-Day MA:** ${tech_indicators['ma50']:.2f}  \n"
            if tech_indicators.get('ma200') is not None:
                markdown_content += f"**200-Day MA:** ${tech_indicators['ma200']:.2f}  \n"
            if tech_indicators.get('macd') is not None:
                markdown_content += f"**MACD:** {tech_indicators['macd']:.4f}  \n"
            if tech_indicators.get('macd_signal') is not None:
                markdown_content += f"**MACD Signal:** {tech_indicators['macd_signal']:.4f}  \n"
            if tech_indicators.get('macd_hist') is not None:
                markdown_content += f"**MACD Histogram:** {tech_indicators['macd_hist']:.4f}  \n"
            
            # Add 52-week high/low to Stock Overview section
            additional = fundamental_data.get("additional", {})
            if additional.get("52_week_high"):
                markdown_content += f"**52-Week High:** ${additional['52_week_high']:.2f}  \n"
            if additional.get("52_week_low"):
                markdown_content += f"**52-Week Low:** ${additional['52_week_low']:.2f}  \n"
            
            markdown_content += "\n---\n\n"
            
            # Add historical indicators section showing the last 30 days
            if 'historical_indicators' in stock_data and stock_data['historical_indicators']:
                markdown_content += "## Historical Technical Indicators (Last 30 Trading Days)\n\n"
                
                # Create a table header
                markdown_content += "| Date | Close | RSI | MA20 | MA50 | MA200 | MACD | MACD Signal | MACD Hist |\n"
                markdown_content += "|------|-------|-----|------|------|-------|------|------------|----------|\n"
                
                # Add each day's data
                for day in stock_data['historical_indicators']:
                    markdown_content += f"| {day['date']} | ${day['close']:.2f} | {day['rsi']:.2f} | "
                    
                    # Handle MA20 - properly handle None values
                    if day['ma20'] is not None:
                        markdown_content += f"${day['ma20']:.2f} | "
                    else:
                        markdown_content += "N/A | "
                    
                    # Handle MA50
                    if day['ma50'] is not None:
                        markdown_content += f"${day['ma50']:.2f} | "
                    else:
                        markdown_content += "N/A | "
                    
                    # Handle MA200
                    if day['ma200'] is not None:
                        markdown_content += f"${day['ma200']:.2f} | "
                    else:
                        markdown_content += "N/A | "
                    
                    # Handle MACD
                    if day['macd'] is not None:
                        markdown_content += f"{day['macd']:.4f} | "
                    else:
                        markdown_content += "N/A | "
                    
                    # Handle MACD Signal
                    if day['macd_signal'] is not None:
                        markdown_content += f"{day['macd_signal']:.4f} | "
                    else:
                        markdown_content += "N/A | "
                    
                    # Handle MACD Histogram
                    if day['macd_hist'] is not None:
                        markdown_content += f"{day['macd_hist']:.4f} |\n"
                    else:
                        markdown_content += "N/A |\n"
                
                markdown_content += "\n---\n\n"
        
        # Add fundamental data section if available
        if fundamental_data and not "error" in fundamental_data:
            markdown_content += "## Fundamental Data\n\n"
            
            # Valuation metrics
            markdown_content += "### Valuation Metrics\n\n"
            valuation = fundamental_data.get("valuation", {})
            if valuation.get("market_cap"):
                markdown_content += f"**Market Cap:** ${valuation['market_cap']:,.0f}  \n"
            if valuation.get("enterprise_value"):
                markdown_content += f"**Enterprise Value:** ${valuation['enterprise_value']:,.0f}  \n"
            if valuation.get("trailing_pe"):
                markdown_content += f"**Trailing P/E:** {valuation['trailing_pe']:.2f}  \n"
            if valuation.get("forward_pe"):
                markdown_content += f"**Forward P/E:** {valuation['forward_pe']:.2f}  \n"
            if valuation.get("price_to_book"):
                markdown_content += f"**Price/Book:** {valuation['price_to_book']:.2f}  \n"
            
            # Profitability metrics
            markdown_content += "\n### Profitability Metrics\n\n"
            profitability = fundamental_data.get("profitability", {})
            if profitability.get("profit_margins"):
                markdown_content += f"**Profit Margin:** {profitability['profit_margins']*100:.2f}%  \n"
            if profitability.get("operating_margins"):
                markdown_content += f"**Operating Margin:** {profitability['operating_margins']*100:.2f}%  \n"
            if profitability.get("gross_margins"):
                markdown_content += f"**Gross Margin:** {profitability['gross_margins']*100:.2f}%  \n"
            if profitability.get("return_on_equity"):
                markdown_content += f"**Return on Equity:** {profitability['return_on_equity']*100:.2f}%  \n"
            
            # Growth metrics
            markdown_content += "\n### Growth Metrics\n\n"
            growth = fundamental_data.get("growth", {})
            if growth.get("revenue_growth"):
                markdown_content += f"**Revenue Growth:** {growth['revenue_growth']*100:.2f}%  \n"
            if growth.get("earnings_growth"):
                markdown_content += f"**Earnings Growth:** {growth['earnings_growth']*100:.2f}%  \n"
            
            # Financial highlights
            markdown_content += "\n### Financial Highlights\n\n"
            financials = fundamental_data.get("financials", {})
            if financials.get("revenue_ttm"):
                markdown_content += f"**Revenue (TTM):** ${financials['revenue_ttm']:,.0f}  \n"
            if financials.get("net_income_ttm"):
                markdown_content += f"**Net Income (TTM):** ${financials['net_income_ttm']:,.0f}  \n"
            if financials.get("total_cash"):
                markdown_content += f"**Total Cash:** ${financials['total_cash']:,.0f}  \n"
            if financials.get("total_debt"):
                markdown_content += f"**Total Debt:** ${financials['total_debt']:,.0f}  \n"
            if financials.get("debt_to_equity"):
                markdown_content += f"**Debt/Equity:** {financials['debt_to_equity']:.2f}  \n"
            
            # Dividend information if applicable
            dividends = fundamental_data.get("dividends", {})
            if dividends.get("dividend_yield") or dividends.get("dividend_rate"):
                markdown_content += "\n### Dividend Information\n\n"
                if dividends.get("dividend_yield"):
                    markdown_content += f"**Dividend Yield:** {dividends['dividend_yield']*100:.2f}%  \n"
                if dividends.get("dividend_rate"):
                    markdown_content += f"**Dividend Rate:** ${dividends['dividend_rate']:.2f}  \n"
                if dividends.get("payout_ratio"):
                    markdown_content += f"**Payout Ratio:** {dividends['payout_ratio']*100:.2f}%  \n"
            
            # Additional metrics
            markdown_content += "\n### Additional Information\n\n"
            additional = fundamental_data.get("additional", {})
            if additional.get("beta"):
                markdown_content += f"**Beta:** {additional['beta']:.2f}  \n"
            # Remove 52-week high/low from Additional Information section since they're now in Stock Overview
            if additional.get("next_earnings_date"):
                markdown_content += f"**Next Earnings Date:** {additional['next_earnings_date']}  \n"
            
            markdown_content += "\n---\n\n"
        
        # Add news section header
        markdown_content += "# Recent News\n\n"
        
        # Process each news category
        for category, articles in news_data.items():
            # Format category name for better readability
            category_name = category.replace('_', ' ').title()
            markdown_content += f"## {category_name}\n\n"
            
            # Add each article in the category
            for article in articles:
                source_name = article.get('source', {}).get('name', 'Unknown Source')
                title = article.get('title', 'No Title')
                url = article.get('url', '#')
                description = article.get('description', 'No description available')
                content = article.get('content', '')
                author = article.get('author', '')
                published_at = article.get('publishedAt', '')
                image_url = article.get('urlToImage', '')
                
                # Format the date if available
                if published_at:
                    try:
                        # Convert to datetime and format
                        published_date = datetime.fromisoformat(published_at.replace('Z', '+00:00'))
                        published_at = published_date.strftime("%Y-%m-%d %H:%M")
                    except:
                        # If date conversion fails, use the original string
                        pass
                
                # Add article to markdown
                markdown_content += f"### [{title}]({url})\n"
                
                # Add metadata
                markdown_content += f"**Source:** {source_name}  \n"
                if author:
                    markdown_content += f"**Author:** {author}  \n"
                if published_at:
                    markdown_content += f"**Published:** {published_at}  \n"
                
                markdown_content += "\n"
                
                # Add image if available
                if image_url:
                    markdown_content += f"![{title}]({image_url})  \n\n"
                
                # Add description and content
                markdown_content += f"**Summary:** {description}\n\n"
                
                # Use full content if available (from newspaper extraction)
                if article.get('full_content'):
                    full_content = article.get('full_content', '')
                    
                    # Format content for readability
                    # Split paragraphs properly
                    paragraphs = full_content.split('\n')
                    formatted_content = '\n\n'.join([p.strip() for p in paragraphs if p.strip()])
                    
                    markdown_content += f"**Article Content:**\n\n{formatted_content}\n\n"
                    
                # Clean up content if only the API content is available (remove truncation marks and format)
                elif content:
                    # Extract content up to truncation marker
                    content_parts = content.split('[+')
                    clean_content = content_parts[0].strip()
                    
                    # Add paragraph breaks for readability
                    clean_content = clean_content.replace('\r\n', '\n\n')
                    
                    markdown_content += f"**Content Preview:**\n\n{clean_content}\n\n"
                
                # Add a "Read more" link
                markdown_content += f"[Read full article at {source_name}]({url})\n\n"
                markdown_content += "---\n\n"
        
        # Write to file
        with open(filename, 'w') as f:
            f.write(markdown_content)
        
        logger.info(f"Data formatted and saved to {filename}")
        return filename
    
    except Exception as e:
        logger.error(f"Error formatting context: {str(e)}")
        return f"Error formatting context: {str(e)}"