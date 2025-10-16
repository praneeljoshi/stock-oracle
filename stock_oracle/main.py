"""Main script for the Stock Oracle application."""
import logging
from datetime import datetime
import os
import glob
from openai import OpenAI

from .config import API_KEYS, DEFAULT_TICKER, CONTEXT_DIR
from .data.stock_data import get_yfinance_data
from .data.fundamentals import get_fundamentals
from .data.news import get_stock_news
from .utils.formatter import format_context
from .analysis.report import generate_report
from .analysis.verdict import generate_verdict
from .analysis.pipeline import run_analysis_pipeline
from .utils.file_management import (
    get_context_file, get_report_file, get_verdict_file, 
    ensure_directory_exists, generate_timestamp
)

# Get logger for this module
logger = logging.getLogger('stock_oracle.main')

def fetch_data(ticker=DEFAULT_TICKER):
    """Fetch comprehensive data about a stock including stock data and news"""
    try:
        logger.info(f"FUNCTION CALL: fetch_data(ticker={ticker})")
        
        # Fetch stock data
        logger.info(f"Fetching stock data for {ticker}...")
        stock_data = get_yfinance_data(ticker=ticker)
        
        # Fetch fundamental data
        logger.info(f"Fetching fundamental data for {ticker}...")
        fundamental_data = get_fundamentals(ticker=ticker)
        
        # Fetch news - Note: get_nvidia_news() is specific to NVIDIA
        logger.info(f"Fetching news data for {ticker}...")
        news_data = get_stock_news(ticker=ticker)
        
        return {
            "stock_data": stock_data,
            "fundamental_data": fundamental_data,
            "news_data": news_data,
            "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M")
        }
    except Exception as e:
        logger.error(f"Error in fetch_data: {str(e)}")
        return {
            "error": str(e),
            "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M")
        }

def run(ticker=DEFAULT_TICKER, generate_full_report=True, analysis_only=False):
    """Run the full data pipeline and generate report if requested"""
    try:
        logger.info(f"FUNCTION CALL: run(ticker={ticker}, generate_full_report={generate_full_report}, analysis_only={analysis_only})")
        
        # Fetch data
        data = fetch_data(ticker=ticker)
        
        # Check for errors
        if "error" in data:
            logger.error(f"Error fetching data: {data['error']}")
            return f"Error: {data['error']}"
        
        # Format and save to markdown
        logger.info("Formatting data to markdown...")
        markdown_file = format_context(
            data["stock_data"], 
            data["fundamental_data"], 
            data["news_data"], 
            ticker=ticker
        )
        
        # Generate full report and verdict if requested and OpenRouter API key is valid
        if generate_full_report and API_KEYS["OPENROUTER"] != "YOUR_OPENROUTER_KEY":
            # Create reports directory if it doesn't exist
            reports_dir = "reports"
            if not os.path.exists(reports_dir):
                os.makedirs(reports_dir)
                logger.info(f"Created directory: {reports_dir}")
            
            if analysis_only:
                # Generate only the analysis report
                logger.info("Generating analysis report only...")
                report_content = generate_report(markdown_file, ticker=ticker)
                
                # Save the report
                timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
                report_file = os.path.join(reports_dir, f"{ticker.lower()}_analysis_{timestamp}.md")
                with open(report_file, 'w') as f:
                    f.write(report_content)
                
                logger.info(f"Analysis report saved to {report_file}")
                return {
                    "analysis": report_file
                }
            else:
                # Run the complete analysis pipeline
                logger.info("Generating analysis report and verdict...")
                pipeline_result = run_analysis_pipeline(markdown_file, ticker=ticker, save_output=True, output_dir=reports_dir)
                
                # Check for errors
                if "error" in pipeline_result:
                    logger.error(f"Error in analysis pipeline: {pipeline_result['error']}")
                    return f"Error: {pipeline_result['error']}"
                
                # Find the most recent analysis and verdict files for this ticker
                analysis_pattern = os.path.join(reports_dir, f"{ticker.lower()}_analysis_*.md")
                verdict_pattern = os.path.join(reports_dir, f"{ticker.lower()}_verdict_*.md")
                
                analysis_files = sorted(glob.glob(analysis_pattern), key=os.path.getmtime, reverse=True)
                verdict_files = sorted(glob.glob(verdict_pattern), key=os.path.getmtime, reverse=True)
                
                analysis_file = analysis_files[0] if analysis_files else None
                verdict_file = verdict_files[0] if verdict_files else None
                
                if not analysis_file or not verdict_file:
                    logger.error("Could not find generated analysis or verdict files")
                    return f"Error: Could not find generated files"
                
                logger.info(f"Analysis and verdict generated for {ticker}")
                return {
                    "analysis": analysis_file,
                    "verdict": verdict_file
                }
        else:
            if generate_full_report and API_KEYS["OPENROUTER"] == "YOUR_OPENROUTER_KEY":
                logger.warning("OpenRouter API key not set. Skipping report generation.")
            return f"Data saved to {markdown_file}"
    except Exception as e:
        logger.error(f"Error in run pipeline: {str(e)}")
        return f"Error: {str(e)}"

def create_context(ticker=DEFAULT_TICKER, output_dir=CONTEXT_DIR):
    """Fetch data and create context file"""
    logger.info(f"FUNCTION CALL: create_context(ticker={ticker}, output_dir={output_dir})")
    
    # Ensure output directory exists
    ensure_directory_exists(output_dir)
    
    # Fetch data
    data = fetch_data(ticker=ticker)
    
    # Check for errors
    if "error" in data:
        logger.error(f"Error fetching data: {data['error']}")
        return {"error": data["error"]}
    
    # Format and save to markdown
    logger.info("Formatting data to markdown...")
    context_file = format_context(
        data["stock_data"], 
        data["fundamental_data"], 
        data["news_data"], 
        ticker=ticker
    )
    
    # If output_dir is different from the default, move the file
    if output_dir != CONTEXT_DIR:
        import os
        import shutil
        
        # Get just the filename from the path
        filename = os.path.basename(context_file)
        # Create new path
        new_path = os.path.join(output_dir, filename)
        
        # Move file
        shutil.move(context_file, new_path)
        context_file = new_path
    
    logger.info(f"Context file created: {context_file}")
    return context_file