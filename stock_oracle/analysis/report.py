"""Functions for generating analysis reports."""
from openai import OpenAI
import logging
from ..config import API_KEYS

# Get logger for this module
logger = logging.getLogger('stock_oracle.analysis.report')

def generate_report(input_data_path, ticker="NVDA"):
    """Generate a complete analysis report for the specified ticker"""
    try:
        logger.info(f"FUNCTION CALL: generate_report(input_data_path='{input_data_path}', ticker='{ticker}')")
        
        # Check if input_data_path is a markdown file
        if not input_data_path.endswith('.md'):
            logger.error("Input data path is not a markdown file")
            return {"error": "Input data path is not a markdown file"}
        
        # Read the contents of the markdown file
        with open(input_data_path, 'r') as file:
            input_data = file.read()
        
        # Initialize OpenAI client
        client = OpenAI(api_key=API_KEYS["OPENROUTER"], base_url="https://openrouter.ai/api/v1", timeout=60.0)
        
        logger.info(f"Sending API request to OpenRouter for {ticker} report generation")
        # Generate the report using OpenRouter API
        response = client.chat.completions.create(
            model="deepseek/deepseek-r1",
            messages=[
                {
                    "role": "system", 
                    "content": """You are a senior equity analyst. Generate a concise report using ONLY the provided data. 
                                Structure with the following sections, but ONLY include sections where you have actual data:
                                
                                1) Price Analysis (include technicals, highlight salient, current price trends/action)
                                
                                2) Fundamentals (review metrics, highlight anything that sticks out)
                                
                                3) Macro/News Impact Analysis (a review of the given news, and its potential impact business in near and long terms)
                                
                                IMPORTANT: Never fabricate data or findings. If data for a section is missing or insufficient, omit that section entirely rather than making assumptions or creating fictional analysis. Your report must be factual and based exclusively on the data provided."""
                },
                {
                    "role": "user",
                    "content": f"{input_data}"
                }
            ],
            temperature=0.3,
            stream=False,
            timeout=60.0
        )
        
        logger.info(f"Report successfully generated for {ticker}")
        return response.choices[0].message.content
    except Exception as e:
        logger.error(f"Error generating report: {str(e)}")
        return f"Error generating report: {str(e)}"