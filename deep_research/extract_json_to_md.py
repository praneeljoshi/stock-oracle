#!/usr/bin/env python3
"""
Script to extract articles from mamdani-business.json into individual markdown files.
Each article in the results array becomes a separate markdown file.
"""

import json
import re
from pathlib import Path


def sanitize_filename(text: str, max_length: int = 100) -> str:
    """Convert text to a safe filename."""
    # Remove or replace invalid filename characters
    text = re.sub(r'[<>:"/\\|?*]', '', text)
    # Replace spaces with underscores
    text = text.replace(' ', '_')
    # Remove multiple underscores
    text = re.sub(r'_+', '_', text)
    # Remove leading/trailing underscores and dots
    text = text.strip('_.')
    # Truncate if too long
    if len(text) > max_length:
        text = text[:max_length]
    return text


def article_to_markdown(article: dict) -> str:
    """Convert a single article to markdown format."""
    lines = []
    
    if "title" in article:
        lines.append(f"# {article['title']}")
        lines.append("")
    
    if "url" in article:
        lines.append(f"**URL**: {article['url']}")
        lines.append("")
    
    if "author" in article:
        lines.append(f"**Author**: {article['author']}")
        lines.append("")
    
    if "publishedDate" in article:
        lines.append(f"**Published**: {article['publishedDate']}")
        lines.append("")
    
    if "image" in article:
        lines.append(f"![Image]({article['image']})")
        lines.append("")
    
    if "text" in article:
        lines.append("---")
        lines.append("")
        lines.append(article['text'])
    
    return "\n".join(lines)


def process_json_to_markdown(json_path: Path, output_dir: Path) -> None:
    """Process JSON file with Exa API results and create one markdown file per article."""
    print(f"Processing {json_path.name}...")
    
    # Read and parse JSON
    with open(json_path, 'r', encoding='utf-8') as f:
        content = f.read().strip()
        # Handle trailing characters (like the % at the end)
        if content.startswith('{'):
            last_brace = content.rfind('}')
            if last_brace != -1:
                content = content[:last_brace + 1]
        data = json.loads(content)
    
    # Handle both direct results array and nested results
    if "results" in data:
        results = data["results"]
    elif isinstance(data, list):
        results = data
    else:
        print("  ✗ No 'results' key found in JSON and data is not a list")
        return
    
    print(f"  Found {len(results)} article(s)")
    
    # Create output directory if it doesn't exist
    output_dir.mkdir(parents=True, exist_ok=True)
    
    # Create a markdown file for each article
    for i, article in enumerate(results, 1):
        # Generate filename from title or use index
        if "title" in article and article["title"]:
            filename = sanitize_filename(article["title"]) + ".md"
        elif "id" in article:
            # Extract domain or use a portion of the URL
            url = article["id"]
            filename = sanitize_filename(url.split('/')[-1] or f"article_{i}") + ".md"
        elif "url" in article:
            url = article["url"]
            filename = sanitize_filename(url.split('/')[-1] or f"article_{i}") + ".md"
        else:
            filename = f"article_{i}.md"
        
        md_path = output_dir / filename
        
        # Convert article to markdown
        markdown_content = article_to_markdown(article)
        
        # Write markdown file
        with open(md_path, 'w', encoding='utf-8') as f:
            f.write(markdown_content)
        
        title = article.get("title", f"Article {i}")
        print(f"  ✓ Created: {filename} ({title[:50]}...)")
    
    print(f"\n  All files saved to: {output_dir}")


def main():
    """Main function."""
    import sys
    
    script_dir = Path(__file__).parent
    
    if len(sys.argv) < 2:
        # Default behavior for backward compatibility
        json_file = script_dir / "mamdani-business.json"
        output_dir = script_dir / "md_output"
    else:
        json_file = Path(sys.argv[1])
        if len(sys.argv) >= 3:
            output_dir = Path(sys.argv[2])
        else:
            # Default to md_output directory in same location as JSON file
            output_dir = json_file.parent / "md_output"
    
    if not json_file.exists():
        print(f"Error: {json_file} not found!")
        sys.exit(1)
    
    process_json_to_markdown(json_file, output_dir)
    print("\nDone!")


if __name__ == "__main__":
    main()
