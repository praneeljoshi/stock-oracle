#!/usr/bin/env python3
"""
Deep Research Orchestrator
Integrates Exa pipeline with Kimi-K2 LLM for advanced research workflows
"""

import os
import datetime
import subprocess
import json
from typing import Optional, Dict, Any, List
from datetime import date
import requests
from dotenv import load_dotenv

# Load environment variables from .env files
# Try loading from deep_research/.env first, then root .env
load_dotenv(os.path.join(os.path.dirname(__file__), '.env'))
load_dotenv(os.path.join(os.path.dirname(os.path.dirname(__file__)), '.env'))


def query_kimi_k2(
    prompt: str,
    system_prompt: Optional[str] = None,
    temperature: float = 0.7,
    max_tokens: int = 4096,
) -> Dict[str, Any]:
    """
    Query Kimi-K2 model via OpenRouter API

    Args:
        prompt: The user prompt/question to send to the model
        system_prompt: Optional system prompt to set context
        temperature: Controls randomness (0.0-2.0), default 0.7
        max_tokens: Maximum tokens in response, default 4096
        api_key: OpenRouter API key (uses OPENROUTER_API_KEY env var if not provided)

    Returns:
        Dict containing the API response with content, usage stats, etc.

    Raises:
        ValueError: If API key is not provided or found in environment
        requests.RequestException: If API request fails
    """
    # Get API key from environment variable
    api_key = os.getenv("OPENROUTER_API_KEY")
    
    if not api_key:
        raise ValueError(
            "OpenRouter API key not found. Please set the OPENROUTER_API_KEY environment variable."
        )

    # Prepare messages
    messages = []
    if system_prompt:
        messages.append({
            "role": "system",
            "content": system_prompt
        })
    messages.append({
        "role": "user",
        "content": prompt
    })
    

    # API endpoint and headers
    url = "https://openrouter.ai/api/v1/chat/completions"
    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json"
    }

    # Request payload
    payload = {
        "model": "moonshotai/kimi-k2-0905",
        "messages": messages,
        "stream": True,
        "response_format": {
            "type": "json_schema",
            "json_schema": {
                "name": "research_response",
                "strict": True,
                "schema": {
                    "type": "object",
                    "properties": {
                        "answer": {
                            "type": "string",
                            "description": "the answer to the research question in markdown format"
                        },
                        "further_questions": {
                            "type": "array",
                            "description": "further questions that are important to answer to answer the research question in markdown format"
                        }
                    },
                    "required": ["answer", "further_questions"],
                    "additionalProperties": False
                }
            }
        }   
    }

    # Make API request with streaming enabled
    response = requests.post(
        url=url,
        headers=headers,
        data=json.dumps(payload),
        stream=True  # Enable streaming
    )
    
    # Check for errors before processing stream
    if response.status_code != 200:
        # For non-200 status, try to read error message
        try:
            error_text = response.text
            # Try to parse as JSON if possible
            try:
                error_data = response.json()
                error_message = error_data.get('error', {}).get('message', error_text)
            except (ValueError, KeyError):
                error_message = error_text
            raise requests.exceptions.HTTPError(
                f"HTTP {response.status_code} error from OpenRouter API: {error_message}"
            )
        except requests.exceptions.RequestException:
            response.raise_for_status()
    
    # Accumulate content from SSE stream
    accumulated_content = ""
    
    # Parse SSE stream and print chunks as they arrive
    print("\n[Response streaming...]\n")
    for line in response.iter_lines(decode_unicode=True):
        if not line:
            continue
            
        # Skip non-data lines
        if not line.startswith('data: '):
            continue
            
        # Extract JSON data
        json_str = line[6:]  # Remove 'data: ' prefix
        
        # Check for end of stream
        if json_str.strip() == '[DONE]':
            break
            
        try:
            chunk_data = json.loads(json_str)
            
            # Extract content delta
            if 'choices' in chunk_data and len(chunk_data['choices']) > 0:
                delta = chunk_data['choices'][0].get('delta', {})
                content_delta = delta.get('content', '')
                if content_delta:
                    accumulated_content += content_delta
                    print(content_delta, end='', flush=True)
                    
        except json.JSONDecodeError:
            # Skip malformed JSON chunks
            continue
    
    print("\n[Streaming complete]\n")
    
    # Parse final accumulated content as JSON (since response_format is json_schema)
    try:
        final_json = json.loads(accumulated_content)
    except json.JSONDecodeError:
        # Fallback if JSON parsing fails
        final_json = {"answer": accumulated_content, "further_questions": []}
    
    # Extract and return structured response
    return {
        "content": final_json.get("answer", accumulated_content),
        "further_questions": final_json.get("further_questions", []),
        "model": "moonshotai/kimi-k2-0905",
        "usage": {},  # Usage stats may not be available in streaming mode
        "raw_response": final_json
    }

