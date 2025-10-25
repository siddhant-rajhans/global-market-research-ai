"""
Manager Agent - Orchestrates the entire research workflow
"""
import asyncio
import sys
from pathlib import Path
from typing import List, Optional
from datetime import datetime

# Add src to path
sys.path.insert(0, str(Path(__file__).parent.parent.parent))

from integrations.vibe_sqlite_client import VibeSQLiteClient, VibeCard
from models.task import Task, TaskType, TaskStatus, ParsedRequest, SubtaskPlan


class ManagerAgent:
    """
    Manager Agent orchestrates the research workflow
    - Watches for new cards in Vibe Kanban
    - Parses user requests
    - Creates subtasks
    - Monitors completion
    - Generates final reports
    """
    
    def __init__(self):
        self.client: Optional[VibeSQLiteClient] = None
        self.active_tasks: dict = {}
        self.processed_cards: set = set()  # Track processed card IDs
        self.running = False
        
    async def initialize(self):
        """Initialize the manager agent"""
        print("[INFO] Initializing Manager Agent...")
        self.client = VibeSQLiteClient()
        await self.client.initialize()
        print("[INFO] Manager Agent ready")
        
    async def start(self):
        """Start the manager agent main loop"""
        print("\n" + "="*60)
        print("MANAGER AGENT STARTED")
        print("="*60)
        print("\n[INFO] Watching for new research requests in Vibe Kanban...")
        print("[INFO] Create a card in 'To Do' column to start research\n")
        
        self.running = True
        
        # Process any existing todo cards that haven't been processed yet
        print("[INFO] Checking for existing unprocessed cards...")
        existing_cards = await self.client.get_cards(status="todo")
        for card in existing_cards:
            # Skip if already processed or is a subtask
            if card.id not in self.processed_cards and not card.title.startswith("[SUBTASK]"):
                print(f"[INFO] Found unprocessed card: {card.title}")
                await self.handle_new_request(card)
        
        print("\n[INFO] Now watching for new cards...\n")
        
        # Start watching for new cards
        await self.client.watch_new_cards(
            callback=self.handle_new_request,
            status="todo",
            interval=5
        )
        
    async def stop(self):
        """Stop the manager agent"""
        print("\n[INFO] Stopping Manager Agent...")
        self.running = False
        
    async def handle_new_request(self, card: VibeCard):
        """Handle a new research request from user"""
        # Skip if already processed or currently being processed
        if card.id in self.processed_cards or card.id in self.active_tasks:
            return
            
        # Skip subtasks (they are handled by workers)
        if card.title.startswith("[SUBTASK]"):
            return
            
        # Mark as being processed
        self.processed_cards.add(card.id)
        
        print("\n" + "="*60)
        print(f"[NEW REQUEST] {card.title}")
        print("="*60)
        
        try:
            # Move to "In Progress"
            await self.client.move_card(card.id, "inprogress")
            await self.client.add_comment(
                card.id,
                "[MANAGER] Request received. Analyzing..."
            )
            
            # Parse the request
            print("[INFO] Parsing request...")
            parsed = self.parse_request(card)
            print(f"   Product: {parsed.product}")
            print(f"   Markets: {', '.join(parsed.markets)}")
            print(f"   Requirements: {', '.join(parsed.specific_requirements)}")
            
            # Create subtasks
            print("\n[INFO] Creating subtasks...")
            subtasks = self.create_subtask_plan(parsed)
            print(f"   Generated {len(subtasks.subtasks)} subtasks")
            
            # Create subtask cards
            subtask_cards = []
            for i, subtask in enumerate(subtasks.subtasks, 1):
                print(f"   {i}. {subtask['title']}")
                
                card_obj = await self.client.create_card(
                    title=f"[SUBTASK] {subtask['title']}",
                    description=f"{subtask['description']}\n\n[Parent Task: {card.id}]\n[Type: {subtask['type']}]",
                    status="todo"
                )
                subtask_cards.append(card_obj)
            
            # Update main card
            await self.client.add_comment(
                card.id,
                f"[MANAGER] Created {len(subtask_cards)} subtasks. Workers will process them now."
            )
            
            # Track this task
            self.active_tasks[card.id] = {
                "main_card": card,
                "parsed": parsed,
                "subtask_cards": subtask_cards,
                "started_at": datetime.now()
            }
            
            print(f"\n[SUCCESS] Research workflow initiated for: {card.title}")
            print(f"   Subtasks created: {len(subtask_cards)}")
            print(f"   Waiting for workers to complete subtasks...\n")
            
            # Start monitoring subtasks
            asyncio.create_task(self.monitor_subtasks(card.id))
            
        except Exception as e:
            print(f"[ERROR] Error handling request: {e}")
            await self.client.add_comment(
                card.id,
                f"[ERROR] {str(e)}"
            )
            await self.client.move_card(card.id, "todo")
            
    def parse_request(self, card: VibeCard) -> ParsedRequest:
        """Parse user request from card"""
        # Simple parsing for now - can be enhanced with NLP later
        text = f"{card.title} {card.description}".lower()
        
        # Extract markets (countries/languages)
        markets = []
        market_keywords = {
            "germany": "Germany",
            "german": "Germany",
            "japan": "Japan",
            "japanese": "Japan",
            "france": "France",
            "french": "France",
            "spain": "Spain",
            "spanish": "Spain",
            "italy": "Italy",
            "italian": "Italy",
            "china": "China",
            "chinese": "China",
            "india": "India",
            "uk": "United Kingdom",
            "united kingdom": "United Kingdom",
        }
        
        for keyword, market in market_keywords.items():
            if keyword in text:
                if market not in markets:
                    markets.append(market)
        
        # Default to one market if none found
        if not markets:
            markets = ["United States"]
        
        # Extract product/service
        product = card.title
        if "research" in product.lower():
            # Remove "research" and clean up
            product = product.lower().replace("research", "").strip()
        
        # Extract requirements
        specific_requirements = []
        if "pricing" in text:
            specific_requirements.append("pricing")
        if "feature" in text:
            specific_requirements.append("features")
        if "competitor" in text:
            specific_requirements.append("competitors")
        
        # Default requirements if none found
        if not specific_requirements:
            specific_requirements = ["competitors", "pricing", "features"]
        
        return ParsedRequest(
            raw_text=f"{card.title}\n{card.description}",
            product=product,
            markets=markets,
            specific_requirements=specific_requirements
        )
        
    def create_subtask_plan(self, parsed: ParsedRequest) -> SubtaskPlan:
        """Create a plan of subtasks based on parsed request"""
        subtasks = []
        
        # Create subtasks for each market
        for market in parsed.markets:
            # 1. Search for competitors
            subtasks.append(Task(
                id=f"task_{datetime.now().timestamp()}_{len(subtasks)}",
                title=f"Search competitors in {market}",
                description=f"Find companies offering {parsed.product} in {market}",
                type=TaskType.SEARCH,
                status=TaskStatus.TODO,
                market=market,
                product=parsed.product
            ))
            
            # 2. Extract pricing (if needed)
            if "pricing" in parsed.specific_requirements:
                subtasks.append(Task(
                    id=f"task_{datetime.now().timestamp()}_{len(subtasks)}",
                    title=f"Extract pricing data for {market}",
                    description=f"Scrape pricing information from competitor websites in {market}",
                    type=TaskType.EXTRACT,
                    status=TaskStatus.TODO,
                    market=market
                ))
            
            # 3. Compare features (if needed)
            if "features" in parsed.specific_requirements:
                subtasks.append(Task(
                    id=f"task_{datetime.now().timestamp()}_{len(subtasks)}",
                    title=f"Compare features for {market}",
                    description=f"Extract and compare product features in {market}",
                    type=TaskType.EXTRACT,
                    status=TaskStatus.TODO,
                    market=market
                ))
        
        # 4. Final synthesis task
        subtasks.append(Task(
            id=f"task_{datetime.now().timestamp()}_{len(subtasks)}",
            title="Synthesize final report",
            description=f"Combine all data into comprehensive market research report",
            type=TaskType.SYNTHESIZE,
            status=TaskStatus.TODO,
            markets=parsed.markets
        ))
        
        return SubtaskPlan(
            main_task_id="",
            subtasks=[task.to_dict() for task in subtasks],
            estimated_duration=len(subtasks) * 300
        )
        
    async def monitor_subtasks(self, main_card_id: str):
        """Monitor subtasks and generate report when all complete"""
        print(f"[INFO] Monitoring subtasks for {main_card_id}...")
        
        task_data = self.active_tasks.get(main_card_id)
        if not task_data:
            return
            
        subtask_cards = task_data["subtask_cards"]
        
        # Poll for completion
        while self.running:
            await asyncio.sleep(10)  # Check every 10 seconds
            
            # Check if all subtasks are done
            completed = 0
            for subtask_card in subtask_cards:
                # Refresh card data
                updated_card = await self.client.get_card_by_id(subtask_card.id)
                if updated_card and updated_card.status == "done":
                    completed += 1
            
            progress = completed / len(subtask_cards) * 100
            print(f"   Progress: {completed}/{len(subtask_cards)} subtasks complete ({progress:.0f}%)")
            
            if completed == len(subtask_cards):
                print(f"\n[SUCCESS] All subtasks completed for {main_card_id}")
                await self.generate_final_report(main_card_id)
                break
                
    async def generate_final_report(self, main_card_id: str):
        """Generate final research report"""
        print(f"\n[INFO] Generating final report for {main_card_id}...")
        
        task_data = self.active_tasks.get(main_card_id)
        if not task_data:
            return
            
        main_card = task_data["main_card"]
        subtask_cards = task_data["subtask_cards"]
        parsed = task_data["parsed"]
        
        # Create comprehensive report
        report = "# Market Research Report\n\n"
        report += f"**Product/Service:** {parsed.product}\n"
        report += f"**Target Markets:** {', '.join(parsed.markets)}\n"
        report += f"**Research Type:** Competitive Analysis\n"
        report += f"**Completed:** {datetime.now().strftime('%Y-%m-%d %H:%M')}\n\n"
        report += "---\n\n"
        
        report += "## Executive Summary\n\n"
        report += f"This comprehensive market research analyzed **{parsed.product}** "
        report += f"across {len(parsed.markets)} target market(s): {', '.join(parsed.markets)}.\n\n"
        
        report += "## Subtasks Completed\n\n"
        report += f"Total subtasks: **{len(subtask_cards)}** (All completed ✓)\n\n"
        
        for i, subtask in enumerate(subtask_cards, 1):
            # Remove [SUBTASK] prefix for cleaner display
            task_title = subtask.title.replace("[SUBTASK] ", "")
            report += f"{i}. {task_title}\n"
        
        report += "\n"
        report += "## Research Findings\n\n"
        report += "All research subtasks have been completed successfully. "
        report += "Detailed findings have been collected for:\n\n"
        
        # Categorize subtasks
        search_tasks = [s for s in subtask_cards if "search" in s.title.lower()]
        pricing_tasks = [s for s in subtask_cards if "pricing" in s.title.lower()]
        feature_tasks = [s for s in subtask_cards if "feature" in s.title.lower() or "compare" in s.title.lower()]
        synthesis_tasks = [s for s in subtask_cards if "synthesize" in s.title.lower()]
        
        if search_tasks:
            report += f"- **Competitor Analysis**: {len(search_tasks)} market(s) analyzed\n"
        if pricing_tasks:
            report += f"- **Pricing Research**: {len(pricing_tasks)} pricing model(s) documented\n"
        if feature_tasks:
            report += f"- **Feature Comparison**: {len(feature_tasks)} feature set(s) compared\n"
        if synthesis_tasks:
            report += f"- **Final Synthesis**: Comprehensive report generated\n"
        
        report += "\n## Next Steps\n\n"
        report += "1. Review detailed findings in each subtask card\n"
        report += "2. Validate research data with stakeholders\n"
        report += "3. Develop market entry strategy based on insights\n"
        report += "4. Create competitive positioning recommendations\n"
        
        report += f"\n---\n*Research completed by AI Market Research Team on {datetime.now().strftime('%Y-%m-%d')}*\n"
        
        # Post report to main card
        await self.client.add_comment(main_card_id, report)
        
        # Move to Done
        await self.client.move_card(main_card_id, "done")
        
        print("[SUCCESS] Final report generated and posted")
        print("   Card moved to 'Done' column\n")
        
        # Cleanup
        del self.active_tasks[main_card_id]


async def main():
    """Run the manager agent"""
    agent = ManagerAgent()
    await agent.initialize()
    
    try:
        await agent.start()
    except KeyboardInterrupt:
        print("\n\n[WARNING] Interrupted by user")
        await agent.stop()
    except Exception as e:
        print(f"\n[ERROR] {e}")
        import traceback
        traceback.print_exc()


if __name__ == "__main__":
    asyncio.run(main())
