"""
Vibe Kanban MCP Client
Based on official Vibe Kanban MCP Server documentation
https://www.vibekanban.com/docs/integrations/vibe-kanban-mcp-server
"""
import asyncio
import json
from typing import List, Dict, Any, Optional, Callable
from dataclasses import dataclass, asdict
from pathlib import Path
from datetime import datetime
import os


@dataclass
class VibeCard:
    """Represents a Vibe Kanban card"""
    id: str
    title: str
    description: str = ""
    column: str = "To Do"
    board_id: str = ""
    comments: List[Dict[str, Any]] = None
    labels: List[str] = None
    assignees: List[str] = None
    created_at: str = ""
    updated_at: str = ""
    
    def __post_init__(self):
        if self.comments is None:
            self.comments = []
        if self.labels is None:
            self.labels = []
        if self.assignees is None:
            self.assignees = []
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary"""
        return asdict(self)


class VibeMCPClient:
    """
    Client for interacting with Vibe Kanban via MCP Server
    
    Configuration is done via vibe.config.json in Vibe Kanban's data directory.
    MCP server runs alongside Vibe Kanban and exposes tools via stdio.
    """
    
    def __init__(
        self,
        vibe_data_dir: str = None,
        board_name: str = "Market Research"
    ):
        """
        Initialize MCP connection to Vibe Kanban
        
        Args:
            vibe_data_dir: Path to Vibe Kanban data directory (where vibe.config.json is)
            board_name: Name of the board to work with
        """
        # Resolve data directory
        if vibe_data_dir:
            self.vibe_data_dir = Path(vibe_data_dir).expanduser()
        else:
            # Default locations
            if os.name == 'nt':  # Windows
                self.vibe_data_dir = Path.home() / ".vibe-kanban"
            else:  # Mac/Linux
                self.vibe_data_dir = Path.home() / ".vibe-kanban"
        
        self.board_name = board_name
        self.board_id = None
        self.config_path = self.vibe_data_dir / "vibe.config.json"
        self.boards_file = self.vibe_data_dir / "boards.json"
        
    async def initialize(self):
        """Initialize MCP connection and find board"""
        print(f"[INFO] Initializing Vibe MCP Client...")
        print(f"[INFO] Data directory: {self.vibe_data_dir}")
        
        # Ensure data directory exists
        self.vibe_data_dir.mkdir(parents=True, exist_ok=True)
        
        # Load or create config
        await self._ensure_mcp_config()
        
        # Find or create the board
        self.board_id = await self._find_or_create_board()
        
        print(f"[INFO] Connected to board: {self.board_name} (ID: {self.board_id})")
        
    async def _ensure_mcp_config(self):
        """Ensure vibe.config.json has MCP server enabled"""
        if not self.config_path.exists():
            # Create default config
            config = {
                "mcp": {
                    "enabled": True,
                    "server": {
                        "name": "vibe-kanban",
                        "version": "1.0.0",
                        "description": "MCP server for Vibe Kanban board integration"
                    }
                },
                "board": {
                    "name": self.board_name,
                    "columns": ["To Do", "In Progress", "Done"]
                }
            }
            with open(self.config_path, 'w') as f:
                json.dump(config, f, indent=2)
            print(f"[INFO] Created MCP config: {self.config_path}")
        else:
            print(f"[INFO] Found existing config: {self.config_path}")
    
    async def _find_or_create_board(self) -> str:
        """Find board by name or create it"""
        # Load existing boards
        boards = []
        if self.boards_file.exists():
            with open(self.boards_file, 'r') as f:
                boards = json.load(f)
        
        # Find board by name
        for board in boards:
            if board.get("name") == self.board_name:
                return board["id"]
        
        # Board not found, create it
        new_board = {
            "id": f"board_{int(datetime.now().timestamp() * 1000)}",
            "name": self.board_name,
            "columns": ["To Do", "In Progress", "Done"],
            "created_at": datetime.now().isoformat(),
            "cards": []
        }
        
        boards.append(new_board)
        
        with open(self.boards_file, 'w') as f:
            json.dump(boards, f, indent=2)
        
        print(f"  Created new board: {self.board_name}")
        return new_board["id"]
    
    def _get_cards_file(self) -> Path:
        """Get the cards file path for current board"""
        return self.vibe_data_dir / f"cards_{self.board_id}.json"
    
    def _load_cards(self) -> List[Dict[str, Any]]:
        """Load cards from file"""
        cards_file = self._get_cards_file()
        if cards_file.exists():
            with open(cards_file, 'r') as f:
                return json.load(f)
        return []
    
    def _save_cards(self, cards: List[Dict[str, Any]]):
        """Save cards to file"""
        cards_file = self._get_cards_file()
        with open(cards_file, 'w') as f:
            json.dump(cards, f, indent=2)
    
    # ==================== CARD OPERATIONS ====================
    
    async def get_cards(
        self,
        column: Optional[str] = None,
        labels: Optional[List[str]] = None
    ) -> List[VibeCard]:
        """
        Get cards from the board
        
        Args:
            column: Filter by column name
            labels: Filter by labels
            
        Returns:
            List of VibeCard objects
        """
        cards_data = self._load_cards()
        cards = [VibeCard(**card) for card in cards_data]
        
        # Apply filters
        if column:
            cards = [c for c in cards if c.column == column]
        if labels:
            cards = [c for c in cards if any(label in c.labels for label in labels)]
        
        print(f"📥 Retrieved {len(cards)} cards" + (f" from '{column}'" if column else ""))
        return cards
    
    async def get_card_by_id(self, card_id: str) -> Optional[VibeCard]:
        """Get a specific card by ID"""
        cards_data = self._load_cards()
        for card_data in cards_data:
            if card_data["id"] == card_id:
                return VibeCard(**card_data)
        return None
    
    async def create_card(
        self,
        title: str,
        description: str = "",
        column: str = "To Do",
        labels: List[str] = None,
        assignees: List[str] = None
    ) -> VibeCard:
        """
        Create a new card on the board
        
        Args:
            title: Card title
            description: Card description
            column: Column to place card in
            labels: List of labels
            assignees: List of assignee IDs
            
        Returns:
            Created VibeCard object
        """
        card = VibeCard(
            id=f"card_{int(datetime.now().timestamp() * 1000)}",
            title=title,
            description=description,
            column=column,
            board_id=self.board_id,
            labels=labels or [],
            assignees=assignees or [],
            comments=[],
            created_at=datetime.now().isoformat(),
            updated_at=datetime.now().isoformat()
        )
        
        # Load existing cards
        cards = self._load_cards()
        cards.append(card.to_dict())
        self._save_cards(cards)
        
        print(f"  Created card: {title}")
        return card
    
    async def update_card(
        self,
        card_id: str,
        title: Optional[str] = None,
        description: Optional[str] = None,
        column: Optional[str] = None,
        labels: Optional[List[str]] = None
    ) -> Optional[VibeCard]:
        """Update an existing card"""
        cards = self._load_cards()
        
        for i, card_data in enumerate(cards):
            if card_data["id"] == card_id:
                if title:
                    card_data["title"] = title
                if description:
                    card_data["description"] = description
                if column:
                    card_data["column"] = column
                if labels:
                    card_data["labels"] = labels
                
                card_data["updated_at"] = datetime.now().isoformat()
                cards[i] = card_data
                self._save_cards(cards)
                
                print(f"📝 Updated card: {card_id}")
                return VibeCard(**card_data)
        
        print(f"⚠️  Card not found: {card_id}")
        return None
    
    async def move_card(self, card_id: str, to_column: str) -> Optional[VibeCard]:
        """
        Move a card to a different column
        
        Args:
            card_id: ID of card to move
            to_column: Destination column ("To Do", "In Progress", "Done")
        """
        print(f"🔄 Moving card {card_id} to '{to_column}'")
        return await self.update_card(card_id, column=to_column)
    
    async def delete_card(self, card_id: str) -> bool:
        """Delete a card"""
        cards = self._load_cards()
        original_count = len(cards)
        cards = [c for c in cards if c["id"] != card_id]
        
        if len(cards) < original_count:
            self._save_cards(cards)
            print(f"🗑️  Deleted card: {card_id}")
            return True
        return False
    
    async def add_comment(
        self,
        card_id: str,
        comment: str,
        author: str = "AI Agent"
    ) -> bool:
        """
        Add a comment to a card
        
        Args:
            card_id: ID of card to comment on
            comment: Comment text
            author: Name of comment author
        """
        cards = self._load_cards()
        
        for i, card_data in enumerate(cards):
            if card_data["id"] == card_id:
                comment_obj = {
                    "id": f"comment_{int(datetime.now().timestamp() * 1000)}",
                    "author": author,
                    "text": comment,
                    "timestamp": datetime.now().isoformat()
                }
                
                if "comments" not in card_data:
                    card_data["comments"] = []
                
                card_data["comments"].append(comment_obj)
                card_data["updated_at"] = datetime.now().isoformat()
                cards[i] = card_data
                self._save_cards(cards)
                
                print(f"💬 Added comment to card: {card_id}")
                return True
        
        print(f"⚠️  Card not found: {card_id}")
        return False
    
    # ==================== WATCHING / POLLING ====================
    
    async def watch_new_cards(
        self,
        callback: Callable,
        interval: int = 2,
        column: str = "To Do"
    ):
        """
        Watch for new cards (polling implementation)
        
        Note: Vibe MCP doesn't have push notifications,
        so we poll the board for changes
        
        Args:
            callback: Async function to call when new card detected
            interval: Polling interval in seconds
            column: Which column to watch
        """
        print(f"👀 Watching for new cards in '{column}' column (polling every {interval}s)...")
        
        seen_card_ids = set()
        
        # Get initial cards
        initial_cards = await self.get_cards(column=column)
        seen_card_ids.update(card.id for card in initial_cards)
        
        while True:
            try:
                # Get current cards
                current_cards = await self.get_cards(column=column)
                
                # Find new cards
                for card in current_cards:
                    if card.id not in seen_card_ids:
                        print(f"🆕 New card detected: {card.title}")
                        seen_card_ids.add(card.id)
                        await callback(card)
                
                await asyncio.sleep(interval)
                
            except Exception as e:
                print(f"❌ Error watching cards: {e}")
                await asyncio.sleep(interval)
    
    async def watch_card_column_changes(
        self,
        callback: Callable,
        interval: int = 2
    ):
        """
        Watch for cards moving between columns
        Useful for Manager Agent to detect when sub-tasks complete
        
        Args:
            callback: Async function called with (card, old_column, new_column)
            interval: Polling interval in seconds
        """
        print(f"👀 Watching for card column changes (polling every {interval}s)...")
        
        card_states = {}  # card_id -> column
        
        while True:
            try:
                all_cards = await self.get_cards()
                
                for card in all_cards:
                    old_column = card_states.get(card.id)
                    new_column = card.column
                    
                    if old_column and old_column != new_column:
                        print(f"🔄 Card moved: {card.title} ({old_column} → {new_column})")
                        await callback(card, old_column, new_column)
                    
                    card_states[card.id] = new_column
                
                await asyncio.sleep(interval)
                
            except Exception as e:
                print(f"❌ Error watching card changes: {e}")
                await asyncio.sleep(interval)
    
    async def watch_completed_subtasks(
        self,
        parent_labels: List[str],
        callback: Callable,
        interval: int = 2
    ):
        """
        Watch for all subtasks with specific labels moving to 'Done'
        
        Args:
            parent_labels: Labels that identify subtasks of a parent task
            callback: Async function called when all subtasks are done
            interval: Polling interval in seconds
        """
        print(f"👀 Watching for subtask completion (labels: {parent_labels})...")
        
        while True:
            try:
                # Get all subtasks
                subtasks = await self.get_cards(labels=parent_labels)
                
                if not subtasks:
                    await asyncio.sleep(interval)
                    continue
                
                # Check if all are done
                all_done = all(task.column == "Done" for task in subtasks)
                
                if all_done:
                    print(f"  All subtasks completed!")
                    await callback(subtasks)
                    break  # Stop watching once all are done
                
                await asyncio.sleep(interval)
                
            except Exception as e:
                print(f"❌ Error watching subtasks: {e}")
                await asyncio.sleep(interval)


# ==================== USAGE EXAMPLE ====================

async def example_usage():
    """Example: Complete workflow with MCP"""
    
    # Initialize client
    client = VibeMCPClient(
        vibe_data_dir=os.getenv("VIBE_DATA_DIR", "~/.vibe-kanban"),
        board_name=os.getenv("VIBE_BOARD_NAME", "Market Research")
    )
    
    await client.initialize()
    
    # Create main research task
    main_card = await client.create_card(
        title="Research AI dog collars in Germany and Japan",
        description="Competitive analysis for AI-powered dog collar market",
        column="To Do",
        labels=["market-research", "high-priority", "parent-task"]
    )
    
    print(f"\n📌 Created main card: {main_card.id}")
    
    # Simulate Manager Agent: Create sub-tasks
    subtasks = [
        {
            "title": "Find 10 German competitors",
            "labels": ["germany", "competitor-search", "subtask"],
            "description": "Search for AI dog collar companies in Germany"
        },
        {
            "title": "Find 10 Japanese competitors",
            "labels": ["japan", "competitor-search", "subtask"],
            "description": "Search for AI dog collar companies in Japan"
        },
        {
            "title": "Extract pricing from all competitors",
            "labels": ["pricing", "data-extraction", "subtask"],
            "description": "Collect and translate pricing information"
        },
        {
            "title": "Summarize key features",
            "labels": ["features", "analysis", "subtask"],
            "description": "Compile feature comparison across all competitors"
        }
    ]
    
    print("\n🔧 Creating sub-task cards...")
    for task in subtasks:
        await client.create_card(
            title=task["title"],
            description=task["description"],
            column="To Do",
            labels=task["labels"]
        )
    
    print("\n  Setup complete! Cards are ready for worker agents.")
    
    # Example: Get all To Do cards
    todo_cards = await client.get_cards(column="To Do")
    print(f"\n📋 Cards in 'To Do': {len(todo_cards)}")
    for card in todo_cards:
        print(f"   - {card.title}")


if __name__ == "__main__":
    asyncio.run(example_usage())