def run_exa_pipeline(
    query: str,
    include_text: bool = True,
) -> Dict[str, str]:
    """
    Execute the Exa pipeline script to search and fetch content

    Args:
        query: Search query to pass to Exa
        include_text: Whether to include full text content (default True)

    Returns:
        Dict with paths to output files and directories

    Raises:
        subprocess.CalledProcessError: If pipeline script fails
    """
    pipeline_script = "deep_research/exa_pipeline.sh"

    # Run the pipeline
    cmd = [pipeline_script, query, str(include_text).lower()]
    result = subprocess.run(
        cmd,
        capture_output=True,
        text=True,
        check=True
    )

    # Parse output to extract file paths
    output_lines = result.stdout.strip().split('\n')

    # Extract key information from pipeline output
    md_output_dir = None
    url_count = None

    for line in output_lines:
        if "Markdown files:" in line:
            md_output_dir = line.split("Markdown files:")[-1].strip()
        elif "URLs found:" in line:
            url_count = line.split("URLs found:")[-1].strip()

    print(result.stdout)

    return {
        "markdown_dir": md_output_dir,
        "url_count": url_count,
    }
    
def compile_markdown_content(markdown_dir: str, max_tokens: int = 225000) -> str:
    """
    Read and compile markdown content from a directory, adding files one by one
    until reaching the token limit.
    
    Args:
        markdown_dir: Directory containing markdown files
        max_tokens: Maximum tokens to include (default 225000)
    
    Returns:
        Compiled markdown content string
    """
    def estimate_tokens(text: str) -> int:
        """Estimate token count (rough approximation: ~4 chars per token)"""
        return len(text) // 4
    
    markdown_files = sorted([f for f in os.listdir(markdown_dir) if f.endswith('.md')])
    markdown_content = []
    total_tokens = 0
    files_included = 0
    
    for file in markdown_files:
        file_path = os.path.join(markdown_dir, file)
        with open(file_path, 'r', encoding='utf-8') as f:
            file_content = f.read()
        
        # Calculate tokens for this file
        file_header = f"# {file.replace('.md', '')}\n\n"
        file_footer = "\n\n---\n\n"
        file_text = file_header + file_content + file_footer
        file_tokens = estimate_tokens(file_text)
        
        # Check if adding this file would exceed the limit
        if total_tokens + file_tokens > max_tokens:
            print(f"  Stopping at {files_included} files ({total_tokens:,} tokens). "
                  f"Next file '{file}' would add {file_tokens:,} tokens and exceed limit.")
            break
        
        # Add the file
        markdown_content.append(file_text)
        total_tokens += file_tokens
        files_included += 1
    
    print(f"  Compiled {files_included} file(s) totaling ~{total_tokens:,} tokens")
    return "".join(markdown_content)

