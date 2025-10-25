"""
Test script to verify the full flow works
"""
import asyncio
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent / "src"))

from integrations.vibe_sqlite_client import VibeSQLiteClient


async def test_flow():
    """Test creating a card and watching it"""
    print("\n" + "="*60)
    print("🧪 TESTING FULL FLOW")
    print("="*60)
    
    client = VibeSQLiteClient()
    await client.initialize()
    
    # Check existing cards
    print("\n1. Checking existing cards...")
    todo_cards = await client.get_cards(status="todo")
    print(f"   Found {len(todo_cards)} cards in 'To Do'")
    for card in todo_cards:
        print(f"   - {card.title}")
    
    # Create a new test card
    print("\n2. Creating test card...")
    card = await client.create_card(
        title="Research CRM software in Germany",
        description="Find top 3 competitors with pricing and features",
        status="todo"
    )
    print(f"   ✅ Created: {card.title}")
    print(f"   ID: {card.id}")
    
    # Wait a bit
    print("\n3. Waiting 10 seconds for manager to pick it up...")
    await asyncio.sleep(10)
    
    # Check status
    print("\n4. Checking card status...")
    updated_card = await client.get_card_by_id(card.id)
    if updated_card:
        print(f"   Status: {updated_card.status}")
        print(f"   Description: {updated_card.description[:100]}...")
    
    print("\n" + "="*60)
    print("✅ TEST COMPLETE")
    print("="*60)


if __name__ == "__main__":
    asyncio.run(test_flow())
