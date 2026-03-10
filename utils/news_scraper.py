"""
News Scraper Module
Advanced web research for credit analysis
Includes promoter news, sector headwinds, litigation, and regulatory changes
"""
import requests
from bs4 import BeautifulSoup
import re
from datetime import datetime, timedelta
import time

def get_news(company):
    """
    Comprehensive web research for credit analysis
    """
    news_items = []

    # Search queries for different aspects
    queries = [
        f'"{company}" promoter litigation court case',
        f'"{company}" regulatory action RBI SEBI',
        f'"{company}" financial distress default NPA',
        f'"{company}" sector outlook industry trends',
        f'"{company}" management change director resignation',
        f'"{company}" GST default tax evasion',
        f'"{company}" circular trading fraud'
    ]

    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
    }

    for query in queries:
        try:
            # Use DuckDuckGo for search (no API key needed)
            search_url = f"https://duckduckgo.com/html/?q={query}&t=h_&ia=web"
            response = requests.get(search_url, headers=headers, timeout=10)
            soup = BeautifulSoup(response.text, 'html.parser')

            # Extract search results
            results = soup.find_all('a', class_='result__a')
            for result in results[:3]:  # Limit to top 3 per query
                title = result.get_text().strip()
                link = result.get('href')

                # Clean up DuckDuckGo redirect links
                if link and link.startswith('//duckduckgo.com/l/?uddg='):
                    link = link.split('uddg=')[1].split('&')[0]

                if title and len(title) > 20:  # Filter out very short titles
                    # Categorize the news
                    category = categorize_news(title, query)
                    news_items.append(f"[{category}] {title}")

            time.sleep(1)  # Respectful scraping delay

        except Exception as e:
            print(f"Error searching for {query}: {e}")
            continue

    # Remove duplicates and limit to 15 items
    unique_news = list(set(news_items))[:15]

    # Add timestamp
    current_time = datetime.now().strftime("%Y-%m-%d %H:%M")
    unique_news.insert(0, f"Research conducted on {current_time}")

    return unique_news

def categorize_news(title, query):
    """
    Categorize news based on content and search query
    """
    title_lower = title.lower()

    if 'litigation' in query or 'court' in query:
        return "LEGAL"
    elif 'regulatory' in query or 'rbi' in query or 'sebi' in query:
        return "REGULATORY"
    elif 'default' in query or 'npa' in query or 'distress' in query:
        return "FINANCIAL"
    elif 'sector' in query or 'industry' in query:
        return "SECTOR"
    elif 'management' in query or 'director' in query:
        return "GOVERNANCE"
    elif 'gst' in query or 'tax' in query:
        return "TAX"
    elif 'circular' in query or 'fraud' in query:
        return "COMPLIANCE"
    else:
        return "GENERAL"

def get_sector_intelligence(sector):
    """
    Get sector-specific intelligence and headwinds
    """
    sector_news = []

    sector_queries = [
        f'"{sector} sector" outlook 2024 RBI regulations',
        f'"{sector} industry" challenges headwinds risks',
        f'"{sector}" government policy changes impact'
    ]

    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
    }

    for query in sector_queries:
        try:
            search_url = f"https://duckduckgo.com/html/?q={query}&t=h_&ia=web"
            response = requests.get(search_url, headers=headers, timeout=10)
            soup = BeautifulSoup(response.text, 'html.parser')

            results = soup.find_all('a', class_='result__a')
            for result in results[:2]:
                title = result.get_text().strip()
                if title and len(title) > 20:
                    sector_news.append(f"[SECTOR] {title}")

            time.sleep(1)

        except Exception as e:
            continue

    return sector_news[:5]  # Limit to 5 sector insights