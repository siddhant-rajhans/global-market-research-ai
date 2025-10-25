# Project Structure - Global Market Research AI Team

## 📁 Complete Directory Structure

```
global-market-research-ai/
│
├── src/
│   ├── __init__.py
│   │
│   ├── agents/
│   │   ├── __init__.py
│   │   │
│   │   ├── manager/
│   │   │   ├── __init__.py
│   │   │   ├── manager_agent.py          # Main orchestrator agent
│   │   │   ├── task_parser.py            # Parse natural language requests
│   │   │   ├── task_decomposer.py        # Break tasks into sub-tasks
│   │   │   └── report_generator.py       # Synthesize final reports
│   │   │
│   │   └── worker/
│   │       ├── __init__.py
│   │       ├── base_worker.py            # Base worker agent class
│   │       ├── search_agent.py           # Web search specialist
│   │       ├── scraper_agent.py          # Data extraction specialist
│   │       └── pricing_agent.py          # Pricing extraction specialist
│   │
│   ├── integrations/
│   │   ├── __init__.py
│   │   ├── vibe_client.py                # Vibe Kanban API wrapper
│   │   ├── dedalus_client.py             # Dedalus Labs API wrapper
│   │   ├── manus_client.py               # Manus.im browser agent wrapper
│   │   └── deepl_client.py               # DeepL translation/writing API
│   │
│   ├── models/
│   │   ├── __init__.py
│   │   ├── task.py                       # Task data models
│   │   ├── research_result.py            # Research result models
│   │   ├── competitor.py                 # Competitor data models
│   │   └── report.py                     # Report data models
│   │
│   ├── services/
│   │   ├── __init__.py
│   │   ├── orchestration_service.py      # Agent coordination logic
│   │   ├── translation_service.py        # Translation business logic
│   │   ├── search_service.py             # Search strategy logic
│   │   └── extraction_service.py         # Data extraction logic
│   │
│   ├── utils/
│   │   ├── __init__.py
│   │   ├── logger.py                     # Logging configuration
│   │   ├── config.py                     # Configuration management
│   │   ├── helpers.py                    # Utility functions
│   │   └── validators.py                 # Input validation
│   │
│   └── main.py                            # Application entry point
│
├── tests/
│   ├── __init__.py
│   │
│   ├── unit/
│   │   ├── __init__.py
│   │   ├── test_manager_agent.py         # Manager agent tests
│   │   ├── test_worker_agents.py         # Worker agent tests
│   │   ├── test_task_parser.py           # Parser tests
│   │   └── test_integrations.py          # Integration tests
│   │
│   ├── integration/
│   │   ├── __init__.py
│   │   ├── test_full_workflow.py         # End-to-end workflow tests
│   │   ├── test_multi_market.py          # Multi-market tests
│   │   └── test_translation.py           # Translation tests
│   │
│   └── fixtures/
│       ├── sample_tasks.json             # Sample task data
│       ├── mock_responses.json           # Mock API responses
│       └── test_data.json                # Test datasets
│
├── config/
│   ├── config.yaml                        # Main configuration
│   ├── agents.yaml                        # Agent configurations
│   └── markets.yaml                       # Market-specific settings
│
├── data/
│   ├── output/
│   │   └── reports/                       # Generated reports (demo)
│   └── temp/
│       └── .gitkeep                       # Temporary files
│
├── scripts/
│   ├── setup_apis.py                      # API setup & validation script
│   ├── test_demo.py                       # Demo runner script
│   └── run_research.py                    # Command-line research tool
│
├── docs/
│   ├── README.md                          # Project overview
│   ├── ARCHITECTURE.md                    # Architecture details
│   ├── API_INTEGRATION.md                 # API integration guide
│   └── DEMO_GUIDE.md                      # Demo presentation guide
│
├── .env.example                           # Environment variables template
├── .gitignore                             # Git ignore rules
├── requirements.txt                       # Python dependencies
├── setup.py                               # Package setup
├── README.md                              # Quick start guide
├── FEATURES.md                            # Feature list
└── PROJECT_STRUCTURE.md                   # This file
```

---

## 📦 Component Details

### 🤖 Agents (`src/agents/`)

#### Manager Agent
**Purpose:** Orchestrates the entire research workflow

**Files:**
- `manager_agent.py` - Main agent loop, state machine
- `task_parser.py` - NLP parsing of user requests
- `task_decomposer.py` - Break down into actionable sub-tasks
- `report_generator.py` - Aggregate results and create report

