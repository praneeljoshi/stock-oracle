"""Functions for retrieving news data for stocks."""
from newsapi import NewsApiClient
try:
    from newspaper import Article
    NEWSPAPER_AVAILABLE = True
except ImportError:
    NEWSPAPER_AVAILABLE = False
import time
import logging
from datetime import datetime, timedelta
import os
from ..config import API_KEYS

# Get logger for this module
logger = logging.getLogger('stock_oracle.data.news')

# Initialize the NewsAPI client
news_api = NewsApiClient(api_key=API_KEYS["NEWS_API"])

def get_stock_news(ticker="NVDA"):
    """Get news for a specific stock."""
    logger.info(f"FUNCTION CALL: get_stock_news(ticker={ticker})")
    
    # Map tickers to their respective news functions
    ticker_functions = {
        "NVDA": get_nvidia_news,
        "MSFT": get_microsoft_news,
        "AAPL": get_apple_news,
        "GOOGL": get_alphabet_news,
        "GOOG": get_alphabet_news,  # Both Google tickers use the same function
        "AMZN": get_amazon_news,
        "META": get_meta_news,
        "TSLA": get_tesla_news
    }
    
    # Get the appropriate function for the ticker
    news_function = ticker_functions.get(ticker)
    
    if news_function:
        return news_function()
    else:
        logger.warning(f"News data retrieval not implemented for {ticker}")
        return {}

def _process_articles(articles, query_name):
    """Helper function to process articles consistently across all stock news functions"""
    processed_articles = []
    for article in articles['articles'][:3]:
        try:
            url = article['url']

            if NEWSPAPER_AVAILABLE:
                # Use newspaper to extract full content
                logger.debug(f"Extracting content from: {url}")
                news_article = Article(url)
                news_article.download()
                news_article.parse()

                # Add full content and additional metadata to the article
                article['full_content'] = news_article.text

                # Add extracted image if available and original image is missing
                if not article.get('urlToImage') and news_article.top_image:
                    article['urlToImage'] = news_article.top_image

                # Get additional metadata if available
                if not article.get('publishedAt') and news_article.publish_date:
                    article['publishedAt'] = news_article.publish_date.isoformat()

                # Sleep briefly to avoid hammering servers
                time.sleep(0.5)
            else:
                # Use API content only when newspaper is not available
                article['full_content'] = article.get('content', article.get('description', ''))

            # Keep the original content for fallback
            article['api_content'] = article.get('content', '')

            processed_articles.append(article)

        except Exception as e:
            logger.warning(f"Error extracting content from {url}: {str(e)}")
            # Still include the article with original data
            article['full_content'] = article.get('content', article.get('description', ''))
            article['api_content'] = article.get('content', '')
            processed_articles.append(article)

    logger.info(f"Retrieved {len(processed_articles)} articles for query '{query_name}'")
    return processed_articles

def get_nvidia_news():
    """Get news specifically about NVIDIA from multiple angles using different queries and extract full content"""
    try:
        logger.info("FUNCTION CALL: get_nvidia_news()")
        
        # Calculate date 3 days ago in YYYY-MM-DD format
        three_days_ago = (datetime.now() - timedelta(days=3)).strftime('%Y-%m-%d')
        
        # Search queries using different parameters
        queries = [
            {'param': 'q', 'value': 'NVIDIA OR NVDA', 'name': 'nvidia_general'},
            {'param': 'q', 'value': 'NVIDIA AI OR artificial intelligence', 'name': 'nvidia_ai'},
            {'param': 'q', 'value': 'NVIDIA earnings OR financial results', 'name': 'nvidia_financial'},
            {'param': 'q', 'value': 'NVIDIA chips OR hardware OR GPU', 'name': 'nvidia_products'},
            {'param': 'qintitle', 'value': 'NVIDIA', 'name': 'nvidia_headline'},
            {'param': 'q', 'value': 'NVIDIA AND tarrifs', 'name': 'nvidia_ai_tariffs'},
            {'param': 'q', 'value': 'NVIDIA AND China', 'name': 'nvidia_china'},
        ]
        
        # Store results for each query
        results = {}
        
        # Execute each search and store results
        for query in queries:
            param_name = query['param']
            param_value = query['value']
            query_name = query['name']
            
            # Prepare parameters for this specific search
            params = {
                'from_param': three_days_ago,
                'sort_by': 'popularity',
                'language': 'en'
            }
            
            # Add the specific query parameter (q or qintitle)
            params[param_name] = param_value
            
            logger.info(f"Executing news query: {query_name} with {param_name}='{param_value}'")
            # Get articles
            articles = news_api.get_everything(**params)
            
            # Process articles
            results[query_name] = _process_articles(articles, query_name)
        
        return results
    except Exception as e:
        logger.error(f"Error fetching NVIDIA news: {str(e)}")
        return {}

