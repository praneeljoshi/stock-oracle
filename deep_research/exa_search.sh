#!/bin/bash

# Script to search using Exa API
# Usage: ./exa_search.sh "your search query" [include_text]
# Example: ./exa_search.sh "Latest research in LLMs" true

# Get script directory
SCRIPT_DIR="$( cd "$( dirname "${BASH_SOURCE[0]}" )" && pwd )"

# Load .env file if it exists and EXA_API_KEY is not already set
if [ -z "$EXA_API_KEY" ] && [ -f "$SCRIPT_DIR/.env" ]; then
    # Parse .env file, handling spaces around = and quoted values
    while IFS= read -r line || [ -n "$line" ]; do
        # Skip comments and empty lines
        [[ "$line" =~ ^[[:space:]]*# ]] && continue
        [[ -z "${line// }" ]] && continue
        # Check if line contains EXA_API_KEY
        if [[ "$line" =~ ^[[:space:]]*EXA_API_KEY ]]; then
            # Extract value, handling spaces and quotes
            # Pattern: EXA_API_KEY = 'value' or EXA_API_KEY = "value" or EXA_API_KEY=value
            if [[ "$line" =~ EXA_API_KEY[[:space:]]*=[[:space:]]*\'([^\']+)\' ]]; then
                export EXA_API_KEY="${BASH_REMATCH[1]}"
            elif [[ "$line" =~ EXA_API_KEY[[:space:]]*=[[:space:]]*\"([^\"]+)\" ]]; then
                export EXA_API_KEY="${BASH_REMATCH[1]}"
            elif [[ "$line" =~ EXA_API_KEY[[:space:]]*=[[:space:]]*(.+) ]]; then
                export EXA_API_KEY="$(echo "${BASH_REMATCH[1]}" | sed 's/^[[:space:]]*//;s/[[:space:]]*$//')"
            fi
        fi
    done < "$SCRIPT_DIR/.env"
fi

# Check if EXA_API_KEY is set
if [ -z "$EXA_API_KEY" ]; then
    echo "Error: EXA_API_KEY environment variable is not set"
    echo "Please set it with: export EXA_API_KEY='your-api-key'"
    echo "Or add it to $SCRIPT_DIR/.env file"
    exit 1
fi

# Check if query parameter is provided
if [ -z "$1" ]; then
    echo "Error: Query parameter is required"
    echo "Usage: $0 \"your search query\" [include_text]"
    echo "Example: $0 \"Latest research in LLMs\" true"
    exit 1
fi

QUERY="$1"
TEXT="${2:-true}"  # Default to true if not provided

OUTPUT_DIR="$SCRIPT_DIR/search_hopper"

# Create output directory if it doesn't exist
mkdir -p "$OUTPUT_DIR"

# Generate filename with timestamp and first 10 chars of query
TIMESTAMP=$(date +"%Y%m%d_%H%M%S")
QUERY_PREFIX=$(echo "$QUERY" | cut -c1-10 | tr ' ' '_' | tr -cd '[:alnum:]_-')
OUTPUT_FILE="$OUTPUT_DIR/${TIMESTAMP}_${QUERY_PREFIX}.json"

# Calculate date 2 days ago in ISO 8601 format
START_DATE=$(python3 -c "from datetime import datetime, timedelta; print((datetime.now() - timedelta(days=2)).isoformat() + 'Z')")

echo "Searching Exa API for: $QUERY"
echo "Include text: $TEXT"
echo "Start published date (last 2 days): $START_DATE"
echo "Output file: $OUTPUT_FILE"
echo ""

# Make the API call and save to file
RESPONSE=$(curl -s -X POST 'https://api.exa.ai/search' \
  -H "x-api-key: $EXA_API_KEY" \
  -H 'Content-Type: application/json' \
  -d "{
    \"query\": \"$QUERY\",
    \"text\": $TEXT,
    \"startPublishedDate\": \"$START_DATE\"
  }")

# Save response to file
echo "$RESPONSE" > "$OUTPUT_FILE"

# Pretty print the response to terminal
echo "$RESPONSE" | python3 -m json.tool 2>/dev/null || echo "$RESPONSE"

echo ""
echo "Response saved to: $OUTPUT_FILE"
