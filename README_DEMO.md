# Global Market Research AI - Demo Instructions

## Quick Start

**Step 1: Launch the System**
```
DEMO_START.bat
```
Double-click the file or run from command line.

**Step 2: Create a Task**
- Open Vibe Kanban (will start automatically)
- Navigate to project: "global-market-research-ai"
- Create a card in "To Do" column
- Example: "Research CRM software in Germany"

**Step 3: Watch It Work**
- Terminal shows agent activity
- Card moves through workflow
- Results appear in completed card

## System Architecture

**AI Agents:**
- Manager Agent: Orchestrates workflow
- Search Worker: Competitor discovery
- Extract Worker: Pricing analysis
- Scrape Worker: Web data extraction
- Synthesize Worker: Report generation

**API Integrations:**
- Google Search API: Real-time competitor discovery
- Manus.im API: Web scraping and data extraction
- DeepL API: Multi-language translation
- Vibe Kanban: Task management and workflow

## Troubleshooting

**Vibe Kanban won't start:**
- Open Task Manager
- End "vibe-kanban.exe"
- Run DEMO_START.bat again

**Agents not detecting cards:**
- Check Vibe Kanban is running
- Verify you're in correct project
- Cards must be in "To Do" status

**API errors:**
- System automatically falls back to mock data
- Check .env file for API keys

## File Structure

```
global-market-research-ai/
├── DEMO_START.bat          # Main demo launcher
├── launch.py               # Agent team launcher
├── src/
│   ├── agents/
│   │   ├── manager/       # Manager agent
│   │   └── worker/        # Worker agents
│   └── integrations/      # API clients
├── .env                    # API configuration
└── README.md              # This file
```

## Demo Tips

- Clear old cards before demo
- Show parallel processing by creating multiple cards
- Highlight real API calls in terminal
- Emphasize autonomous decision-making

Good luck!
