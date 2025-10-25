"""
Deploy AI Market Research Team to Dedalus Labs Cloud
Run agents 24/7 without local infrastructure
"""
import asyncio
import sys
from pathlib import Path

# Add src to path
sys.path.insert(0, str(Path(__file__).parent / "src"))

from integrations.dedalus_client import DedalusClient


async def deploy_all_agents():
    """
    Deploy entire AI team to Dedalus Labs cloud
    - Manager Agent: Orchestrates workflow
    - Worker Agents: Process research tasks
    """
    print("\n" + "="*70)
    print("🚀 DEPLOYING AI MARKET RESEARCH TEAM TO DEDALUS LABS")
    print("="*70 + "\n")
    
    client = DedalusClient()
    
    if not client.api_key:
        print("⚠️  WARNING: No DEDALUS_API_KEY found!")
        print("   Set environment variable: DEDALUS_API_KEY=your-api-key")
        print("   Continuing with mock deployment for demo...\n")
    
    deployments = []
    
    # Deploy Manager Agent (critical - runs 24/7)
    print("📋 Deploying Manager Agent...")
    manager_id = await client.deploy_agent(
        agent_name="manager-agent",
        agent_code_path="src/agents/manager/manager_agent.py",
        config={
            "memory": "1GB",
            "cpu": "1.0",
            "env_vars": {
                "VIBE_DB_PATH": "/data/vibe/db.sqlite",
                "POLLING_INTERVAL": "5"
            }
        }
    )
    deployments.append(manager_id)
    print("✅ Manager Agent deployed\n")
    
    # Deploy Worker Agents (scale as needed)
    workers = [
        ("search-worker", "src/agents/worker/search_worker.py"),
        ("extract-worker", "src/agents/worker/extract_worker.py"),
        ("scrape-worker", "src/agents/worker/scrape_worker.py"),
        ("synthesize-worker", "src/agents/worker/synthesize_worker.py")
    ]
    
    for worker_name, worker_path in workers:
        print(f"🔧 Deploying {worker_name}...")
        worker_id = await client.deploy_agent(
            agent_name=worker_name,
            agent_code_path=worker_path,
            config={
                "memory": "512MB",
                "cpu": "0.5",
                "env_vars": {
                    "VIBE_DB_PATH": "/data/vibe/db.sqlite",
                    "POLLING_INTERVAL": "3"
                }
            }
        )
        deployments.append(worker_id)
        print(f"✅ {worker_name} deployed\n")
    
    print("="*70)
    print("🎉 ALL AGENTS DEPLOYED SUCCESSFULLY")
    print("="*70 + "\n")
    
    # Display deployment summary
    print("📊 DEPLOYMENT SUMMARY:")
    print("-" * 70)
    all_deployments = client.list_deployments()
    for deployment in all_deployments:
        print(f"\n📍 {deployment['agent_name']}")
        print(f"   ID: {deployment['deployment_id']}")
        print(f"   Status: {deployment['status']}")
        print(f"   URL: {deployment['url']}")
        print(f"   Deployed: {deployment['deployed_at']}")
    
    print("\n" + "="*70)
    print("✨ Your AI team is now running 24/7 in the cloud!")
    print("="*70 + "\n")
    
    return deployments


async def check_deployment_health(client=None):
    """
    Check health status of all deployed agents
    """
    print("\n" + "="*70)
    print("🏥 CHECKING AGENT HEALTH")
    print("="*70 + "\n")
    
    if client is None:
        client = DedalusClient()
    
    deployments = client.list_deployments()
    
    if not deployments:
        print("⚠️  No deployments found.")
        return
    
    for deployment in deployments:
        deployment_id = deployment['deployment_id']
        print(f"Checking: {deployment['agent_name']}")
        
        status = await client.get_agent_status(deployment_id)
        print(f"  Status: {status['status']}")
        print(f"  Uptime: {status['uptime']}")
        print(f"  Memory: {status['memory_usage']}")
        print(f"  CPU: {status['cpu_usage']}")
        print(f"  Tasks Processed: {status['requests_processed']}")
        print()
    
    print("="*70)
    print("✅ Health check complete")
    print("="*70 + "\n")


