"""
Search Worker Agent - Handles competitor search tasks
"""
import asyncio
import sys
from pathlib import Path

# Add src to path
sys.path.insert(0, str(Path(__file__).parent.parent.parent))

from agents.worker.base_worker import BaseWorker
from integrations.vibe_sqlite_client import VibeCard
from models.task import TaskType


class SearchWorker(BaseWorker):
    """
    Search Worker specializes in finding competitors
    Uses web search to identify top competitors in a market
    """
    
    def __init__(self):
        super().__init__(
            worker_name="Search Worker",
            task_types=[TaskType.SEARCH]
        )
        
    async def execute_task(self, card: VibeCard) -> str:
        """Execute competitor search"""
        # Extract market from title
        market = self.extract_market(card.title)
        product = self.extract_product(card.description)
        
        print(f"   Searching for competitors in: {market}")
        print(f"   Product: {product}")
        
        # Simulate search delay
        await asyncio.sleep(2)
        
        # Mock competitor data (in real implementation, use Manus.im or search API)
        competitors = self.mock_search_competitors(market, product)
        
        # Format result
        result = f"**Competitors in {market}**\n\n"
        for i, comp in enumerate(competitors, 1):
            result += f"{i}. **{comp['name']}**\n"
            result += f"   - Website: {comp['website']}\n"
            result += f"   - Description: {comp['description']}\n\n"
            
        return result
        
    def extract_market(self, title: str) -> str:
        """Extract market name from title"""
        # Title format: "[SUBTASK] Search competitors in Germany"
        parts = title.split(" in ")
        if len(parts) > 1:
            return parts[-1].strip()
        return "Unknown Market"
        
    def extract_product(self, description: str) -> str:
        """Extract product from description"""
        if not description:
            return "Product"
            
        # Simple extraction - first line or first sentence
        lines = description.split('\n')
        if lines:
            return lines[0].strip()
        return "Product"
        
    def mock_search_competitors(self, market: str, product: str) -> list[dict]:
        """Mock competitor search results"""
        # In real implementation, this would call Manus.im or search APIs
        
        competitors_db = {
            "United States": [
                {"name": "Competitor USA 1", "website": "https://example-usa-1.com", "description": "Leading US provider"},
                {"name": "Competitor USA 2", "website": "https://example-usa-2.com", "description": "Fast-growing startup"},
                {"name": "Competitor USA 3", "website": "https://example-usa-3.com", "description": "Enterprise solution"},
            ],
            "Germany": [
                {"name": "Competitor DE 1", "website": "https://example-de-1.com", "description": "German market leader"},
                {"name": "Competitor DE 2", "website": "https://example-de-2.com", "description": "Berlin-based innovator"},
                {"name": "Competitor DE 3", "website": "https://example-de-3.com", "description": "Industrial specialist"},
            ],
            "Japan": [
                {"name": "Competitor JP 1", "website": "https://example-jp-1.com", "description": "Tokyo tech leader"},
                {"name": "Competitor JP 2", "website": "https://example-jp-2.com", "description": "Osaka innovator"},
                {"name": "Competitor JP 3", "website": "https://example-jp-3.com", "description": "Traditional manufacturer"},
            ],
            "France": [
                {"name": "Competitor FR 1", "website": "https://example-fr-1.com", "description": "Paris-based leader"},
                {"name": "Competitor FR 2", "website": "https://example-fr-2.com", "description": "Lyon tech startup"},
                {"name": "Competitor FR 3", "website": "https://example-fr-3.com", "description": "French innovator"},
            ],
            "United Kingdom": [
                {"name": "Competitor UK 1", "website": "https://example-uk-1.com", "description": "London fintech leader"},
                {"name": "Competitor UK 2", "website": "https://example-uk-2.com", "description": "Manchester startup"},
                {"name": "Competitor UK 3", "website": "https://example-uk-3.com", "description": "UK enterprise solution"},
            ]
        }
        
        return competitors_db.get(market, [
            {"name": "Generic Competitor 1", "website": "https://example.com", "description": "Market player"},
            {"name": "Generic Competitor 2", "website": "https://example2.com", "description": "Industry provider"},
        ])


async def main():
    """Test the search worker"""
    worker = SearchWorker()
    await worker.initialize()
    await worker.start()


if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("\n[Search Worker] Stopped by user")
