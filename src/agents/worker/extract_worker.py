"""
Extract Worker Agent - Handles data extraction tasks
"""
import asyncio
import sys
from pathlib import Path

# Add src to path
sys.path.insert(0, str(Path(__file__).parent.parent.parent))

from agents.worker.base_worker import BaseWorker
from integrations.vibe_sqlite_client import VibeCard
from models.task import TaskType


class ExtractWorker(BaseWorker):
    """
    Extract Worker specializes in extracting pricing and feature data
    Uses web scraping to gather detailed information
    """
    
    def __init__(self):
        super().__init__(
            worker_name="Extract Worker",
            task_types=[TaskType.EXTRACT]
        )
        
    async def execute_task(self, card: VibeCard) -> str:
        """Execute data extraction"""
        # Extract market from title
        market = self.extract_market(card.title)
        
        # Determine what to extract
        if "pricing" in card.title.lower():
            return await self.extract_pricing(market)
        elif "features" in card.title.lower():
            return await self.extract_features(market)
        else:
            return await self.extract_general_data(market)
            
    def extract_market(self, title: str) -> str:
        """Extract market name from title"""
        # Title format: "[SUBTASK] Extract pricing data for Germany"
        parts = title.split(" for ")
        if len(parts) > 1:
            return parts[-1].strip()
        return "Unknown Market"
        
    async def extract_pricing(self, market: str) -> str:
        """Extract pricing information"""
        print(f"   Extracting pricing data for: {market}")
        
        # Simulate extraction delay
        await asyncio.sleep(2)
        
        # Mock pricing data (in real implementation, use Manus.im for scraping)
        pricing_data = self.mock_pricing_data(market)
        
        result = f"**Pricing Analysis - {market}**\n\n"
        for item in pricing_data:
            result += f"**{item['competitor']}**\n"
            result += f"- Base Price: {item['base_price']}\n"
            result += f"- Premium Price: {item['premium_price']}\n"
            result += f"- Billing: {item['billing']}\n"
            result += f"- Free Trial: {item['free_trial']}\n\n"
            
        return result
        
    async def extract_features(self, market: str) -> str:
        """Extract feature information"""
        print(f"   Extracting feature data for: {market}")
        
        # Simulate extraction delay
        await asyncio.sleep(2)
        
        # Mock feature data
        feature_data = self.mock_feature_data(market)
        
        result = f"**Feature Comparison - {market}**\n\n"
        for item in feature_data:
            result += f"**{item['competitor']}**\n"
            result += f"Key Features:\n"
            for feature in item['features']:
                result += f"  - {feature}\n"
            result += f"\n"
            
        return result
        
    async def extract_general_data(self, market: str) -> str:
        """Extract general market data"""
        print(f"   Extracting general data for: {market}")
        await asyncio.sleep(2)
        return f"General market data extracted for {market}"
        
    def mock_pricing_data(self, market: str) -> list[dict]:
        """Mock pricing data"""
        return [
            {
                "competitor": "Competitor 1",
                "base_price": "$29/month",
                "premium_price": "$99/month",
                "billing": "Monthly or Annual",
                "free_trial": "14 days"
            },
            {
                "competitor": "Competitor 2",
                "base_price": "$19/month",
                "premium_price": "$79/month",
                "billing": "Monthly only",
                "free_trial": "7 days"
            },
            {
                "competitor": "Competitor 3",
                "base_price": "$39/month",
                "premium_price": "$129/month",
                "billing": "Annual discount available",
                "free_trial": "30 days"
            }
        ]
        
    def mock_feature_data(self, market: str) -> list[dict]:
        """Mock feature data"""
        return [
            {
                "competitor": "Competitor 1",
                "features": [
                    "Real-time tracking",
                    "Mobile app (iOS/Android)",
                    "API access",
                    "24/7 support",
                    "Advanced analytics"
                ]
            },
            {
                "competitor": "Competitor 2",
                "features": [
                    "Cloud-based platform",
                    "Integration with major tools",
                    "Custom reporting",
                    "Team collaboration",
                    "Data export"
                ]
            },
            {
                "competitor": "Competitor 3",
                "features": [
                    "AI-powered insights",
                    "Multi-language support",
                    "White-label option",
                    "Dedicated account manager",
                    "SLA guarantee"
                ]
            }
        ]


async def main():
    """Test the extract worker"""
    worker = ExtractWorker()
    await worker.initialize()
    await worker.start()


if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("\n[Extract Worker] Stopped by user")
