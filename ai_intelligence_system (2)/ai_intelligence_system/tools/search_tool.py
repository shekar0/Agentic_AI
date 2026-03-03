import requests
import os
from crewai.tools import tool

@tool
def search_ai_news(query: str):
    """Search AI-related news"""
    api_key = os.getenv('NEWS_API_KEY')
    
    if not api_key:
        return "ERROR: NEWS_API_KEY not found in .env file"
    
    url = f"https://newsapi.org/v2/everything?q={query}&language=en&sortBy=publishedAt&apiKey={api_key}"
    
    try:
        response = requests.get(url, timeout=10)
        data = response.json()
        
        # Check for API errors
        if data.get("status") == "error":
            error_msg = data.get("message", "Unknown error")
            print(f"NewsAPI Error: {error_msg}")
            return f"Search failed: {error_msg}"
        
        if response.status_code != 200:
            return f"HTTP Error {response.status_code}: {response.text}"
        
        results = []
        articles = data.get("articles", [])
        
        if not articles:
            return "No articles found for the query"
        
        for article in articles[:10]:  # Limit to top 10
            results.append(
                f"Title: {article.get('title', 'N/A')}\n"
                f"Description: {article.get('description', 'N/A')}\n"
                f"URL: {article.get('url', 'N/A')}\n"
                f"Published: {article.get('publishedAt', 'N/A')}\n"
            )

        return "\n\n".join(results) if results else "No valid articles found"
        
    except requests.exceptions.RequestException as e:
        return f"Request failed: {str(e)}"
    except Exception as e:
        return f"Error processing response: {str(e)}"