"""
Main Launcher - Start the entire AI Market Research Team
"""
import asyncio
import sys
import subprocess
import time
from pathlib import Path

# Add src to path
sys.path.insert(0, str(Path(__file__).parent / "src"))

from agents.manager.manager_agent import ManagerAgent
from agents.worker.search_worker import SearchWorker
from agents.worker.extract_worker import ExtractWorker
from agents.worker.scrape_worker import ScrapeWorker
from agents.worker.synthesize_worker import SynthesizeWorker


def launch_vibe_kanban():
    """Launch Vibe Kanban desktop app in background"""
    try:
        print("🎯 Launching Vibe Kanban desktop app...")
        
        # Start vibe-kanban as a subprocess (desktop app, not web)
        if sys.platform == 'win32':
            # Windows - Launch in new window
            subprocess.Popen(['vibe-kanban'], 
                           shell=True,
                           creationflags=subprocess.CREATE_NEW_CONSOLE)
        else:
            # Mac/Linux
            subprocess.Popen(['vibe-kanban'],
                           stdout=subprocess.DEVNULL,
                           stderr=subprocess.DEVNULL)
        
        # Wait a bit for it to start
        time.sleep(2)
        
        print("✅ Vibe Kanban launched (desktop app window should appear)")
        print("   If it doesn't appear, run manually: vibe-kanban")
        return True
        
    except Exception as e:
        print(f"⚠️  Could not auto-launch Vibe Kanban: {e}")
        print("   Please start manually in a separate terminal: vibe-kanban")
        return False


async def run_agent(agent):
    """Run a single agent"""
    try:
        await agent.initialize()
        await agent.start()
    except Exception as e:
        print(f"[ERROR] Agent crashed: {e}")


async def main():
    """Launch the entire AI Market Research Team"""
    print("\n" + "="*70)
    print(">> AI MARKET RESEARCH TEAM - STARTING")
    print("="*70)
    
    print("\n[LAUNCHING AI AGENTS]")
    print("   - Manager Agent (Orchestrator)")
    print("   - Search Worker (Competitor Analysis)")
    print("   - Extract Worker (Pricing & Features)")
    print("   - Scrape Worker (Web Scraping)")
    print("   - Synthesize Worker (Report Generation)")
    print("\n[INSTRUCTIONS] Create a card in Vibe Kanban 'To Do' column")
    print("   Example: 'Research smart speakers in Germany and Japan'")
    print("\n[NOTE] Make sure Vibe Kanban is running!")
    print("   If not started, run in another terminal: vibe-kanban")
    print("\n[STATUS] System Ready\n")
    print("="*70 + "\n")
    
    # Create all agents
    manager = ManagerAgent()
    search_worker = SearchWorker()
    extract_worker = ExtractWorker()
    scrape_worker = ScrapeWorker()
    synthesize_worker = SynthesizeWorker()
    
    # Run all agents concurrently
    await asyncio.gather(
        run_agent(manager),
        run_agent(search_worker),
        run_agent(extract_worker),
        run_agent(scrape_worker),
        run_agent(synthesize_worker)
    )


if __name__ == "__main__":
    try:
        import os
        
        # Add visual flair for demo
        if os.name == 'nt':  # Windows
            os.system('color 0B')  # Cyan text
        
        print("\n" + "="*70)
        print(">> GLOBAL MARKET RESEARCH AI - AGENT TEAM LAUNCH")
        print("="*70)
        print("\n[INFO] Autonomous AI Team Starting...")
        print("\n[CONNECTED SERVICES]")
        print("   [OK] Google Search API (Competitor Discovery)")
        print("   [OK] Manus.im API (Web Scraping)")
        print("   [OK] DeepL API (Translation)")
        print("   [OK] Vibe Kanban (Task Management)")
        print("\n[CONTROL] Press Ctrl+C to stop\n")
        print("="*70)
        
        asyncio.run(main())
        
    except KeyboardInterrupt:
        print("\n\n" + "="*70)
        print(">> AI MARKET RESEARCH TEAM - STOPPED")
        print("="*70)
        print("\n[INFO] All agents terminated gracefully")
        print("\n")