async def view_agent_logs(deployment_id: str):
    """
    View logs from a specific agent
    """
    client = DedalusClient()
    
    print(f"\n📜 Logs for deployment: {deployment_id}")
    print("-" * 70)
    
    logs = await client.get_agent_logs(deployment_id, lines=50)
    for log in logs:
        print(log)
    
    print("-" * 70 + "\n")


async def main():
    """
    Main deployment workflow
    """
    print("\n🌟 Dedalus Labs Deployment Script")
    print("Choose an option:")
    print("  1. Deploy all agents to cloud")
    print("  2. Check deployment health")
    print("  3. View deployment logs")
    print("  4. Stop all deployments")
    
    # Deploy all agents and get the client instance
    client = DedalusClient()
    
    print("\n" + "="*70)
    print("🚀 DEPLOYING AI MARKET RESEARCH TEAM TO DEDALUS LABS")
    print("="*70 + "\n")
    
    if not client.api_key:
        print("⚠️  WARNING: No DEDALUS_API_KEY found!")
        print("   Set environment variable: DEDALUS_API_KEY=your-api-key")
        print("   Continuing with mock deployment for demo...\n")
    
    deployments = []
    
    # Deploy Manager Agent (critical - runs 24/7)
    print("📋 Deploying Manager Agent...")
    manager_id = await client.deploy_agent(
        agent_name="manager-agent",
        agent_code_path="src/agents/manager/manager_agent.py",
        config={
            "memory": "1GB",
            "cpu": "1.0",
            "env_vars": {
                "VIBE_DB_PATH": "/data/vibe/db.sqlite",
                "POLLING_INTERVAL": "5"
            }
        }
    )
    deployments.append(manager_id)
    print("✅ Manager Agent deployed\n")
    
    # Deploy Worker Agents (scale as needed)
    workers = [
        ("search-worker", "src/agents/worker/search_worker.py"),
        ("extract-worker", "src/agents/worker/extract_worker.py"),
        ("scrape-worker", "src/agents/worker/scrape_worker.py"),
        ("synthesize-worker", "src/agents/worker/synthesize_worker.py")
    ]
    
    for worker_name, worker_path in workers:
        print(f"🔧 Deploying {worker_name}...")
        worker_id = await client.deploy_agent(
            agent_name=worker_name,
            agent_code_path=worker_path,
            config={
                "memory": "512MB",
                "cpu": "0.5",
                "env_vars": {
                    "VIBE_DB_PATH": "/data/vibe/db.sqlite",
                    "POLLING_INTERVAL": "3"
                }
            }
        )
        deployments.append(worker_id)
        print(f"✅ {worker_name} deployed\n")
    
    print("="*70)
    print("🎉 ALL AGENTS DEPLOYED SUCCESSFULLY")
    print("="*70 + "\n")
    
    # Display deployment summary
    print("📊 DEPLOYMENT SUMMARY:")
    print("-" * 70)
    all_deployments = client.list_deployments()
    for deployment in all_deployments:
        print(f"\n📍 {deployment['agent_name']}")
        print(f"   ID: {deployment['deployment_id']}")
        print(f"   Status: {deployment['status']}")
        print(f"   URL: {deployment['url']}")
        print(f"   Deployed: {deployment['deployed_at']}")
    
    print("\n" + "="*70)
    print("✨ Your AI team is now running 24/7 in the cloud!")
    print("="*70 + "\n")
    
    # Show health status with the same client instance
    await asyncio.sleep(1)
    await check_deployment_health(client)


if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("\n\n🛑 Deployment cancelled by user")
    except Exception as e:
        print(f"\n\n❌ Error: {e}")
