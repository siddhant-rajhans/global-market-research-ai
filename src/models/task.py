"""
Task data models
Represents research tasks and their decomposition
"""
from dataclasses import dataclass, field
from typing import List, Optional, Dict, Any
from enum import Enum
from datetime import datetime


class TaskType(Enum):
    """Types of tasks in the research workflow"""
    MAIN = "main"  # Main research request from user
    SEARCH = "search"  # Search for competitors
    SCRAPE = "scrape"  # Scrape website data
    EXTRACT = "extract"  # Extract specific data (pricing, features)
    TRANSLATE = "translate"  # Translation task
    SYNTHESIZE = "synthesize"  # Create final report


class TaskStatus(Enum):
    """Task status states"""
    TODO = "To Do"
    IN_PROGRESS = "In Progress"
    DONE = "Done"
    FAILED = "Failed"
    BLOCKED = "Blocked"


class TaskPriority(Enum):
    """Task priority levels"""
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"
    URGENT = "urgent"


@dataclass
class Task:
    """
    Represents a research task
    Maps to a Vibe Kanban card
    """
    id: str
    title: str
    description: str = ""
    type: TaskType = TaskType.MAIN
    status: TaskStatus = TaskStatus.TODO
    priority: TaskPriority = TaskPriority.MEDIUM
    
    # Research context
    product: Optional[str] = None
    market: Optional[str] = None
    markets: List[str] = field(default_factory=list)
    
    # Relationships
    parent_id: Optional[str] = None
    subtask_ids: List[str] = field(default_factory=list)
    
    # Assignment
    assigned_agent: Optional[str] = None
    
    # Metadata
    labels: List[str] = field(default_factory=list)
    vibe_card_id: Optional[str] = None
    
    # Timestamps
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None
    started_at: Optional[datetime] = None
    completed_at: Optional[datetime] = None
    
    # Results
    result_data: Dict[str, Any] = field(default_factory=dict)
    error_message: Optional[str] = None
    
    def __post_init__(self):
        """Initialize default values"""
        if self.created_at is None:
            self.created_at = datetime.now()
        if self.updated_at is None:
            self.updated_at = datetime.now()
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary for storage"""
        return {
            "id": self.id,
            "title": self.title,
            "description": self.description,
            "type": self.type.value,
            "status": self.status.value,
            "priority": self.priority.value,
            "product": self.product,
            "market": self.market,
            "markets": self.markets,
            "parent_id": self.parent_id,
            "subtask_ids": self.subtask_ids,
            "assigned_agent": self.assigned_agent,
            "labels": self.labels,
            "vibe_card_id": self.vibe_card_id,
            "created_at": self.created_at.isoformat() if self.created_at else None,
            "updated_at": self.updated_at.isoformat() if self.updated_at else None,
            "started_at": self.started_at.isoformat() if self.started_at else None,
            "completed_at": self.completed_at.isoformat() if self.completed_at else None,
            "result_data": self.result_data,
            "error_message": self.error_message
        }
    
    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "Task":
        """Create Task from dictionary"""
        # Convert string enums back to Enum types
        if isinstance(data.get("type"), str):
            data["type"] = TaskType(data["type"])
        if isinstance(data.get("status"), str):
            data["status"] = TaskStatus(data["status"])
        if isinstance(data.get("priority"), str):
            data["priority"] = TaskPriority(data["priority"])
        
        # Convert ISO strings back to datetime
        for field in ["created_at", "updated_at", "started_at", "completed_at"]:
            if data.get(field):
                data[field] = datetime.fromisoformat(data[field])
        
        return cls(**data)
    
    def is_subtask(self) -> bool:
        """Check if this is a subtask"""
        return self.parent_id is not None
    
    def is_parent(self) -> bool:
        """Check if this has subtasks"""
        return len(self.subtask_ids) > 0
    
    def mark_started(self):
        """Mark task as started"""
        self.status = TaskStatus.IN_PROGRESS
        self.started_at = datetime.now()
        self.updated_at = datetime.now()
    
    def mark_completed(self, result_data: Dict[str, Any] = None):
        """Mark task as completed"""
        self.status = TaskStatus.DONE
        self.completed_at = datetime.now()
        self.updated_at = datetime.now()
        if result_data:
            self.result_data = result_data
    
    def mark_failed(self, error_message: str):
        """Mark task as failed"""
        self.status = TaskStatus.FAILED
        self.error_message = error_message
        self.updated_at = datetime.now()


@dataclass
class ParsedRequest:
    """
    Represents a parsed user research request
    Extracted from the initial Vibe card
    """
    raw_text: str
    product: str
    markets: List[str]
    research_type: str = "competitor_analysis"  # competitor_analysis, pricing, features, market_size
    max_competitors: int = 10
    specific_requirements: List[str] = field(default_factory=list)
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary"""
        return {
            "raw_text": self.raw_text,
            "product": self.product,
            "markets": self.markets,
            "research_type": self.research_type,
            "max_competitors": self.max_competitors,
            "specific_requirements": self.specific_requirements
        }


@dataclass
class SubtaskPlan:
    """
    Represents a plan for breaking down a main task into subtasks
    """
    main_task_id: str
    subtasks: List[Dict[str, Any]]
    estimated_duration: Optional[int] = None  # in seconds
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary"""
        return {
            "main_task_id": self.main_task_id,
            "subtasks": self.subtasks,
            "estimated_duration": self.estimated_duration
        }