def get_microsoft_news():
    """Get news specifically about Microsoft focusing on factors affecting performance"""
    try:
        logger.info("FUNCTION CALL: get_microsoft_news()")
        
        # Calculate date 3 days ago in YYYY-MM-DD format
        three_days_ago = (datetime.now() - timedelta(days=3)).strftime('%Y-%m-%d')
        
        # Search queries using different parameters
        queries = [
            {'param': 'q', 'value': 'Microsoft OR MSFT', 'name': 'microsoft_general'},
            {'param': 'q', 'value': 'Microsoft Azure OR cloud', 'name': 'microsoft_cloud'},
            {'param': 'q', 'value': 'Microsoft AI OR artificial intelligence', 'name': 'microsoft_ai'},
            {'param': 'q', 'value': 'Microsoft Office 365 OR Teams OR enterprise software', 'name': 'microsoft_software'},
            {'param': 'q', 'value': 'Microsoft Xbox OR gaming OR Activision', 'name': 'microsoft_gaming'},
            {'param': 'q', 'value': 'Microsoft AND China', 'name': 'microsoft_china'},
            {'param': 'q', 'value': 'Microsoft AND tarrifs', 'name': 'microsoft_tarrifs'},
            {'param': 'qintitle', 'value': 'Microsoft', 'name': 'microsoft_headline'},
        ]
        
        # Store results for each query
        results = {}
        
        # Execute each search and store results
        for query in queries:
            param_name = query['param']
            param_value = query['value']
            query_name = query['name']
            
            # Prepare parameters for this specific search
            params = {
                'from_param': three_days_ago,
                'sort_by': 'popularity',
                'language': 'en'
            }
            
            # Add the specific query parameter (q or qintitle)
            params[param_name] = param_value
            
            logger.info(f"Executing news query: {query_name} with {param_name}='{param_value}'")
            # Get articles
            articles = news_api.get_everything(**params)
            
            # Process articles
            results[query_name] = _process_articles(articles, query_name)
        
        return results
    except Exception as e:
        logger.error(f"Error fetching Microsoft news: {str(e)}")
        return {}

def get_apple_news():
    """Get news specifically about Apple focusing on factors affecting performance"""
    try:
        logger.info("FUNCTION CALL: get_apple_news()")
        
        # Calculate date 3 days ago in YYYY-MM-DD format
        three_days_ago = (datetime.now() - timedelta(days=3)).strftime('%Y-%m-%d')
        
        # Search queries using different parameters
        queries = [
            {'param': 'q', 'value': 'Apple OR AAPL', 'name': 'apple_general'},
            {'param': 'q', 'value': 'Apple iPhone OR iPhone sales', 'name': 'apple_iphone'},
            {'param': 'q', 'value': 'Apple services OR App Store OR Apple Music', 'name': 'apple_services'},
            {'param': 'q', 'value': 'Apple supply chain OR manufacturing', 'name': 'apple_supply_chain'},
            {'param': 'q', 'value': 'Apple China OR international sales', 'name': 'apple_international'},
            {'param': 'q', 'value': 'Apple wearables OR Watch OR AirPods', 'name': 'apple_wearables'},
            {'param': 'qintitle', 'value': 'Apple', 'name': 'apple_headline'},
            {'param': 'q', 'value': 'Apple AND tarrifs', 'name': 'apple_tarrifs'},
            {'param': 'q', 'value': 'Apple AND China', 'name': 'apple_china'},
        ]
        
        # Store results for each query
        results = {}
        
        # Execute each search and store results
        for query in queries:
            param_name = query['param']
            param_value = query['value']
            query_name = query['name']
            
            # Prepare parameters for this specific search
            params = {
                'from_param': three_days_ago,
                'sort_by': 'popularity',
                'language': 'en'
            }
            
            # Add the specific query parameter (q or qintitle)
            params[param_name] = param_value
            
            logger.info(f"Executing news query: {query_name} with {param_name}='{param_value}'")
            # Get articles
            articles = news_api.get_everything(**params)
            
            # Process articles
            results[query_name] = _process_articles(articles, query_name)
        
        return results
    except Exception as e:
        logger.error(f"Error fetching Apple news: {str(e)}")
        return {}

