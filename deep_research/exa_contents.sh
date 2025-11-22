#!/bin/bash

# Script to get contents from URLs using Exa API
# Usage: ./exa_contents.sh "url1" ["url2" "url3" ...] [include_text]
# Example: ./exa_contents.sh "https://arxiv.org/abs/2307.06435" true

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

# Check if at least one URL is provided
if [ -z "$1" ]; then
    echo "Error: At least one URL is required"
    echo "Usage: $0 \"url1\" [\"url2\" \"url3\" ...] [include_text]"
    echo "Example: $0 \"https://arxiv.org/abs/2307.06435\" true"
    exit 1
fi

# Collect all URLs until we hit the last parameter (which might be the text flag)
URLS=()
TEXT="true"  # Default value

for arg in "$@"; do
    # Check if argument is "true" or "false" (likely the text parameter)
    if [[ "$arg" == "true" ]] || [[ "$arg" == "false" ]]; then
        TEXT="$arg"
    else
        URLS+=("$arg")
    fi
done

# Build JSON array of URLs
URL_JSON=""
for url in "${URLS[@]}"; do
    if [ -z "$URL_JSON" ]; then
        URL_JSON="\"$url\""
    else
        URL_JSON="$URL_JSON, \"$url\""
    fi
done

OUTPUT_DIR="$SCRIPT_DIR/content_hopper"
mkdir -p "$OUTPUT_DIR"

# Generate filename with timestamp
TIMESTAMP=$(date +"%Y%m%d_%H%M%S")
OUTPUT_FILE="$OUTPUT_DIR/${TIMESTAMP}_contents.json"

echo "Fetching content from Exa API for ${#URLS[@]} URL(s)"
echo "Include text: $TEXT"
echo "Output file: $OUTPUT_FILE"
echo ""

# Make the API call and save to file
RESPONSE=$(curl -s -X POST 'https://api.exa.ai/contents' \
  -H "x-api-key: $EXA_API_KEY" \
  -H 'Content-Type: application/json' \
  -d "{
    \"urls\": [$URL_JSON],
    \"text\": $TEXT
  }")

# Save response to file
echo "$RESPONSE" > "$OUTPUT_FILE"

# Pretty print the response to terminal
echo "$RESPONSE" | python3 -m json.tool 2>/dev/null || echo "$RESPONSE"

echo ""
echo "Response saved to: $OUTPUT_FILE"