def deep_research(
    research_question: str,
    include_text: bool = True,
    temperature: float = 0.7
) -> Dict[str, Any]:
    """
    Perform deep research by combining Exa search with Kimi-K2 analysis

    Args:
        research_question: The research question to investigate
        include_text: Whether to include full text from sources
        temperature: LLM temperature for analysis

    Returns:
        Dict containing research results, analysis, and source materials
    """
    print(f"Starting deep research on: {research_question}")
    print("=" * 80)

    # Step 1: Run Exa pipeline to gather information
    print("\n[1/2] Gathering information via Exa pipeline...")
    pipeline_results = run_exa_pipeline(research_question, include_text)

    print(f"✓ Found {pipeline_results['url_count']} sources")
    print(f"✓ Markdown files saved to: {pipeline_results['markdown_dir']}")

    # Step 2: Analyze with Kimi-K2
    print("\n[2/2] Analyzing with Kimi-K2...")
    markdown_content = compile_markdown_content(pipeline_results['markdown_dir'])
    prompt = f"""
    You are a helpful research analyst. You analyze markdown sources to research real-time developments of companies.
    The research scope is:
    {research_question}
    The markdown content is:
    {markdown_content}
    The answer should be in markdown format.
    You should cite the sources in the markdown content in the answer using the following format:
    [<source_name>: <source_url>]
    For example:
    [Google: https://www.google.com]
    [Wikipedia: https://www.wikipedia.org]
    [TechCrunch: https://www.techcrunch.com/new-products/thing]
    [Google DeepMind: deepmind.google/models/gemini/]  
    [Google Cloud: cloud.google.com/blog/products/ai-machine-learning/gemini-3-is-available-for-enterprise]
    """
    response = query_kimi_k2(prompt)
    print(response['content'])


    return {
        "question": research_question,
        "content": response['content'],
        "further_questions": response.get('further_questions', []),
        "status": "pipeline_complete"
    }

def company_research(
    companies: list[str] = ['Google', 'Nvidia', 'Meta', 'Microsoft', 'Apple', 'Amazon', 'Tesla'],
    include_text: bool = True,
    temperature: float = 0.7
) -> Dict[str, Any]:
    """
    Perform deep research on a ticker
    """
    google_questions = [ 
        "Google product news",
        "Google AI product news",
        "Googl stock performance",
        "Google business news, guidance"]
    

    nvda_questions = [
        "Nvidia product news",
        "Nvidia stock performance",
        "Nvidia business news, guidance"]

    meta_questions = [
        "Meta product updates",
        "Meta AI product news",
        "Meta stock performance",
        "Meta business news, guidance"]

    microsoft_questions = [
        "Microsoft product updates",
        "Microsoft AI product news",
        "Microsoft stock performance",
        "Microsoft business news, guidance"]

    apple_questions = [
        "Apple product updates",
        "Apple AI product news",
        "Apple stock performance",
        "Apple business news, guidance"]

    amazon_questions = [
        "Amazon product updates",
        "Amazon AI product news",
        "Amazon stock performance",
        "Amazon business news, guidance"]

    tesla_questions = [
        "Tesla product updates",
        "Tesla AI product news",
        "Tesla stock performance",
        "Tesla business news, guidance"]

    questions_to_ask = []
    for company in companies:
        if company == "Google":
            questions_to_ask.extend(google_questions)
        elif company == "Nvidia":
            questions_to_ask.extend(nvda_questions)
        elif company == "Meta":
            questions_to_ask.extend(meta_questions)
        elif company == "Microsoft":
            questions_to_ask.extend(microsoft_questions)
        elif company == "Apple":
            questions_to_ask.extend(apple_questions)
        elif company == "Amazon":
            questions_to_ask.extend(amazon_questions)
        elif company == "Tesla":
            questions_to_ask.extend(tesla_questions)

    for question in questions_to_ask:
        response = deep_research(question, include_text, temperature)
        date = datetime.datetime.now().strftime("%Y-%m-%d")
        os.makedirs(f"{company}_research/{date}", exist_ok=True)
        with open(f"{company}_research/{date}/{question}.md", "w") as f:
            f.write(response['content'])

if __name__ == "__main__":
    # Example usage
    import sys

    company_research(["Nvidia", "Meta", "Microsoft", "Apple", "Amazon", "Tesla"])


