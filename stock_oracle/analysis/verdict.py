"""Functions for generating final stock verdicts based on analysis reports."""
from openai import OpenAI
import logging
import os
from ..config import API_KEYS

# Get logger for this module
logger = logging.getLogger('stock_oracle.analysis.verdict')

def generate_verdict(analysis_report, ticker="NVDA"):
    """Generate a final verdict based on the analysis report
    
    Args:
        analysis_report (str): Either the analysis report content as a string or a file path to the report
        ticker (str): The stock ticker symbol
        
    Returns:
        str: The generated verdict
    """
    try:
        logger.info(f"Generating verdict for {ticker}")
        
        # Check if analysis_report is a file path and read it if it is
        if isinstance(analysis_report, str) and os.path.isfile(analysis_report):
            logger.info(f"Reading analysis report from file: {analysis_report}")
            with open(analysis_report, 'r') as f:
                analysis_content = f.read()
        else:
            # Assume the report is already a string
            analysis_content = analysis_report
        
        # Initialize OpenAI client
        client = OpenAI(api_key=API_KEYS["OPENROUTER"], base_url="https://openrouter.ai/api/v1", timeout=60.0)
        
        # Generate the verdict using OpenRouter API
        response = client.chat.completions.create(
            model="deepseek/deepseek-r1",
            messages=[
                {
                    "role": "system",
                    "content": """You are a decisive, conviction-driven financial analyst who specializes in delivering 
                                clear, actionable investment advice. Your task is to analyze the provided stock analysis 
                                report and make a definitive recommendation based on your findings.
                                
                                IMPORTANT: Avoid neutral recommendations unless the evidence is truly balanced. 
                                balanced. Instead, carefully weigh the bullish vs bearish factors and take a clear position.
                                
                                Your analysis must include:
                                
                                1) KEY INSIGHTS: Indentify if the stock's price is overvalued or undervalued given the 
                                    fundamentals, news, and technicals.
                                
                                2) RISK-REWARD ASSESSMENT: weigh the short-term and long-term risk-reward ratios

                                3) CONVICTION RATING: Rate your conviction as HIGH, MEDIUM, or LOW
                                
                                4) TIME HORIZON: rate the short and long term horizons as bullish or bearish
                                
                                5) FINAL VERDICT: Deliver a definitive BUY or SELL recommendation with percentage upside/downside
                                   potential. Only recommend HOLD if the bullish and bearish factors are truly balanced. Any recommendation
                                   should be based on the previous steps and analysis and should have a time horizon.
                                
                                Be ruthlessly logical and data-driven, but do not be afraid to make a clear call.
                                Your clients need decisive guidance, not fence-sitting."""
                },
                {
                    "role": "user",
                    "content": f"{analysis_content}"
                }
            ],
            temperature=0.3,
            stream=False,
            timeout=60.0
        )
        
        logger.info(f"Verdict successfully generated for {ticker}")
        return response.choices[0].message.content
    except Exception as e:
        logger.error(f"Error generating verdict: {str(e)}")
        return f"Error generating verdict: {str(e)}" 