# Stock Oracle Agent

An AI-powered stock analysis tool that generates insightful stock reports and verdicts.

## Features

- Automated data collection from multiple sources
- Comprehensive stock analysis report generation
- AI-powered stock verdict with buy/sell/hold recommendation
- Support for custom ticker symbols
- Command-line interface for easy usage

## Requirements

- Python 3.9+
- OpenRouter API key (for AI analysis)
- Various API keys for data collection (set in `.env` file)

## Installation

```bash
# Clone the repository
git clone https://github.com/yourusername/stock-oracle-agent.git
cd stock-oracle-agent

# Set up a virtual environment (optional but recommended)
python -m venv .venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate

# Install dependencies
pip install -e .
```

## Configuration

Create a `.env` file in the project root with your API keys:

```
OPENROUTER_API_KEY=your_openrouter_api_key
ALPHAVANTAGE_API_KEY=your_alphavantage_api_key
NEWS_API_KEY=your_news_api_key
```

## Usage

### Basic Usage

```bash
# Analyze the default stock (NVDA)
python -m stock_oracle.main

# Analyze a specific stock
python -m stock_oracle.main --ticker AAPL
```

### Command-line Options

```
usage: __main__.py [-h] [-t TICKER] [-a] [-d] [-q]

Stock Oracle - AI-powered stock analysis

options:
  -h, --help            show this help message and exit
  -t TICKER, --ticker TICKER
                        Stock ticker symbol to analyze (default: NVDA)
  -a, --analysis-only   Generate only analysis without verdict
  -d, --data-only       Fetch and format data only without generating reports
  -q, --quiet           Do not print the verdict to console
```

### Examples

```bash
# Generate only the analysis report (no verdict)
python -m stock_oracle.main --ticker MSFT --analysis-only

# Fetch and format data only (no AI analysis)
python -m stock_oracle.main --ticker TSLA --data-only

# Run full analysis but don't print verdict to console
python -m stock_oracle.main --ticker AMZN --quiet
```

## Analysis Pipeline

The Stock Oracle uses a two-step analysis pipeline:

1. **Data Analysis**: The first AI model analyzes the raw data and generates a comprehensive report with sections for price analysis, fundamentals, and news impact.

2. **Verdict Generation**: The second AI model evaluates the analysis report and provides a final verdict, including:
   - A well-reasoned overview
   - Short and long-term outlook (bullish/bearish)
   - Clear buy/sell/hold recommendation

This two-step approach provides more objective and focused analysis by separating raw data analysis from investment recommendations.

## Output

The tool generates two main output files in the `reports` directory:

- `{ticker}_analysis_{timestamp}.md`: The comprehensive analysis report
- `{ticker}_verdict_{timestamp}.md`: The investment verdict and recommendation

## License

MIT License 