def get_alphabet_news():
    """Get news specifically about Alphabet/Google focusing on factors affecting performance"""
    try:
        logger.info("FUNCTION CALL: get_alphabet_news()")
        
        # Calculate date 3 days ago in YYYY-MM-DD format
        three_days_ago = (datetime.now() - timedelta(days=3)).strftime('%Y-%m-%d')
        
        # Search queries using different parameters
        queries = [
            {'param': 'q', 'value': 'Alphabet OR Google OR GOOGL OR GOOG', 'name': 'alphabet_general'},
            {'param': 'q', 'value': 'Google Search OR advertising revenue', 'name': 'google_search'},
            {'param': 'q', 'value': 'Google Cloud OR GCP', 'name': 'google_cloud'},
            {'param': 'q', 'value': 'Google YouTube OR YouTube revenue', 'name': 'google_youtube'},
            {'param': 'q', 'value': 'Google AI OR artificial intelligence', 'name': 'google_ai'},
            {'param': 'q', 'value': 'Google Android OR Pixel', 'name': 'google_android'},
            {'param': 'q', 'value': 'Google antitrust OR regulatory', 'name': 'google_regulatory'},
            {'param': 'qintitle', 'value': 'Google OR Alphabet', 'name': 'alphabet_headline'},
            {'param': 'q', 'value': 'Google AND tarrifs', 'name': 'google_tarrifs'},
            {'param': 'q', 'value': 'Google AND China', 'name': 'google_china'},
            {'param': 'q', 'value': 'waymo', 'name': 'google_waymo'},
            {'param': 'q', 'value': 'google AND self-driving', 'name': 'google_autonomous'},
            {'param': 'q', 'value': 'google gemini', 'name': 'gemini'},

        ]
        
        # Store results for each query
        results = {}
        
        # Execute each search and store results
        for query in queries:
            param_name = query['param']
            param_value = query['value']
            query_name = query['name']
            
            # Prepare parameters for this specific search
            params = {
                'from_param': three_days_ago,
                'sort_by': 'popularity',
                'language': 'en'
            }
            
            # Add the specific query parameter (q or qintitle)
            params[param_name] = param_value
            
            logger.info(f"Executing news query: {query_name} with {param_name}='{param_value}'")
            # Get articles
            articles = news_api.get_everything(**params)
            
            # Process articles
            results[query_name] = _process_articles(articles, query_name)
        
        return results
    except Exception as e:
        logger.error(f"Error fetching Alphabet/Google news: {str(e)}")
        return {}

def get_amazon_news():
    """Get news specifically about Amazon focusing on factors affecting performance"""
    try:
        logger.info("FUNCTION CALL: get_amazon_news()")
        
        # Calculate date 3 days ago in YYYY-MM-DD format
        three_days_ago = (datetime.now() - timedelta(days=3)).strftime('%Y-%m-%d')
        
        # Search queries using different parameters
        queries = [
            {'param': 'q', 'value': 'Amazon OR AMZN', 'name': 'amazon_general'},
            {'param': 'q', 'value': 'Amazon e-commerce OR retail OR sales', 'name': 'amazon_ecommerce'},
            {'param': 'q', 'value': 'Amazon AWS OR cloud services', 'name': 'amazon_aws'},
            {'param': 'q', 'value': 'Amazon Prime OR membership', 'name': 'amazon_prime'},
            {'param': 'q', 'value': 'Amazon logistics OR fulfillment OR delivery', 'name': 'amazon_logistics'},
            {'param': 'q', 'value': 'Amazon advertising OR ad business', 'name': 'amazon_advertising'},
            {'param': 'qintitle', 'value': 'Amazon', 'name': 'amazon_headline'},
        ]
        
        # Store results for each query
        results = {}
        
        # Execute each search and store results
        for query in queries:
            param_name = query['param']
            param_value = query['value']
            query_name = query['name']
            
            # Prepare parameters for this specific search
            params = {
                'from_param': three_days_ago,
                'sort_by': 'popularity',
                'language': 'en'
            }
            
            # Add the specific query parameter (q or qintitle)
            params[param_name] = param_value
            
            logger.info(f"Executing news query: {query_name} with {param_name}='{param_value}'")
            # Get articles
            articles = news_api.get_everything(**params)
            
            # Process articles
            results[query_name] = _process_articles(articles, query_name)
        
        return results
    except Exception as e:
        logger.error(f"Error fetching Amazon news: {str(e)}")
        return {}

