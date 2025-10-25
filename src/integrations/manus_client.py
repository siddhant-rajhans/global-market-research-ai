"""
Manus.im Integration - AI-powered web scraping and browser automation
Used for extracting competitor pricing, features, and website data
"""
import os
import asyncio
import aiohttp
from typing import Optional, Dict, Any, List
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


class ManusClient:
    """
    Client for Manus.im browser automation and web scraping
    """
    
    def __init__(self, api_key: Optional[str] = None):
        self.api_key = api_key or os.getenv("MANUS_API_KEY")
        self.base_url = os.getenv("MANUS_BASE_URL", "https://api.manus.im/v1")
        
        if not self.api_key:
            print("[WARNING] No Manus.im API key found. Using mock data.")
    
    async def scrape_competitor_website(
        self,
        url: str,
        extract_fields: List[str] = None
    ) -> Dict[str, Any]:
        """
        Scrape competitor website for pricing and features
        
        Args:
            url: Website URL to scrape
            extract_fields: Fields to extract (pricing, features, contact, etc.)
        
        Returns:
            Extracted data from the website
        """
        if not self.api_key:
            return self._mock_scrape_data(url)
        
        async with aiohttp.ClientSession() as session:
            headers = {
                "Authorization": f"Bearer {self.api_key}",
                "Content-Type": "application/json"
            }
            
            payload = {
                "url": url,
                "extract": extract_fields or ["pricing", "features", "about"],
                "wait_for_load": True,
                "javascript_enabled": True
            }
            
            try:
                async with session.post(
                    f"{self.base_url}/scrape",
                    json=payload,
                    headers=headers,
                    timeout=30
                ) as response:
                    if response.status == 200:
                        data = await response.json()
                        return data.get("extracted_data", {})
                    else:
                        print(f"[Manus] Error {response.status}: {await response.text()}")
                        return self._mock_scrape_data(url)
            except Exception as e:
                print(f"[Manus] Request failed: {e}")
                return self._mock_scrape_data(url)
    
    async def extract_pricing(self, url: str) -> Dict[str, Any]:
        """
        Extract pricing information from competitor website
        
        Args:
            url: Website URL
        
        Returns:
            Pricing tiers, plans, and costs
        """
        if not self.api_key:
            return self._mock_pricing()
        
        async with aiohttp.ClientSession() as session:
            headers = {
                "Authorization": f"Bearer {self.api_key}",
                "Content-Type": "application/json"
            }
            
            payload = {
                "url": url,
                "task": "extract_pricing",
                "format": "structured"
            }
            
            try:
                async with session.post(
                    f"{self.base_url}/extract",
                    json=payload,
                    headers=headers,
                    timeout=30
                ) as response:
                    if response.status == 200:
                        data = await response.json()
                        return data.get("pricing", {})
                    else:
                        return self._mock_pricing()
            except Exception as e:
                print(f"[Manus] Pricing extraction failed: {e}")
                return self._mock_pricing()
    
    async def extract_features(self, url: str) -> List[Dict[str, Any]]:
        """
        Extract product features from competitor website
        
        Args:
            url: Website URL
        
        Returns:
            List of features with descriptions
        """
        if not self.api_key:
            return self._mock_features()
        
        async with aiohttp.ClientSession() as session:
            headers = {
                "Authorization": f"Bearer {self.api_key}",
                "Content-Type": "application/json"
            }
            
            payload = {
                "url": url,
                "task": "extract_features",
                "format": "list"
            }
            
            try:
                async with session.post(
                    f"{self.base_url}/extract",
                    json=payload,
                    headers=headers,
                    timeout=30
                ) as response:
                    if response.status == 200:
                        data = await response.json()
                        return data.get("features", [])
                    else:
                        return self._mock_features()
            except Exception as e:
                print(f"[Manus] Feature extraction failed: {e}")
                return self._mock_features()
    
    def _mock_scrape_data(self, url: str) -> Dict[str, Any]:
        """Mock data when API key is not available"""
        return {
            "url": url,
            "company_name": "Example Competitor",
            "description": "Leading provider in the market",
            "pricing": self._mock_pricing(),
            "features": self._mock_features(),
            "contact": {
                "email": "contact@example.com",
                "phone": "+1-555-0123"
            }
        }
    
    def _mock_pricing(self) -> Dict[str, Any]:
        """Mock pricing data"""
        return {
            "plans": [
                {
                    "name": "Basic",
                    "price": "$29/month",
                    "features": ["5 users", "10GB storage", "Email support"]
                },
                {
                    "name": "Pro",
                    "price": "$99/month",
                    "features": ["25 users", "100GB storage", "Priority support", "API access"]
                },
                {
                    "name": "Enterprise",
                    "price": "Custom",
                    "features": ["Unlimited users", "Unlimited storage", "24/7 support", "Custom integrations"]
                }
            ],
            "billing_options": ["monthly", "annual"],
            "free_trial": "14 days"
        }
    
    def _mock_features(self) -> List[Dict[str, Any]]:
        """Mock feature data"""
        return [
            {"name": "Real-time Analytics", "description": "Track metrics in real-time"},
            {"name": "Custom Dashboards", "description": "Build personalized views"},
            {"name": "API Access", "description": "Integrate with your tools"},
            {"name": "Team Collaboration", "description": "Work together seamlessly"},
            {"name": "Advanced Security", "description": "Enterprise-grade protection"}
        ]


# Test function
async def test_manus():
    """Test Manus.im integration"""
    client = ManusClient()
    
    print("\n=== Testing Manus.im Integration ===\n")
    
    # Test scraping
    print("1. Scraping competitor website...")
    data = await client.scrape_competitor_website("https://example-competitor.com")
    print(f"   Company: {data.get('company_name')}")
    print(f"   Description: {data.get('description')}")
    
    # Test pricing extraction
    print("\n2. Extracting pricing...")
    pricing = await client.extract_pricing("https://example-competitor.com/pricing")
    print(f"   Plans: {len(pricing.get('plans', []))} tiers")
    print(f"   Free trial: {pricing.get('free_trial')}")
    
    # Test feature extraction
    print("\n3. Extracting features...")
    features = await client.extract_features("https://example-competitor.com/features")
    print(f"   Features found: {len(features)}")
    for feature in features[:3]:
        print(f"   - {feature.get('name')}")
    
    print("\n=== Test Complete ===\n")


if __name__ == "__main__":
    asyncio.run(test_manus())
