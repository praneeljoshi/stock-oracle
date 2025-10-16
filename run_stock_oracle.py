#!/usr/bin/env python
"""
Stock Oracle - A tool for analyzing stock data and generating reports.

This script serves as the entry point to run the Stock Oracle application.
"""
import argparse
import logging
import os
import glob
from datetime import datetime
from stock_oracle.main import create_context
from stock_oracle.analysis.report import generate_report
from stock_oracle.analysis.verdict import generate_verdict
from stock_oracle.analysis.pipeline import run_analysis_pipeline
from stock_oracle.utils.file_management import ensure_directory_exists
from stock_oracle.config import DEFAULT_TICKER, setup_logging, CONTEXT_DIR

def main():
    """Parse command line arguments and run the stock oracle application."""
    parser = argparse.ArgumentParser(description="Stock Oracle - AI-powered stock analysis")

    # Main arguments
    parser.add_argument(
        "-t", "--ticker", 
        default=DEFAULT_TICKER, 
        help=f"Stock ticker symbol to analyze (default: {DEFAULT_TICKER})"
    )
    parser.add_argument(
        "-r", "--reports-dir", 
        default="reports", 
        help="Directory to save report files (default: reports)"
    )
    parser.add_argument(
        "-c", "--context-dir", 
        default=CONTEXT_DIR, 
        help=f"Directory to save context files (default: {CONTEXT_DIR})"
    )
    parser.add_argument(
        "-v", "--verbose", 
        action="store_true", 
        help="Enable HTTP request/response and function call logging"
    )
    parser.add_argument(
        "-q", "--quiet", 
        action="store_true", 
        help="Do not print the verdict to console"
    )

    # Action subparsers
    subparsers = parser.add_subparsers(dest="action", help="Action to perform")

    # Full pipeline
    full_parser = subparsers.add_parser(
        "full", help="Run the full pipeline (context, report, and verdict)"
    )
    full_parser.add_argument(
        "--context-file", 
        help="Existing context file to use instead of fetching new data"
    )

    # Context only
    context_parser = subparsers.add_parser(
        "context", help="Generate context only"
    )

    # Report generation
    report_parser = subparsers.add_parser(
        "report", help="Generate report"
    )
    report_parser.add_argument(
        "--context-file", 
        help="Existing context file to use"
    )

    # Verdict generation
    verdict_parser = subparsers.add_parser(
        "verdict", help="Generate verdict"
    )
    verdict_parser.add_argument(
        "--report-file", 
        help="Existing report file to use"
    )
    verdict_parser.add_argument(
        "--context-file", 
        help="Existing context file to use (if no report file)"
    )

    args = parser.parse_args()
    
    # Configure logging based on verbose flag
    setup_logging(verbose=args.verbose)
    logger = logging.getLogger('stock_oracle.main')
    
    # Ensure directories exist
    context_dir = args.context_dir
    reports_dir = args.reports_dir
    verdict_dir = os.path.join(reports_dir, "verdicts")
    
    ensure_directory_exists(context_dir)
    ensure_directory_exists(reports_dir)
    ensure_directory_exists(verdict_dir)
    
    # Default action is "full" if not specified
    if not args.action:
        args.action = "full"
    
    # Handle different actions
    if args.action == "context":
        # Generate context only
        print(f"Generating context for {args.ticker}...")
        result = create_context(ticker=args.ticker, output_dir=context_dir)
        
        if isinstance(result, dict) and "error" in result:
            print(f"Error: {result['error']}")
            return
        
        print(f"\nCompleted: Context saved to {result}")
        
    elif args.action == "report":
        # Generate report
        print(f"Generating report for {args.ticker}...")
        
        # Find or use provided context file
        context_file = args.context_file
        if not context_file:
            context_file = find_latest_context_file(args.ticker, context_dir)
            if not context_file:
                print(f"Error: No context file found for {args.ticker}. Generate context first.")
                return
        
        # Generate the report
        report_content = generate_report(context_file, ticker=args.ticker)
        
        # Save the report
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        report_file = os.path.join(reports_dir, f"{args.ticker.lower()}_analysis_{timestamp}.md")
        with open(report_file, 'w') as f:
            f.write(report_content)
        
        print(f"\nCompleted: Report saved to {report_file}")
        
    elif args.action == "verdict":
        # Generate verdict
        print(f"Generating verdict for {args.ticker}...")
        
        # If report file is provided, use it
        if args.report_file:
            report_file = args.report_file
            
            # Generate the verdict
            verdict_content = generate_verdict(report_file, ticker=args.ticker)
            
            # Save the verdict
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            verdict_file = os.path.join(verdict_dir, f"{args.ticker.lower()}_verdict_{timestamp}.md")
            with open(verdict_file, 'w') as f:
                f.write(verdict_content)
                
            result = verdict_file
        else:
            # Use pipeline to generate both report and verdict
            context_file = args.context_file
            if not context_file:
                context_file = find_latest_context_file(args.ticker, context_dir)
                if not context_file:
                    print(f"Error: No context file found for {args.ticker}. Generate context first.")
                    return
            
            # Run the pipeline
            pipeline_result = run_analysis_pipeline(
                input_data_path=context_file,
                ticker=args.ticker,
                save_output=True,
                output_dir=reports_dir,
                verdict_dir=verdict_dir
            )
            
            if "error" in pipeline_result:
                print(f"Error: {pipeline_result['error']}")
                return
            
            result = pipeline_result.get("verdict", "Unknown verdict file")
        
        print(f"\nCompleted: Verdict saved to {result}")
        
        # Print the verdict if not quiet
        if not args.quiet:
            try:
                with open(result, 'r') as f:
                    verdict_content = f.read()
                    print(f"\n{'-'*20} Stock Verdict for {args.ticker} {'-'*20}\n")
                    print(verdict_content)
            except Exception as e:
                print(f"Could not read verdict file: {str(e)}")
                
    else:  # "full"
        # Run the full pipeline
        print(f"\n{'-'*20} Running Full Stock Analysis Pipeline for {args.ticker} {'-'*20}")
        
        # Step 1: Generate context if needed
        context_file = None
        if hasattr(args, 'context_file'):
            context_file = args.context_file
            
        if not context_file:
            print(f"Generating context for {args.ticker}...")
            context_file = create_context(ticker=args.ticker, output_dir=context_dir)
            if isinstance(context_file, dict) and "error" in context_file:
                print(f"Error: {context_file['error']}")
                return
        
        # Step 2 & 3: Generate report and verdict using the pipeline
        print(f"Generating report and verdict for {args.ticker}...")
        result = run_analysis_pipeline(
            input_data_path=context_file,
            ticker=args.ticker,
            save_output=True,
            output_dir=reports_dir,
            verdict_dir=verdict_dir
        )
        
        if "error" in result:
            print(f"Error: {result['error']}")
            return
        
        # Assume the pipeline returns file paths when save_output=True
        analysis_file = result.get("analysis", "Unknown analysis file")
        verdict_file = result.get("verdict", "Unknown verdict file")
        
        print(f"\nCompleted: Context saved to {context_file}")
        print(f"Completed: Analysis report saved to {analysis_file}")
        print(f"Completed: Verdict saved to {verdict_file}")
        
        # Print the verdict if not quiet
        if not args.quiet:
            try:
                with open(verdict_file, 'r') as f:
                    verdict_content = f.read()
                    print(f"\n{'-'*20} Stock Verdict for {args.ticker} {'-'*20}\n")
                    print(verdict_content)
            except Exception as e:
                print(f"Could not read verdict file: {str(e)}")

def find_latest_context_file(ticker, context_dir):
    """Find the most recent context file for a ticker"""
    pattern = os.path.join(context_dir, f"{ticker.lower()}_news_*.md")
    files = sorted(glob.glob(pattern), key=os.path.getmtime, reverse=True)
    return files[0] if files else None

if __name__ == "__main__":
    main()