def get_meta_news():
    """Get news specifically about Meta/Facebook focusing on factors affecting performance"""
    try:
        logger.info("FUNCTION CALL: get_meta_news()")
        
        # Calculate date 3 days ago in YYYY-MM-DD format
        three_days_ago = (datetime.now() - timedelta(days=3)).strftime('%Y-%m-%d')
        
        # Search queries using different parameters
        queries = [
            {'param': 'q', 'value': 'Meta OR Facebook OR META', 'name': 'meta_general'},
            {'param': 'q', 'value': 'Meta advertising OR ad revenue', 'name': 'meta_advertising'},
            {'param': 'q', 'value': 'Meta user growth OR engagement', 'name': 'meta_users'},
            {'param': 'q', 'value': 'Meta metaverse OR Reality Labs', 'name': 'meta_metaverse'},
            {'param': 'q', 'value': 'Meta Instagram OR WhatsApp', 'name': 'meta_platforms'},
            {'param': 'q', 'value': 'Meta regulatory OR antitrust', 'name': 'meta_regulatory'},
            {'param': 'qintitle', 'value': 'Meta OR Facebook', 'name': 'meta_headline'},
        ]
        
        # Store results for each query
        results = {}
        
        # Execute each search and store results
        for query in queries:
            param_name = query['param']
            param_value = query['value']
            query_name = query['name']
            
            # Prepare parameters for this specific search
            params = {
                'from_param': three_days_ago,
                'sort_by': 'popularity',
                'language': 'en'
            }
            
            # Add the specific query parameter (q or qintitle)
            params[param_name] = param_value
            
            logger.info(f"Executing news query: {query_name} with {param_name}='{param_value}'")
            # Get articles
            articles = news_api.get_everything(**params)
            
            # Process articles
            results[query_name] = _process_articles(articles, query_name)
        
        return results
    except Exception as e:
        logger.error(f"Error fetching Meta news: {str(e)}")
        return {}

def get_tesla_news():
    """Get news specifically about Tesla focusing on factors affecting performance"""
    try:
        logger.info("FUNCTION CALL: get_tesla_news()")
        
        # Calculate date 3 days ago in YYYY-MM-DD format
        three_days_ago = (datetime.now() - timedelta(days=3)).strftime('%Y-%m-%d')
        
        # Search queries using different parameters
        queries = [
            {'param': 'q', 'value': 'Tesla OR TSLA', 'name': 'tesla_general'},
            {'param': 'q', 'value': 'Tesla production OR deliveries OR sales', 'name': 'tesla_production'},
            {'param': 'q', 'value': 'Tesla factories OR manufacturing OR gigafactory', 'name': 'tesla_manufacturing'},
            {'param': 'q', 'value': 'Tesla FSD OR Full Self-Driving OR autonomous', 'name': 'tesla_autonomous'},
            {'param': 'q', 'value': 'Tesla energy OR solar OR battery', 'name': 'tesla_energy'},
            {'param': 'q', 'value': 'Elon Musk Tesla', 'name': 'tesla_musk'},
            {'param': 'qintitle', 'value': 'Tesla', 'name': 'tesla_headline'},
        ]
        
        # Store results for each query
        results = {}
        
        # Execute each search and store results
        for query in queries:
            param_name = query['param']
            param_value = query['value']
            query_name = query['name']
            
            # Prepare parameters for this specific search
            params = {
                'from_param': three_days_ago,
                'sort_by': 'popularity',
                'language': 'en'
            }
            
            # Add the specific query parameter (q or qintitle)
            params[param_name] = param_value
            
            logger.info(f"Executing news query: {query_name} with {param_name}='{param_value}'")
            # Get articles
            articles = news_api.get_everything(**params)
            
            # Process articles
            results[query_name] = _process_articles(articles, query_name)
        
        return results
    except Exception as e:
        logger.error(f"Error fetching Tesla news: {str(e)}")
        return {}