**Key Responsibilities:**
- Poll Vibe for new cards
- Parse and understand requests
- Create sub-task cards
- Monitor worker progress
- Synthesize final report

#### Worker Agents
**Purpose:** Execute specific research tasks

**Files:**
- `base_worker.py` - Common worker functionality
- `search_agent.py` - Google search and result extraction
- `scraper_agent.py` - Website navigation and scraping
- `pricing_agent.py` - Specialized pricing extraction

**Key Responsibilities:**
- Pick up assigned tasks from Vibe
- Execute research actions
- Post findings to Vibe cards
- Handle errors and retries

---

### 🔌 Integrations (`src/integrations/`)

#### Vibe Client (`vibe_client.py`)
```python
class VibeClient:
    - get_cards()
    - create_card()
    - update_card()
    - add_comment()
    - move_card_to_column()
```

#### Dedalus Client (`dedalus_client.py`)
```python
class DedalusClient:
    - deploy_agent()
    - get_agent_status()
    - send_message()
    - receive_message()
```

#### Manus Client (`manus_client.py`)
```python
class ManusClient:
    - create_browser_session()
    - navigate()
    - extract_text()
    - screenshot()
    - close_session()
```

#### DeepL Client (`deepl_client.py`)
```python
class DeepLClient:
    - translate_text()
    - translate_batch()
    - detect_language()
    - write_improve()  # DeepL Write API
```

---

### 📊 Models (`src/models/`)

#### Task Model (`task.py`)
```python
@dataclass
class Task:
    id: str
    title: str
    description: str
    type: TaskType  # MAIN, SEARCH, EXTRACT, SYNTHESIZE
    status: TaskStatus  # TODO, IN_PROGRESS, DONE
    market: str
    parent_id: Optional[str]
    assigned_agent: Optional[str]
    created_at: datetime
    updated_at: datetime
```

#### Competitor Model (`competitor.py`)
```python
@dataclass
class Competitor:
    name: str
    country: str
    website: str
    description: str
    pricing: Dict[str, Any]
    features: List[str]
    contact: Dict[str, str]
    found_at: datetime
```

#### Report Model (`report.py`)
```python
@dataclass
class Report:
    title: str
    summary: str
    competitors: List[Competitor]
    market_insights: List[str]
    pricing_analysis: Dict[str, Any]
    recommendations: List[str]
    generated_at: datetime
```

---

### ⚙️ Services (`src/services/`)

#### Orchestration Service (`orchestration_service.py`)
- Coordinate agent lifecycle
- Manage task queue
- Handle parallel execution
- Aggregate results

#### Translation Service (`translation_service.py`)
- Batch translation optimization
- Cache translations
- Language detection
- Format preservation

#### Search Service (`search_service.py`)
- Build search queries
- Handle localized search
- Extract and rank results
- Filter irrelevant results

#### Extraction Service (`extraction_service.py`)
- Parse HTML/JSON
- Extract structured data
- Clean and normalize data
- Handle various formats

---

### 🛠️ Utils (`src/utils/`)

#### Logger (`logger.py`)
```python
- setup_logger()
- log_agent_action()
- log_api_call()
- log_error()
```

#### Config (`config.py`)
```python
- load_config()
- get_api_keys()
- get_agent_config()
- validate_config()
```

#### Helpers (`helpers.py`)
```python
- parse_market_from_text()
- format_currency()
- clean_text()
- extract_urls()
```

---

### 🧪 Tests (`tests/`)

#### Unit Tests
- Test individual components in isolation
- Mock external APIs
- Fast execution

#### Integration Tests
- Test component interactions
- Test full workflows
- Use test fixtures

#### Fixtures
- Sample Vibe cards
- Mock API responses
- Test datasets

---

### ⚙️ Configuration (`config/`)

#### `config.yaml`
```yaml
api:
  vibe:
    base_url: ""
    api_key: ""
  dedalus:
    base_url: ""
    api_key: ""
  manus:
    base_url: ""
    api_key: ""
  deepl:
    api_key: ""
    
settings:
  max_parallel_agents: 5
  request_timeout: 30
  retry_attempts: 3
```

#### `agents.yaml`
```yaml
manager:
  polling_interval: 10
  max_subtasks: 20
  
worker:
  max_search_results: 15
  scrape_timeout: 30
  max_pages_per_site: 5
```

