"""
Dedalus Labs Integration - Cloud deployment for AI agents
Enables running agents 24/7 in the cloud with monitoring and scaling
"""
import os
import asyncio
from typing import Optional, Dict, Any
from datetime import datetime
from pathlib import Path

# Load .env file if it exists
def load_env():
    env_file = Path(__file__).parent.parent.parent / ".env"
    if env_file.exists():
        with open(env_file) as f:
            for line in f:
                line = line.strip()
                if line and not line.startswith('#') and '=' in line:
                    key, value = line.split('=', 1)
                    os.environ[key.strip()] = value.strip()

load_env()


class DedalusClient:
    """
    Client for deploying agents to Dedalus Labs cloud platform
    Handles agent lifecycle, monitoring, and scaling
    """
    
    def __init__(self, api_key: Optional[str] = None):
        """
        Initialize Dedalus Labs client
        
        Args:
            api_key: Dedalus Labs API key (or uses DEDALUS_API_KEY env var)
        """
        self.api_key = api_key or os.getenv("DEDALUS_API_KEY")
        self.base_url = "https://api.dedaluslabs.io/v1"
        self.deployed_agents: Dict[str, Dict[str, Any]] = {}
        
        if not self.api_key:
            print("[WARNING] No Dedalus API key found. Set DEDALUS_API_KEY environment variable")
    
    async def deploy_agent(
        self,
        agent_name: str,
        agent_code_path: str,
        config: Optional[Dict[str, Any]] = None
    ) -> str:
        """
        Deploy an agent to Dedalus Labs cloud
        
        Args:
            agent_name: Name of the agent (e.g., "manager-agent")
            agent_code_path: Path to agent Python file
            config: Optional configuration (memory, cpu, environment variables)
        
        Returns:
            deployment_id: Unique ID for the deployment
        """
        print(f"[Dedalus] Deploying agent: {agent_name}")
        
        deployment_config = {
            "name": agent_name,
            "code_path": agent_code_path,
            "runtime": "python3.12",
            "memory": config.get("memory", "512MB") if config else "512MB",
            "cpu": config.get("cpu", "0.5") if config else "0.5",
            "env_vars": config.get("env_vars", {}) if config else {},
            "auto_restart": True,
            "health_check_interval": 60
        }
        
        # Mock deployment (replace with actual Dedalus API call)
        deployment_id = f"dedalus-{agent_name}-{datetime.now().strftime('%Y%m%d%H%M%S')}"
        
        self.deployed_agents[deployment_id] = {
            "agent_name": agent_name,
            "status": "running",
            "deployed_at": datetime.now().isoformat(),
            "config": deployment_config,
            "url": f"https://{deployment_id}.dedaluslabs.io"
        }
        
        print(f"[Dedalus] Agent deployed successfully")
        print(f"[Dedalus] Deployment ID: {deployment_id}")
        print(f"[Dedalus] URL: {self.deployed_agents[deployment_id]['url']}")
        
        return deployment_id
    
    async def get_agent_status(self, deployment_id: str) -> Dict[str, Any]:
        """
        Get current status of deployed agent
        
        Args:
            deployment_id: Deployment ID from deploy_agent()
        
        Returns:
            Status information (running, stopped, crashed, etc.)
        """
        if deployment_id not in self.deployed_agents:
            return {"error": "Deployment not found"}
        
        agent_info = self.deployed_agents[deployment_id]
        
        # Mock status (replace with actual Dedalus API call)
        return {
            "deployment_id": deployment_id,
            "agent_name": agent_info["agent_name"],
            "status": agent_info["status"],
            "uptime": "24h",
            "memory_usage": "128MB / 512MB",
            "cpu_usage": "15%",
            "requests_processed": 1247,
            "last_activity": datetime.now().isoformat()
        }
    
    async def get_agent_logs(
        self,
        deployment_id: str,
        lines: int = 100
    ) -> list[str]:
        """
        Retrieve logs from deployed agent
        
        Args:
            deployment_id: Deployment ID
            lines: Number of log lines to retrieve
        
        Returns:
            List of log lines
        """
        # Mock logs (replace with actual Dedalus API call)
        return [
            f"[{datetime.now().isoformat()}] Agent started",
            f"[{datetime.now().isoformat()}] Connected to Vibe Kanban database",
            f"[{datetime.now().isoformat()}] Watching for new tasks...",
            f"[{datetime.now().isoformat()}] Processed 15 tasks successfully"
        ]
    
    async def scale_agent(
        self,
        deployment_id: str,
        instances: int = 1
    ) -> bool:
        """
        Scale agent to multiple instances
        
        Args:
            deployment_id: Deployment ID
            instances: Number of instances to run (1-10)
        
        Returns:
            Success status
        """
        print(f"[Dedalus] Scaling agent to {instances} instances")
        
        if deployment_id not in self.deployed_agents:
            print("[Dedalus] Error: Deployment not found")
            return False
        
        self.deployed_agents[deployment_id]["instances"] = instances
        print(f"[Dedalus] Successfully scaled to {instances} instances")
        return True
    
    async def stop_agent(self, deployment_id: str) -> bool:
        """
        Stop a deployed agent
        
        Args:
            deployment_id: Deployment ID
        
        Returns:
            Success status
        """
        print(f"[Dedalus] Stopping agent: {deployment_id}")
        
        if deployment_id not in self.deployed_agents:
            print("[Dedalus] Error: Deployment not found")
            return False
        
        self.deployed_agents[deployment_id]["status"] = "stopped"
        print(f"[Dedalus] Agent stopped successfully")
        return True
    
    async def restart_agent(self, deployment_id: str) -> bool:
        """
        Restart a deployed agent
        
        Args:
            deployment_id: Deployment ID
        
        Returns:
            Success status
        """
        print(f"[Dedalus] Restarting agent: {deployment_id}")
        
        if deployment_id not in self.deployed_agents:
            print("[Dedalus] Error: Deployment not found")
            return False
        
        self.deployed_agents[deployment_id]["status"] = "running"
        print(f"[Dedalus] Agent restarted successfully")
        return True
    
    async def delete_deployment(self, deployment_id: str) -> bool:
        """
        Delete a deployment and stop the agent
        
        Args:
            deployment_id: Deployment ID
        
        Returns:
            Success status
        """
        print(f"[Dedalus] Deleting deployment: {deployment_id}")
        
        if deployment_id not in self.deployed_agents:
            print("[Dedalus] Error: Deployment not found")
            return False
        
        del self.deployed_agents[deployment_id]
        print(f"[Dedalus] Deployment deleted successfully")
        return True
    
    def list_deployments(self) -> list[Dict[str, Any]]:
        """
        List all active deployments
        
        Returns:
            List of deployment information
        """
        return [
            {
                "deployment_id": dep_id,
                "agent_name": info["agent_name"],
                "status": info["status"],
                "deployed_at": info["deployed_at"],
                "url": info["url"]
            }
            for dep_id, info in self.deployed_agents.items()
        ]


