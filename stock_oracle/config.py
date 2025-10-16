"""Configuration settings for the Stock Oracle application."""
import os
import logging
import sys

# Configure logging
def setup_logging(verbose=False):
    """Configure logging with different levels based on verbose flag"""
    # Root logger setup
    root_logger = logging.getLogger()
    root_logger.setLevel(logging.WARNING)  # Default to WARNING for non-verbose mode
    
    # Clear existing handlers if any
    if root_logger.handlers:
        for handler in root_logger.handlers:
            root_logger.removeHandler(handler)
    
    # Console handler
    console_handler = logging.StreamHandler(sys.stdout)
    console_handler.setLevel(logging.DEBUG if verbose else logging.WARNING)
    
    # Create a custom formatter that's more concise
    if verbose:
        formatter = logging.Formatter('%(levelname)s [%(name)s] %(message)s')
    else:
        formatter = logging.Formatter('%(message)s')
        
    console_handler.setFormatter(formatter)
    root_logger.addHandler(console_handler)
    
    # Set up HTTP request logging
    if verbose:
        # Set urllib3 (used by requests) to WARNING to avoid too many details
        logging.getLogger('urllib3').setLevel(logging.WARNING)
        
        # Setup HTTP logging for newsapi
        logging.getLogger('newsapi').setLevel(logging.INFO)
        
        # Setup yfinance HTTP logging
        logging.getLogger('yfinance').setLevel(logging.INFO)
        
        # Setup OpenAI API logging
        logging.getLogger('openai').setLevel(logging.INFO)
    else:
        # Set all third-party loggers to WARNING or higher in non-verbose mode
        logging.getLogger('urllib3').setLevel(logging.ERROR)
        logging.getLogger('newsapi').setLevel(logging.ERROR)
        logging.getLogger('yfinance').setLevel(logging.ERROR)
        logging.getLogger('openai').setLevel(logging.ERROR)
    
    # Set up function call logging for our module
    app_logger = logging.getLogger('stock_oracle')
    app_logger.setLevel(logging.INFO if verbose else logging.WARNING)

# Initialize logging with default (non-verbose) settings
setup_logging(verbose=False)

# API Configurations
API_KEYS = {
    "ALPHA_VANTAGE": "YOUR_ALPHA_VANTAGE_KEY",
    "NEWS_API": "d74420fc1f07491ea309e45994b7631c",
    "EOD_HISTORICAL": "YOUR_EOD_KEY",
    "TRADIER": "YOUR_TRADIER_KEY",
    "OPENROUTER": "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"
}

# Default parameters
DEFAULT_TICKER = "NVDA"
CONTEXT_DIR = "context"

# Create context directory if it doesn't exist
if not os.path.exists(CONTEXT_DIR):
    os.makedirs(CONTEXT_DIR)
    logging.getLogger('stock_oracle').info(f"Created directory: {CONTEXT_DIR}")