#### `markets.yaml`
```yaml
germany:
  google_domain: "google.de"
  language: "de"
  currency: "EUR"
  search_suffixes: ["deutschland", "kaufen"]
  
japan:
  google_domain: "google.co.jp"
  language: "ja"
  currency: "JPY"
  search_suffixes: ["日本", "購入"]
```

---

### 📜 Scripts (`scripts/`)

#### `setup_apis.py`
- Validate API keys
- Test connectivity
- Initialize configurations

#### `test_demo.py`
- Run canned demo scenario
- Generate sample report
- Validate workflow

#### `run_research.py`
```bash
python scripts/run_research.py \
  --query "AI dog collars" \
  --markets "germany,japan" \
  --competitors 10
```

---

## 🔄 Data Flow Architecture

```
┌─────────────────┐
│  User creates   │
│  Vibe Card      │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│  Manager Agent  │◄────┐
│  (Dedalus Labs) │     │
└────────┬────────┘     │
         │              │
         ├─► Parse Task │
         │              │
         ├─► Decompose  │
         │              │
         ▼              │
┌─────────────────┐     │
│  Create         │     │
│  Sub-task Cards │     │
│  (Vibe)         │     │
└────────┬────────┘     │
         │              │
         ▼              │
┌─────────────────────────────────┐
│  Worker Agents (Parallel)       │
│  ┌────────────┐  ┌────────────┐│
│  │ German     │  │ Japanese   ││
│  │ Agent      │  │ Agent      ││
│  └──────┬─────┘  └──────┬─────┘│
└─────────┼────────────────┼──────┘
          │                │
          ▼                ▼
┌─────────────────┐  ┌─────────────────┐
│  Manus.im       │  │  Manus.im       │
│  Browser Agent  │  │  Browser Agent  │
│  (google.de)    │  │  (google.co.jp) │
└────────┬────────┘  └────────┬────────┘
         │                    │
         ├─► Scrape Data      │
         │                    │
         ▼                    ▼
┌─────────────────────────────────┐
│  DeepL API                      │
│  (Translate DE→EN, JA→EN)       │
└────────┬────────────────────────┘
         │
         ▼
┌─────────────────┐
│  Post Results   │
│  to Vibe Cards  │
└────────┬────────┘
         │
         │ (All subtasks done)
         │
         ▼
┌─────────────────┐
│  Manager Agent  │──┐
│  Aggregates     │  │
└────────┬────────┘  │
         │           │
         ▼           │
┌─────────────────┐  │
│  DeepL Write    │  │
│  Generate Report│  │
└────────┬────────┘  │
         │           │
         ▼           │
┌─────────────────┐  │
│  Post Final     │  │
│  Report to Card │  │
└─────────────────┘  │
         │           │
         └───────────┘
```

---

## 🎯 Key Files for Demo

1. **`src/main.py`** - Start here, shows entire flow
2. **`src/agents/manager/manager_agent.py`** - Core orchestration
3. **`src/integrations/vibe_client.py`** - Visual updates
4. **`src/integrations/manus_client.py`** - Browser automation
5. **`src/integrations/deepl_client.py`** - Translation magic
6. **`config/config.yaml`** - Easy configuration

---

## 📝 File Size Estimates (for Hackathon)

| Component | Files | Lines of Code |
|-----------|-------|---------------|
| Agents | 7 files | ~800 lines |
| Integrations | 4 files | ~600 lines |
| Models | 4 files | ~200 lines |
| Services | 4 files | ~500 lines |
| Utils | 4 files | ~300 lines |
| Main | 1 file | ~150 lines |
| **Total** | **24 files** | **~2,550 lines** |

**Realistic for hackathon:** Yes! Focus on core features, mock some integrations if needed.

---

## 🚀 Implementation Priority

### Phase 1: Foundation (Hours 1-4)
1. Set up project structure
2. Create basic models
3. Implement Vibe client
4. Create simple manager agent loop

### Phase 2: Core Features (Hours 5-12)
1. Task parser and decomposer
2. Worker agent framework
3. Manus.im integration
4. DeepL integration

### Phase 3: Demo Polish (Hours 13-16)
1. Report generation
2. Error handling
3. Logging and visibility
4. Demo script and data

### Phase 4: Testing & Presentation (Hours 17-24)
1. End-to-end testing
2. Demo rehearsal
3. Documentation
4. Pitch preparation