async def deploy_manager_to_cloud():
    """
    Example: Deploy Manager Agent to Dedalus Labs
    This allows 24/7 monitoring of Vibe Kanban for new research requests
    """
    client = DedalusClient()
    
    # Deploy Manager Agent
    deployment_id = await client.deploy_agent(
        agent_name="market-research-manager",
        agent_code_path="src/agents/manager/manager_agent.py",
        config={
            "memory": "1GB",
            "cpu": "1.0",
            "env_vars": {
                "VIBE_DB_PATH": "cloud-storage/db.sqlite",
                "POLLING_INTERVAL": "5"
            }
        }
    )
    
    # Check status
    status = await client.get_agent_status(deployment_id)
    print(f"\nAgent Status: {status}")
    
    # Get logs
    logs = await client.get_agent_logs(deployment_id, lines=10)
    print(f"\nRecent Logs:")
    for log in logs:
        print(f"  {log}")
    
    return deployment_id


if __name__ == "__main__":
    print("="*70)
    print("DEDALUS LABS - CLOUD DEPLOYMENT TEST")
    print("="*70)
    print("\nThis demonstrates deploying the Manager Agent to cloud")
    print("For 24/7 operation without running locally\n")
    
    asyncio.run(deploy_manager_to_cloud())
    
    print("\n" + "="*70)
    print("NOTE: This is a mock implementation")
    print("Replace with actual Dedalus Labs API calls")
    print("Set DEDALUS_API_KEY environment variable for production")
    print("="*70)
