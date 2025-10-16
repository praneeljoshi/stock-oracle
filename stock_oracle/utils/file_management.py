import os
import glob
from datetime import datetime
from ..config import CONTEXT_DIR

def find_latest_file(directory, pattern):
    """Find the most recent file matching a pattern in a directory"""
    files = sorted(glob.glob(os.path.join(directory, pattern)), key=os.path.getmtime, reverse=True)
    return files[0] if files else None

def get_context_file(ticker, date=None, directory=CONTEXT_DIR):
    """Get path to context file for a ticker"""
    if date:
        # If date is provided, look for an exact match
        context_file = os.path.join(directory, f"{ticker.lower()}_news_{date}.md")
        return context_file if os.path.exists(context_file) else None
    else:
        # Otherwise, find the most recent one
        return find_latest_file(directory, f"{ticker.lower()}_news_*.md")

def get_report_file(ticker, directory="reports"):
    """Get path to the most recent report file for a ticker"""
    return find_latest_file(directory, f"{ticker.lower()}_analysis_*.md")

def get_verdict_file(ticker, directory="reports/verdicts"):
    """Get path to the most recent verdict file for a ticker"""
    # Check if we have a separate verdicts directory
    if os.path.exists(directory):
        return find_latest_file(directory, f"{ticker.lower()}_verdict_*.md")
    else:
        # Fall back to main reports directory
        parent_dir = os.path.dirname(directory)
        return find_latest_file(parent_dir, f"{ticker.lower()}_verdict_*.md")

def ensure_directory_exists(directory):
    """Ensure a directory exists, creating it if necessary"""
    if not os.path.exists(directory):
        os.makedirs(directory)
        return True
    return False

def generate_timestamp():
    """Generate a timestamp string for file names"""
    return datetime.now().strftime("%Y%m%d_%H%M%S")