# Global Market Research AI Team 🌍🤖

> **Hackathon Project**: An autonomous multi-agent system that conducts competitive market research across global markets using AI agents.

## ⚡ Important: What This Project Is

**This is NOT a Vibe Kanban extension or plugin.**

This is a **separate, external AI agent system** that uses Vibe Kanban as a "message bus" / "project dashboard" via its API.

- **Vibe Kanban** = Visual workflow & communication hub
- **Manager Agent** = Orchestrator (hosted on Dedalus Labs)
- **Worker Agents** = Executors (hosted on Dedalus Labs, using Manus.im)
- **DeepL API** = Translation tool (used by agents)

## 🎯 The Pitch

A "one-click" autonomous research team for startup founders who need to quickly size up competition in new markets.

**Demo Flow:**
1. User creates a Vibe Kanban card: *"Research competitors for 'AI-powered dog collars' in Germany and Japan"*
2. Manager Agent (watching Vibe API) breaks this into sub-tasks and creates cards on Vibe
3. Worker Agents (watching Vibe API) run in parallel, using Manus.im to scrape websites
4. Agents use DeepL to translate foreign language content
5. Manager synthesizes everything into a polished report using DeepL Write and posts to Vibe

## ✨ Key Features

### Core Features (MVP for Hackathon)
- ✅ **Natural Language Task Input** - Simple card creation triggers entire workflow
- ✅ **Intelligent Task Decomposition** - Manager breaks down complex requests
- ✅ **Multi-Market Parallel Research** - Simultaneous research across countries
- ✅ **Automated Competitor Discovery** - Find companies via localized search
- ✅ **Multi-Language Translation** - DeepL API for accurate translations
- ✅ **Pricing & Feature Extraction** - Structured data from competitor sites
- ✅ **AI-Powered Report Generation** - DeepL Write for professional summaries
- ✅ **Real-Time Progress Tracking** - Updates on Vibe Kanban board

### Technical Highlights
- 🤖 **Multi-Agent System** - Manager + multiple Worker agents
- 🌐 **Browser Automation** - Manus.im for web scraping
- 🔄 **Parallel Execution** - Async processing for speed
- 🎨 **Visual Workflow** - All updates visible on Vibe board
- 🌍 **30+ Languages** - Support via DeepL API

## 🏗️ Technology Stack

**Core Technologies:**
- Python 3.10+ (async/await)
- asyncio & aiohttp (async operations)

**APIs & Services:**
- **Vibe Kanban** - Task management & visualization
- **Dedalus Labs** - Agent orchestration platform
- **Manus.im** - Browser automation agents
- **DeepL API** - Translation & writing enhancement

**Storage:**
- JSON files (simple data persistence)
- In-memory state (for demo)

## 🚀 Quick Start

```bash
# Install dependencies
pip install -r requirements.txt

# Configure APIs
cp .env.example .env
# Edit .env with your API keys

# Run the demo
python src/main.py
```

## 📊 Demo Scenario

**Input Card:**
```
Title: Research AI Dog Collar Market
Description: Research competitors for 'AI-powered dog collars' in Germany and Japan
```

**Output:**
- 10 German competitors found
- 10 Japanese competitors found
- Pricing data (translated to English)
- Feature comparison table
- Executive summary report

## 🎓 Hackathon Impact

**Technical Complexity:**
- Multi-agent coordination
- Parallel async processing
- Cross-platform API integration
- Real-time translation
- Web scraping at scale

**Real-World Impact:**
- Reduces market research time from days to minutes
- Eliminates language barriers
- Scales globally instantly
- Empowers startup founders with actionable insights

## 📝 License

MIT License - Built for [Hackathon Name] 2025
