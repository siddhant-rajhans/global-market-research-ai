"""
Base Worker Agent - Foundation for all worker types
"""
import asyncio
from abc import ABC, abstractmethod
from typing import Optional
from datetime import datetime
import sys
from pathlib import Path

# Add src to path
sys.path.insert(0, str(Path(__file__).parent.parent.parent))

from integrations.vibe_sqlite_client import VibeSQLiteClient, VibeCard
from models.task import Task, TaskType, TaskStatus


class BaseWorker(ABC):
    """
    Base class for all worker agents
    Each worker specializes in a specific task type
    """
    
    def __init__(self, worker_name: str, task_types: list[TaskType]):
        self.worker_name = worker_name
        self.task_types = task_types
        self.client: Optional[VibeSQLiteClient] = None
        self.running = False
        self.processed_tasks: set = set()
        
    async def initialize(self):
        """Initialize the worker agent"""
        print(f"[{self.worker_name}] Initializing...")
        self.client = VibeSQLiteClient()
        await self.client.initialize()
        print(f"[{self.worker_name}] Ready")
        
    async def start(self):
        """Start the worker agent main loop"""
        print(f"\n{'='*60}")
        print(f"{self.worker_name.upper()} STARTED")
        print(f"{'='*60}\n")
        print(f"[{self.worker_name}] Watching for subtasks to process...\n")
        
        self.running = True
        
        # Process any existing subtasks
        await self.process_existing_subtasks()
        
        # Start watching for new subtasks
        await self.watch_subtasks()
        
    async def stop(self):
        """Stop the worker agent"""
        print(f"\n[{self.worker_name}] Stopping...")
        self.running = False
        
    async def process_existing_subtasks(self):
        """Process any existing unprocessed subtasks"""
        print(f"[{self.worker_name}] Checking for existing subtasks...")
        
        # Get all todo cards
        cards = await self.client.get_cards(status="todo")
        
        # Filter for subtasks
        subtasks = [c for c in cards if c.title.startswith("[SUBTASK]")]
        
        if not subtasks:
            print(f"[{self.worker_name}] No existing subtasks found")
            return
            
        print(f"[{self.worker_name}] Found {len(subtasks)} existing subtasks")
        
        for subtask in subtasks:
            # Skip if already processed
            if subtask.id in self.processed_tasks:
                continue
                
            # Check if this worker can handle this subtask
            if self.can_handle(subtask):
                await self.handle_subtask(subtask)
                
    async def watch_subtasks(self):
        """Watch for new subtasks to process"""
        print(f"[{self.worker_name}] Now watching for new subtasks...\n")
        
        await self.client.watch_new_cards(
            callback=self.handle_new_subtask,
            status="todo",
            interval=3
        )
        
    async def handle_new_subtask(self, card: VibeCard):
        """Handle a new subtask card"""
        # Skip if not a subtask
        if not card.title.startswith("[SUBTASK]"):
            return
            
        # Skip if already processed
        if card.id in self.processed_tasks:
            return
            
        # Check if this worker can handle this subtask
        if self.can_handle(card):
            await self.handle_subtask(card)
            
    def can_handle(self, card: VibeCard) -> bool:
        """Check if this worker can handle the given subtask"""
        # Extract task type from card description
        task_type_str = self.extract_task_type(card)
        
        if not task_type_str:
            return False
            
        try:
            task_type = TaskType[task_type_str.upper()]
            return task_type in self.task_types
        except (KeyError, AttributeError):
            return False
            
    def extract_task_type(self, card: VibeCard) -> Optional[str]:
        """Extract task type from card description"""
        if not card.description:
            return None
            
        # Look for [Type: SEARCH] pattern
        import re
        match = re.search(r'\[Type: (\w+)\]', card.description)
        if match:
            return match.group(1)
            
        # Fallback: infer from title
        title_lower = card.title.lower()
        if "search" in title_lower:
            return "SEARCH"
        elif "extract" in title_lower or "pricing" in title_lower:
            return "EXTRACT"
        elif "compare" in title_lower or "features" in title_lower:
            return "SCRAPE"
        elif "synthesize" in title_lower or "report" in title_lower:
            return "SYNTHESIZE"
            
        return None
        
    async def handle_subtask(self, card: VibeCard):
        """Handle a subtask"""
        # Mark as processed
        self.processed_tasks.add(card.id)
        
        print(f"\n{'='*60}")
        print(f"[{self.worker_name}] Processing: {card.title}")
        print(f"{'='*60}")
        
        try:
            # Move to "In Progress"
            await self.client.move_card(card.id, "inprogress")
            await self.client.add_comment(
                card.id,
                f"[{self.worker_name}] Started processing..."
            )
            
            # Extract parent task ID
            parent_id = self.extract_parent_id(card)
            
            # Execute the actual work
            print(f"[{self.worker_name}] Executing task...")
            result = await self.execute_task(card)
            
            # Post result as comment
            await self.client.add_comment(
                card.id,
                f"[{self.worker_name}] Completed\n\n{result}"
            )
            
            # Move to "Done"
            await self.client.move_card(card.id, "done")
            
            print(f"[{self.worker_name}] Task completed successfully")
            print(f"   Result: {result[:100]}..." if len(result) > 100 else f"   Result: {result}")
            
        except Exception as e:
            print(f"[{self.worker_name}] Error processing task: {e}")
            await self.client.add_comment(
                card.id,
                f"[{self.worker_name}] ERROR: {str(e)}"
            )
            await self.client.move_card(card.id, "todo")
            
    def extract_parent_id(self, card: VibeCard) -> Optional[str]:
        """Extract parent task ID from card description"""
        if not card.description:
            return None
            
        import re
        match = re.search(r'\[Parent Task: ([a-f0-9-]+)\]', card.description)
        if match:
            return match.group(1)
            
        return None
        
    @abstractmethod
    async def execute_task(self, card: VibeCard) -> str:
        """
        Execute the actual task work
        Must be implemented by subclasses
        Returns result as string
        """
        pass
