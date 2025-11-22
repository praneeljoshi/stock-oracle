#!/bin/bash

# Pipeline orchestration script for Exa API workflow
# Usage: ./exa_pipeline.sh "your search query" [include_text]
# Example: ./exa_pipeline.sh "kimi k2 thinking benchmark performance"
# Output: exa_contents/YYYY-MM-DD/query_name/

# Get script directory
SCRIPT_DIR="$( cd "$( dirname "${BASH_SOURCE[0]}" )" && pwd )"

# Check if query parameter is provided
if [ -z "$1" ]; then
    echo "Error: Query parameter is required"
    echo "Usage: $0 \"your search query\" [include_text]"
    echo "Example: $0 \"Latest research in LLMs\" true"
    echo "Output will be saved to: exa_contents/YYYY-MM-DD/query_name/"
    exit 1
fi

QUERY="$1"
TEXT="${2:-true}"  # Default to true if not provided

# Get today's date using Python datetime for accuracy
TODAY=$(python3 -c "from datetime import date; print(date.today().isoformat())")

# Sanitize query for filesystem use (similar to how exa_search.sh does it)
QUERY_DIR=$(echo "$QUERY" | python3 -c "
import sys
import re
query = sys.stdin.read().strip()
# Replace spaces and special chars with underscores
query = query.replace(' ', '_')
query = re.sub(r'[^[:alnum:]_-]', '_', query)
query = re.sub(r'_+', '_', query)
query = query.strip('_')
# Limit to 50 chars for reasonable directory names
if len(query) > 50:
    query = query[:50]
print(query)
")

# Create directory structure: exa_contents/YYYY-MM-DD/query_name/
BASE_DIR="$SCRIPT_DIR/exa_contents"
DATE_DIR="$BASE_DIR/$TODAY"
MD_OUTPUT_DIR="$DATE_DIR/$QUERY_DIR"

# Clear markdown directory if it exists to prevent file accumulation
if [ -d "$MD_OUTPUT_DIR" ]; then
    rm -rf "$MD_OUTPUT_DIR"/*
fi

# Create output directories
mkdir -p "$MD_OUTPUT_DIR"

echo "=================================================================================="
echo "EXA API PIPELINE"
echo "=================================================================================="
echo "Query: $QUERY"
echo "Include text: $TEXT"
echo "Date: $TODAY"
echo "Output directory: $MD_OUTPUT_DIR"
echo ""

# Step 1: Search for URLs
echo "Step 1/4: Searching Exa API..."
echo "----------------------------------------------------------------------------------"
SEARCH_OUTPUT=$("$SCRIPT_DIR/exa_search.sh" "$QUERY" "$TEXT" 2>&1)
SEARCH_JSON=$(echo "$SEARCH_OUTPUT" | grep "Response saved to:" | awk '{print $NF}' || echo "")
if [ -z "$SEARCH_JSON" ]; then
    echo "Error: Failed to extract search JSON file path"
    echo "$SEARCH_OUTPUT"
    exit 1
fi
echo "✓ Search completed: $SEARCH_JSON"
echo ""

# Step 2: Extract URLs from search results
echo "Step 2/4: Extracting URLs from search results..."
echo "----------------------------------------------------------------------------------"
URLS=$(python3 "$SCRIPT_DIR/analyze_exa_results.py" "$SEARCH_JSON" --urls-only)
if [ -z "$URLS" ]; then
    echo "Error: No URLs found in search results"
    exit 1
fi
URL_COUNT=$(echo "$URLS" | wc -l | tr -d ' ')
echo "✓ Found $URL_COUNT URL(s)"
echo ""

# Step 3: Fetch content for URLs
echo "Step 3/4: Fetching content for URLs..."
echo "----------------------------------------------------------------------------------"
# Convert URLs to array and pass to exa_contents.sh
URL_ARRAY=()
while IFS= read -r url; do
    [ -n "$url" ] && URL_ARRAY+=("$url")
done <<< "$URLS"

CONTENTS_OUTPUT=$("$SCRIPT_DIR/exa_contents.sh" "${URL_ARRAY[@]}" "$TEXT" 2>&1)
CONTENTS_JSON=$(echo "$CONTENTS_OUTPUT" | grep "Response saved to:" | awk '{print $NF}' || echo "")
if [ -z "$CONTENTS_JSON" ]; then
    echo "Error: Failed to extract contents JSON file path"
    echo "$CONTENTS_OUTPUT"
    exit 1
fi
echo "✓ Content fetched: $CONTENTS_JSON"
echo ""

# Step 4: Convert content JSON to markdown files
echo "Step 4/4: Converting content to markdown files..."
echo "----------------------------------------------------------------------------------"
python3 "$SCRIPT_DIR/extract_json_to_md.py" "$CONTENTS_JSON" "$MD_OUTPUT_DIR"
echo ""

# Summary
echo "=================================================================================="
echo "PIPELINE COMPLETE"
echo "=================================================================================="
echo "Search results: $SEARCH_JSON"
echo "Content results: $CONTENTS_JSON"
echo "Markdown files: $MD_OUTPUT_DIR"
echo ""
echo "Summary:"
echo "  - Date: $TODAY"
echo "  - Query: $QUERY"
echo "  - URLs found: $URL_COUNT"
echo "  - Markdown files created in: $MD_OUTPUT_DIR"
echo ""

