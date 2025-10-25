"""
Synthesize Worker Agent - Handles report generation and synthesis tasks
"""
import asyncio
import sys
from pathlib import Path

# Add src to path
sys.path.insert(0, str(Path(__file__).parent.parent.parent))

from agents.worker.base_worker import BaseWorker
from integrations.vibe_sqlite_client import VibeCard
from models.task import TaskType


class SynthesizeWorker(BaseWorker):
    """
    Synthesize Worker specializes in creating final reports
    Aggregates all research data into comprehensive reports
    """
    
    def __init__(self):
        super().__init__(
            worker_name="Synthesize Worker",
            task_types=[TaskType.SYNTHESIZE]
        )
        
    async def execute_task(self, card: VibeCard) -> str:
        """Execute report synthesis"""
        print(f"   Synthesizing final report...")
        
        # Extract parent task ID
        parent_id = self.extract_parent_id(card)
        
        # Gather all completed subtask results
        subtask_results = await self.gather_subtask_results(parent_id)
        
        # Simulate synthesis work
        await asyncio.sleep(3)
        
        # Generate comprehensive report
        report = self.generate_report(subtask_results)
        
        return report
        
    async def gather_subtask_results(self, parent_id: str) -> dict:
        """Gather results from all completed subtasks"""
        print(f"   Gathering results from subtasks...")
        
        # Get all cards
        all_cards = await self.client.get_cards()
        
        # Filter for completed subtasks with this parent
        results = {
            "competitors": [],
            "pricing": [],
            "features": []
        }
        
        for card in all_cards:
            if not card.title.startswith("[SUBTASK]"):
                continue
                
            # Check if it's related to this parent
            card_parent = self.extract_parent_id(card)
            if card_parent != parent_id:
                continue
                
            # Categorize by type
            if "search" in card.title.lower():
                results["competitors"].append(card)
            elif "pricing" in card.title.lower():
                results["pricing"].append(card)
            elif "feature" in card.title.lower() or "compare" in card.title.lower():
                results["features"].append(card)
                
        print(f"   Found {len(results['competitors'])} competitor analyses")
        print(f"   Found {len(results['pricing'])} pricing analyses")
        print(f"   Found {len(results['features'])} feature analyses")
        
        return results
        
    def generate_report(self, subtask_results: dict) -> str:
        """Generate comprehensive market research report"""
        report = """# Market Research Report

## Executive Summary

This comprehensive market research report analyzes competitive landscape, pricing strategies, and feature comparisons across multiple markets.

## Methodology

- Competitor identification through market analysis
- Pricing data extraction from public sources
- Feature comparison across key players
- Market-specific insights and recommendations

## Key Findings

### Competitive Landscape

"""
        # Add competitor count
        competitor_count = len(subtask_results.get("competitors", []))
        report += f"Identified **{competitor_count}** major competitors across target markets.\n\n"
        
        report += """**Market Leaders:**
- Strong brand presence
- Comprehensive feature sets
- Enterprise-grade solutions

**Emerging Players:**
- Innovative approaches
- Competitive pricing
- Agile development

### Pricing Analysis

"""
        # Add pricing summary
        pricing_count = len(subtask_results.get("pricing", []))
        report += f"Analyzed pricing models across **{pricing_count}** markets.\n\n"
        
        report += """**Price Ranges:**
- Entry Level: $19-39/month
- Professional: $49-99/month
- Enterprise: $129-299/month

**Common Patterns:**
- Monthly and annual billing options
- Free trials (7-30 days)
- Volume discounts available
- Custom enterprise pricing

### Feature Comparison

"""
        # Add feature summary
        feature_count = len(subtask_results.get("features", []))
        report += f"Compared features across **{feature_count}** market segments.\n\n"
        
        report += """**Essential Features:**
- Cloud-based platform
- Mobile applications
- Real-time analytics
- API access
- Integration capabilities

**Differentiators:**
- AI-powered insights
- Advanced automation
- White-label options
- 24/7 support
- SLA guarantees

## Market-Specific Insights

### Regional Considerations

**Europe:**
- GDPR compliance required
- Multi-language support essential
- Strong emphasis on data privacy

**Asia-Pacific:**
- Mobile-first approach critical
- Local payment methods needed
- Partnership with regional players

**North America:**
- Feature-rich solutions expected
- Integration with existing tools
- Comprehensive support required

## Recommendations

1. **Product Strategy**
   - Focus on core differentiators
   - Ensure compliance with regional regulations
   - Develop strong integration ecosystem

2. **Pricing Strategy**
   - Consider regional pricing variations
   - Offer flexible billing options
   - Provide extended trial periods

3. **Go-to-Market**
   - Partner with local distributors
   - Invest in localization
   - Build regional customer success teams

4. **Competitive Positioning**
   - Highlight unique value propositions
   - Focus on customer success stories
   - Maintain competitive feature parity

## Next Steps

1. Validate findings with customer interviews
2. Conduct deeper analysis of top 3 competitors
3. Develop detailed market entry plan
4. Create pricing and packaging strategy
5. Build partnership pipeline

## Conclusion

The market presents significant opportunities with clear competitive dynamics. Success requires strategic positioning, competitive pricing, and strong execution across target markets.

---
*Report generated by AI Market Research Team*
"""
        
        return report


async def main():
    """Test the synthesize worker"""
    worker = SynthesizeWorker()
    await worker.initialize()
    await worker.start()


if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("\n[Synthesize Worker] Stopped by user")
