"""Main pipeline for stock analysis and verdict generation."""
import logging
import os
from datetime import datetime
from .report import generate_report
from .verdict import generate_verdict
from ..utils.file_management import ensure_directory_exists, generate_timestamp

# Get logger for this module
logger = logging.getLogger('stock_oracle.analysis.pipeline')

def run_analysis_pipeline(input_data_path=None, ticker="NVDA", save_output=False, 
                         output_dir=None, verdict_dir=None, report_path=None):
    """
    Run the complete analysis pipeline with ability to start from different points:
    1. Generate the initial analysis report (if report_path not provided)
    2. Generate the final verdict based on the analysis
    
    Parameters:
    -----------
    input_data_path : str, optional
        Path to the input markdown file with stock data
        Required if report_path is not provided
    ticker : str
        Stock ticker symbol
    save_output : bool
        Whether to save the outputs to files
    output_dir : str
        Directory to save analysis report files (if save_output is True)
    verdict_dir : str
        Directory to save verdict files (if save_output is True), defaults to output_dir if None
    report_path : str, optional
        Path to an existing analysis report to use instead of generating a new one
        
    Returns:
    --------
    dict
        Dictionary containing both the analysis report and the verdict
    """
    try:
        logger.info(f"Starting analysis pipeline for {ticker}")
        
        # Step 1: Generate/use the analysis report
        if report_path and os.path.exists(report_path):
            # Use the provided report
            logger.info(f"Using existing analysis report: {report_path}")
            with open(report_path, 'r') as f:
                analysis_report = f.read()
        elif input_data_path and os.path.exists(input_data_path):
            # Generate report from input data
            logger.info(f"Generating analysis report from context: {input_data_path}")
            analysis_report = generate_report(input_data_path, ticker)
        else:
            err_msg = "Either input_data_path or report_path must be provided and valid"
            logger.error(err_msg)
            return {"error": err_msg}
        
        # Step 2: Generate the verdict based on the analysis
        logger.info("Generating verdict from analysis report")
        verdict = generate_verdict(analysis_report, ticker)
        
        # Save outputs if requested
        if save_output:
            # Ensure output directories exist
            if not output_dir:
                output_dir = "reports"
            
            ensure_directory_exists(output_dir)
            
            # Create ticker-specific directory
            ticker_dir = os.path.join(output_dir, ticker.lower())
            ensure_directory_exists(ticker_dir)
            
            # Create reports and verdicts subdirectories within ticker directory
            reports_dir = os.path.join(ticker_dir, "reports")
            ensure_directory_exists(reports_dir)
            
            verdict_directory = os.path.join(ticker_dir, "verdicts")
            ensure_directory_exists(verdict_directory)
            
            # Generate timestamp for filenames
            timestamp = generate_timestamp()
            
            # Save analysis report if we generated it (not if we used an existing one)
            if not report_path:
                analysis_path = os.path.join(reports_dir, f"{ticker.lower()}_analysis_{timestamp}.md")
                with open(analysis_path, 'w') as f:
                    f.write(analysis_report)
                logger.info(f"Analysis report saved to {analysis_path}")
            else:
                analysis_path = report_path
            
            # Save verdict
            verdict_path = os.path.join(verdict_directory, f"{ticker.lower()}_verdict_{timestamp}.md")
            with open(verdict_path, 'w') as f:
                f.write(verdict)
            logger.info(f"Verdict saved to {verdict_path}")
            
            # Return file paths
            return {
                "analysis": analysis_path,
                "verdict": verdict_path
            }
        
        logger.info(f"Analysis pipeline completed for {ticker}")
        return {
            "analysis": analysis_report,
            "verdict": verdict
        }
    except Exception as e:
        logger.error(f"Error in analysis pipeline: {str(e)}")
        return {
            "error": f"Error in analysis pipeline: {str(e)}"
        }