#!/usr/bin/env python3
"""
Script to analyze Exa API search results JSON files.
Extracts URL-to-title mappings and cost/performance data.
"""

import json
import sys
from pathlib import Path


def extract_urls(json_path: Path):
    """Extract URLs from Exa API search results JSON. Returns list of URLs."""
    with open(json_path, 'r', encoding='utf-8') as f:
        data = json.load(f)
    
    urls = []
    for result in data.get('results', []):
        url = result.get('id') or result.get('url', '')
        if url:
            urls.append(url)
    return urls


def analyze_exa_results(json_path: Path):
    """Analyze Exa API results JSON and extract key information."""
    
    # Read JSON file
    with open(json_path, 'r', encoding='utf-8') as f:
        data = json.load(f)
    
    # Extract URL to title mapping
    url_to_title = {}
    for result in data.get('results', []):
        url = result.get('id') or result.get('url', '')
        title = result.get('title', '')
        if url:
            url_to_title[url] = title if title else '(No title)'
    
    # Extract cost data
    cost_data = data.get('costDollars', {})
    total_cost = cost_data.get('total', 0)
    search_costs = cost_data.get('search', {})
    
    # Extract performance data
    search_time = data.get('searchTime', 0)
    search_type = data.get('resolvedSearchType', 'unknown')
    request_id = data.get('requestId', 'unknown')
    num_results = len(data.get('results', []))
    
    # Print URL to title mapping
    print("=" * 80)
    print("URL TO TITLE MAPPING")
    print("=" * 80)
    for i, (url, title) in enumerate(url_to_title.items(), 1):
        print(f"\n{i}. {url}")
        print(f"   Title: {title}")
    
    # Print cost data
    print("\n" + "=" * 80)
    print("COST DATA")
    print("=" * 80)
    print(f"Total Cost: ${total_cost:.6f}")
    print(f"Search Costs Breakdown:")
    for search_type_name, cost in search_costs.items():
        print(f"  - {search_type_name}: ${cost:.6f}")
    
    # Print performance data
    print("\n" + "=" * 80)
    print("PERFORMANCE DATA")
    print("=" * 80)
    print(f"Request ID: {request_id}")
    print(f"Search Type: {search_type}")
    print(f"Search Time: {search_time} ms ({search_time/1000:.3f} seconds)")
    print(f"Number of Results: {num_results}")
    
    return {
        'url_to_title': url_to_title,
        'cost_data': cost_data,
        'performance_data': {
            'request_id': request_id,
            'search_type': search_type,
            'search_time_ms': search_time,
            'num_results': num_results
        }
    }


def main():
    """Main function."""
    if len(sys.argv) < 2:
        print("Usage: python3 analyze_exa_results.py <json_file_path> [--urls-only]")
        print("Example: python3 analyze_exa_results.py search_hopper/20251106_200241_kimi_k2_th.json")
        print("         python3 analyze_exa_results.py search_hopper/20251106_200241_kimi_k2_th.json --urls-only")
        sys.exit(1)
    
    json_path = Path(sys.argv[1])
    urls_only = len(sys.argv) > 2 and sys.argv[2] == '--urls-only'
    
    if not json_path.exists():
        print(f"Error: File not found: {json_path}")
        sys.exit(1)
    
    try:
        if urls_only:
            # Just output URLs, one per line (for pipeline use)
            urls = extract_urls(json_path)
            for url in urls:
                print(url)
        else:
            analyze_exa_results(json_path)
    except json.JSONDecodeError as e:
        print(f"Error: Invalid JSON file: {e}", file=sys.stderr)
        sys.exit(1)
    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()

