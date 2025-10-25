"""
Vibe Kanban SQLite Client
Directly integrates with Vibe Kanban's database
"""
import asyncio
import sqlite3
from typing import List, Dict, Any, Optional, Callable
from dataclasses import dataclass, asdict
from pathlib import Path
from datetime import datetime
import os
import uuid


@dataclass
class VibeCard:
    """Represents a Vibe Kanban task/card"""
    id: str
    title: str
    description: str = ""
    status: str = "todo"  # todo, inprogress, inreview, done
    project_id: str = ""
    created_at: str = ""
    updated_at: str = ""
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary"""
        return asdict(self)


class VibeSQLiteClient:
    """
    Client for interacting with Vibe Kanban via SQLite database
    Reads and writes directly to Vibe's db.sqlite
    """
    
    def __init__(
        self,
        db_path: str = None,
        project_name: str = "global-market-research-ai"
    ):
        """
        Initialize connection to Vibe Kanban database
        
        Args:
            db_path: Path to Vibe's db.sqlite file
            project_name: Name of the project to work with
        """
        if db_path:
            self.db_path = db_path
        else:
            # Default Vibe Kanban database location
            if os.name == 'nt':  # Windows
                self.db_path = os.path.join(
                    os.path.expanduser("~"),
                    "AppData", "Roaming", "bloop", "vibe-kanban", "data", "db.sqlite"
                )
            else:  # Mac/Linux
                self.db_path = os.path.join(
                    os.path.expanduser("~"),
                    ".config", "bloop", "vibe-kanban", "data", "db.sqlite"
                )
        
        self.project_name = project_name
        self.project_id = None
        
    async def initialize(self):
        """Initialize connection and find project"""
        print(f"[INFO] Connecting to Vibe Kanban database...")
        print(f"[INFO] Database path: {self.db_path}")
        
        if not os.path.exists(self.db_path):
            raise FileNotFoundError(f"Vibe Kanban database not found at {self.db_path}")
        
        # Find project
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        cursor.execute("SELECT id, name FROM projects WHERE name = ?", (self.project_name,))
        project = cursor.fetchone()
        
        if project:
            self.project_id = project[0]
            print(f"[INFO] Connected to project: {self.project_name}")
            print(f"[INFO] Project ID: {self.project_id.hex()}")
        else:
            conn.close()
            raise ValueError(f"Project '{self.project_name}' not found in Vibe Kanban")
        
        conn.close()
        
    def _get_connection(self):
        """Get database connection"""
        return sqlite3.connect(self.db_path)
    
    def _uuid_to_bytes(self, uuid_str: str) -> bytes:
        """Convert UUID string to bytes for database"""
        if isinstance(uuid_str, bytes):
            return uuid_str
        # Remove hyphens and convert hex string to bytes
        return bytes.fromhex(uuid_str.replace('-', ''))
    
    def _bytes_to_uuid(self, uuid_bytes: bytes) -> str:
        """Convert bytes to UUID string"""
        return uuid_bytes.hex()
    
    async def get_cards(self, status: str = None) -> List[VibeCard]:
        """
        Get all tasks/cards from the project
        
        Args:
            status: Filter by status (todo, inprogress, inreview, done)
        """
        conn = self._get_connection()
        cursor = conn.cursor()
        
        if status:
            cursor.execute("""
                SELECT id, title, description, status, created_at, updated_at
                FROM tasks
                WHERE project_id = ? AND status = ?
                ORDER BY created_at DESC
            """, (self.project_id, status))
        else:
            cursor.execute("""
                SELECT id, title, description, status, created_at, updated_at
                FROM tasks
                WHERE project_id = ?
                ORDER BY created_at DESC
            """, (self.project_id,))
        
        tasks = cursor.fetchall()
        conn.close()
        
        cards = []
        for task in tasks:
            task_id, title, description, status, created_at, updated_at = task
            cards.append(VibeCard(
                id=self._bytes_to_uuid(task_id),
                title=title,
                description=description or "",
                status=status,
                project_id=self._bytes_to_uuid(self.project_id),
                created_at=created_at,
                updated_at=updated_at
            ))
        
        print(f"[INFO] Retrieved {len(cards)} cards" + (f" with status '{status}'" if status else ""))
        return cards
    
    async def get_card_by_id(self, card_id: str) -> Optional[VibeCard]:
        """Get a specific card by ID"""
        conn = self._get_connection()
        cursor = conn.cursor()
        
        cursor.execute("""
            SELECT id, title, description, status, created_at, updated_at
            FROM tasks
            WHERE id = ?
        """, (self._uuid_to_bytes(card_id),))
        
        task = cursor.fetchone()
        conn.close()
        
        if task:
            task_id, title, description, status, created_at, updated_at = task
            return VibeCard(
                id=self._bytes_to_uuid(task_id),
                title=title,
                description=description or "",
                status=status,
                project_id=self._bytes_to_uuid(self.project_id),
                created_at=created_at,
                updated_at=updated_at
            )
        return None
    
    async def create_card(
        self,
        title: str,
        description: str = "",
        status: str = "todo"
    ) -> VibeCard:
        """
        Create a new task/card
        
        Args:
            title: Card title
            description: Card description
            status: Initial status (todo, inprogress, inreview, done)
        """
        conn = self._get_connection()
        cursor = conn.cursor()
        
        # Generate new UUID
        task_id = uuid.uuid4().bytes
        now = datetime.now().strftime('%Y-%m-%d %H:%M:%S.%f')[:-3]
        
        cursor.execute("""
            INSERT INTO tasks (id, project_id, title, description, status, created_at, updated_at, parent_task_attempt)
            VALUES (?, ?, ?, ?, ?, ?, ?, NULL)
        """, (task_id, self.project_id, title, description, status, now, now))
        
        conn.commit()
        conn.close()
        
        card = VibeCard(
            id=self._bytes_to_uuid(task_id),
            title=title,
            description=description,
            status=status,
            project_id=self._bytes_to_uuid(self.project_id),
            created_at=now,
            updated_at=now
        )
        
        print(f"[INFO] Created card: {title}")
        return card
    
    async def update_card(
        self,
        card_id: str,
        title: str = None,
        description: str = None,
        status: str = None
    ) -> bool:
        """Update a card's properties"""
        conn = self._get_connection()
        cursor = conn.cursor()
        
        updates = []
        values = []
        
        if title is not None:
            updates.append("title = ?")
            values.append(title)
        if description is not None:
            updates.append("description = ?")
            values.append(description)
        if status is not None:
            updates.append("status = ?")
            values.append(status)
        
        if not updates:
            conn.close()
            return False
        
        # Always update timestamp
        now = datetime.now().strftime('%Y-%m-%d %H:%M:%S.%f')[:-3]
        updates.append("updated_at = ?")
        values.append(now)
        
        # Add card_id to values
        values.append(self._uuid_to_bytes(card_id))
        
        query = f"UPDATE tasks SET {', '.join(updates)} WHERE id = ?"
        cursor.execute(query, values)
        
        conn.commit()
        rows_affected = cursor.rowcount
        conn.close()
        
        if rows_affected > 0:
            print(f"[INFO] Updated card: {card_id}")
            return True
        return False
    
    async def move_card(self, card_id: str, status: str) -> bool:
        """
        Move a card to a different status
        
        Args:
            card_id: Card ID
            status: New status (todo, inprogress, inreview, done)
        """
        return await self.update_card(card_id, status=status)
    
    async def add_comment(self, card_id: str, comment: str) -> bool:
        """
        Add a comment to a card (appends to description)
        
        Note: Vibe doesn't have separate comments table,
        so we append to description
        """
        card = await self.get_card_by_id(card_id)
        if not card:
            return False
        
        # Append comment to description
        new_description = card.description + f"\n\n---\n**Comment ({datetime.now().strftime('%Y-%m-%d %H:%M')})**\n{comment}"
        
        return await self.update_card(card_id, description=new_description)
    
    async def delete_card(self, card_id: str) -> bool:
        """Delete a card"""
        conn = self._get_connection()
        cursor = conn.cursor()
        
        cursor.execute("DELETE FROM tasks WHERE id = ?", (self._uuid_to_bytes(card_id),))
        
        conn.commit()
        rows_affected = cursor.rowcount
        conn.close()
        
        if rows_affected > 0:
            print(f"[INFO] Deleted card: {card_id}")
            return True
        return False
    
    # ==================== WATCHING / POLLING ====================
    
    async def watch_new_cards(
        self,
        callback: Callable,
        interval: int = 2,
        status: str = "todo"
    ):
        """
        Watch for new cards (polling implementation)
        
        Args:
            callback: Async function to call when new card detected
            interval: Polling interval in seconds
            status: Which status to watch
        """
        print(f"[INFO] Watching for new cards with status '{status}' (polling every {interval}s)...")
        
        seen_card_ids = set()
        
        # Get initial cards
        initial_cards = await self.get_cards(status=status)
        seen_card_ids.update(card.id for card in initial_cards)
        
        while True:
            try:
                # Get current cards
                current_cards = await self.get_cards(status=status)
                
                # Find new cards
                for card in current_cards:
                    if card.id not in seen_card_ids:
                        print(f"[NEW] New card detected: {card.title}")
                        seen_card_ids.add(card.id)
                        await callback(card)
                
                await asyncio.sleep(interval)
                
            except Exception as e:
                print(f"[ERROR] Error watching cards: {e}")
                await asyncio.sleep(interval)


async def main():
    """Test the SQLite client"""
    client = VibeSQLiteClient()
    await client.initialize()
    
    # Get all cards
    cards = await client.get_cards()
    print(f"\n[INFO] Found {len(cards)} cards:")
    for card in cards:
        print(f"  - {card.title} [{card.status}]")
    
    # Create a test card
    print("\n[INFO] Creating test card...")
    test_card = await client.create_card(
        title="Test Market Research Task",
        description="Research AI-powered dog collars in Germany and Japan",
        status="todo"
    )
    print(f"[SUCCESS] Created card with ID: {test_card.id}")
    
    # Get all cards again
    cards = await client.get_cards()
    print(f"\n[INFO] Now have {len(cards)} cards:")
    for card in cards:
        print(f"  - {card.title} [{card.status}]")


if __name__ == "__main__":
    asyncio.run(main())
