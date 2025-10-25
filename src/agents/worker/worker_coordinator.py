"""
Worker Coordinator - Runs all worker agents together
"""
import asyncio
import sys
from pathlib import Path

# Add src to path
sys.path.insert(0, str(Path(__file__).parent.parent.parent))

from agents.worker.search_worker import SearchWorker
from agents.worker.extract_worker import ExtractWorker
from agents.worker.scrape_worker import ScrapeWorker
from agents.worker.synthesize_worker import SynthesizeWorker


async def run_worker(worker):
    """Run a single worker"""
    try:
        await worker.initialize()
        await worker.start()
    except Exception as e:
        print(f"[ERROR] Worker {worker.worker_name} crashed: {e}")


async def main():
    """Run all workers concurrently"""
    print("\n" + "="*60)
    print("WORKER TEAM COORDINATOR")
    print("="*60)
    print("\nStarting all worker agents...\n")
    
    # Create workers
    search_worker = SearchWorker()
    extract_worker = ExtractWorker()
    scrape_worker = ScrapeWorker()
    synthesize_worker = SynthesizeWorker()
    
    # Run all workers concurrently
    await asyncio.gather(
        run_worker(search_worker),
        run_worker(extract_worker),
        run_worker(scrape_worker),
        run_worker(synthesize_worker)
    )


if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("\n\n[COORDINATOR] All workers stopped by user")
