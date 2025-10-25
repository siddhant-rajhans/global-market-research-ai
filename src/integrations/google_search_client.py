"""
Google Search API Integration - Find competitors in different markets
Uses Google Custom Search API for competitor discovery
"""
import os
import asyncio
import aiohttp
from typing import Optional, List, Dict, Any
from pathlib import Path


def load_env():
    """Load environment variables from .env file"""
    env_file = Path(__file__).parent.parent.parent / ".env"
    if env_file.exists():
        with open(env_file) as f:
            for line in f:
                line = line.strip()
                if line and not line.startswith('#') and '=' in line:
                    key, value = line.split('=', 1)
                    os.environ[key.strip()] = value.strip()

load_env()


class GoogleSearchClient:
    """
    Client for Google Custom Search API
    Used to find competitors in different markets
    """
    
    def __init__(self, api_key: Optional[str] = None, cx: Optional[str] = None):
        self.api_key = api_key or os.getenv("GOOGLE_SEARCH_API_KEY")
        self.cx = cx or os.getenv("GOOGLE_SEARCH_CX")  # Custom Search Engine ID
        self.base_url = "https://www.googleapis.com/customsearch/v1"
        
        if not self.api_key or not self.cx:
            print("[WARNING] No Google Search API credentials found. Using mock data.")
    
    async def search_competitors(
        self,
        product: str,
        market: str,
        max_results: int = 10
    ) -> List[Dict[str, Any]]:
        """
        Search for competitors in a specific market
        
        Args:
            product: Product type (e.g., "CRM software")
            market: Market/country (e.g., "Germany", "United States")
            max_results: Maximum number of results to return
        
        Returns:
            List of competitor websites with metadata
        """
        if not self.api_key or not self.cx:
            return self._mock_search_results(product, market)
        
        # Build search query
        query = f"{product} companies in {market}"
        
        async with aiohttp.ClientSession() as session:
            params = {
                "key": self.api_key,
                "cx": self.cx,
                "q": query,
                "num": min(max_results, 10),  # Google API limit per request
                "lr": self._get_language_code(market)  # Language restriction
            }
            
            try:
                async with session.get(
                    self.base_url,
                    params=params,
                    timeout=30
                ) as response:
                    if response.status == 200:
                        data = await response.json()
                        return self._parse_search_results(data)
                    else:
                        print(f"[Google Search] Error {response.status}: {await response.text()}")
                        return self._mock_search_results(product, market)
            except Exception as e:
                print(f"[Google Search] Request failed: {e}")
                return self._mock_search_results(product, market)
    
    def _parse_search_results(self, data: Dict[str, Any]) -> List[Dict[str, Any]]:
        """Parse Google Search API response"""
        results = []
        
        for item in data.get("items", []):
            results.append({
                "name": item.get("title", "Unknown"),
                "url": item.get("link", ""),
                "description": item.get("snippet", ""),
                "source": "google_search"
            })
        
        return results
    
    def _get_language_code(self, market: str) -> str:
        """Get language code for market"""
        language_map = {
            "Germany": "lang_de",
            "France": "lang_fr",
            "Spain": "lang_es",
            "Japan": "lang_ja",
            "United States": "lang_en",
            "United Kingdom": "lang_en",
            "China": "lang_zh-CN"
        }
        return language_map.get(market, "lang_en")
    
    def _mock_search_results(self, product: str, market: str) -> List[Dict[str, Any]]:
        """Mock search results when API is not available"""
        competitors_db = {
            "Germany": [
                {
                    "name": f"{product} Leader DE",
                    "url": "https://example-de-1.com",
                    "description": f"Germany's leading {product} provider with 10+ years experience",
                    "source": "mock"
                },
                {
                    "name": f"German {product} Pro",
                    "url": "https://example-de-2.com",
                    "description": f"Innovative {product} solutions for German businesses",
                    "source": "mock"
                },
                {
                    "name": f"DE {product} Solutions",
                    "url": "https://example-de-3.com",
                    "description": f"Trusted {product} platform in Deutschland",
                    "source": "mock"
                }
            ],
            "United States": [
                {
                    "name": f"{product} Corp",
                    "url": "https://example-us-1.com",
                    "description": f"America's top {product} provider",
                    "source": "mock"
                },
                {
                    "name": f"US {product} Leader",
                    "url": "https://example-us-2.com",
                    "description": f"Leading {product} platform in the US",
                    "source": "mock"
                },
                {
                    "name": f"{product} Pro USA",
                    "url": "https://example-us-3.com",
                    "description": f"Enterprise {product} solutions",
                    "source": "mock"
                }
            ]
        }
        
        # Return market-specific or generic results
        return competitors_db.get(market, [
            {
                "name": f"{product} Competitor 1",
                "url": f"https://example-{market.lower().replace(' ', '-')}-1.com",
                "description": f"Leading {product} provider in {market}",
                "source": "mock"
            },
            {
                "name": f"{product} Competitor 2",
                "url": f"https://example-{market.lower().replace(' ', '-')}-2.com",
                "description": f"Popular {product} solution in {market}",
                "source": "mock"
            },
            {
                "name": f"{product} Competitor 3",
                "url": f"https://example-{market.lower().replace(' ', '-')}-3.com",
                "description": f"Trusted {product} platform in {market}",
                "source": "mock"
            }
        ])


# Test function
async def test_google_search():
    """Test Google Search integration"""
    client = GoogleSearchClient()
    
    print("\n=== Testing Google Search API Integration ===\n")
    
    # Test search
    print("1. Searching for competitors...")
    results = await client.search_competitors(
        product="CRM software",
        market="Germany",
        max_results=5
    )
    
    print(f"   Found {len(results)} competitors:\n")
    for i, competitor in enumerate(results, 1):
        print(f"   {i}. {competitor['name']}")
        print(f"      URL: {competitor['url']}")
        print(f"      Description: {competitor['description'][:80]}...")
        print()
    
    print("=== Test Complete ===\n")


if __name__ == "__main__":
    asyncio.run(test_google_search())
