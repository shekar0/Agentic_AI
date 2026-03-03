import requests
import trafilatura
from crewai.tools import tool

@tool
def scrape_url(url: str):
    """Scrape clean content from URL"""
    headers = {"User-Agent": "Mozilla/5.0"}
    response = requests.get(url, headers=headers)

    if response.status_code != 200:
        return "Failed to fetch page"

    return trafilatura.extract(response.text)