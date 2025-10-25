# HACKATHON QUICK START GUIDE 🚀

## Project: Global Market Research AI Team

### 📦 What You've Got

A complete project structure for an autonomous AI agent system that:
- Takes one simple task card input
- Breaks it into sub-tasks automatically
- Runs multiple agents in parallel across different markets
- Translates foreign content
- Generates professional research reports

### 🎯 Core Features Implemented (Structure)

✅ **10 Key Features** (See FEATURES.md for details):
1. Natural Language Task Input
2. Intelligent Task Decomposition
3. Multi-Market Parallel Research
4. Automated Competitor Discovery
5. Browser Automation & Web Scraping
6. Multi-Language Translation
7. Pricing & Feature Extraction
8. AI-Powered Report Generation
9. Real-Time Progress Tracking
10. Error Handling & Retry Logic

### 📂 Project Structure

```
global-market-research-ai/
├── src/                    # Main source code
│   ├── agents/            # Manager & Worker agents
│   ├── integrations/      # API clients (Vibe, Dedalus, Manus, DeepL)
│   ├── models/            # Data models
│   ├── services/          # Business logic
│   └── utils/             # Helpers & config
├── tests/                  # Unit & integration tests
├── config/                 # Configuration files
├── data/                   # Output & temp storage
├── scripts/                # Setup & demo scripts
└── docs/                   # Documentation
```

### 🔧 Technology Stack (Hackathon-Optimized)

**Simplified for speed:**
- Python 3.10+ with asyncio
- No database (JSON files for persistence)
- No Docker/K8s (direct deployment)
- No complex monitoring (simple logging)

**APIs:**
- Vibe Kanban (task board)
- Dedalus Labs (agent hosting)
- Manus.im (browser automation)
- DeepL (translation & writing)

### 🚀 Next Steps

#### Option 1: Start Coding (Recommended)
```bash
cd global-market-research-ai
pip install -r requirements.txt
cp .env.example .env
# Edit .env with your API keys
```

Then implement in this order:
1. **Phase 1 (4 hours)**: Core models & Vibe integration
2. **Phase 2 (8 hours)**: Manager agent & Worker framework
3. **Phase 3 (4 hours)**: API integrations (Manus, DeepL)
4. **Phase 4 (8 hours)**: Testing, demo data, polish

#### Option 2: Review Documentation
- Read `FEATURES.md` - Detailed feature breakdown
- Read `PROJECT_STRUCTURE.md` - Architecture deep-dive
- Check `config/*.yaml` - See all configurations

#### Option 3: Create Demo First
Build a working demo with mock data:
1. Create fake API responses
2. Simulate agent workflow
3. Show visual progression on Vibe board
4. Generate sample report
5. Perfect the pitch!

### 📊 Complexity Estimate

**Total Lines of Code:** ~2,500 lines
**Realistic for Hackathon:** ✅ YES
**Time to MVP:** 20-24 hours with 2-3 developers

**Breakdown:**
- Core functionality: ~1,500 lines
- API integrations: ~600 lines
- Models & utilities: ~400 lines

### 🎬 Demo Strategy

**5-Minute Demo Flow:**
1. Show empty Vibe board
2. Create one card: "Research AI dog collars in Germany and Japan"
3. Watch manager create 5 sub-task cards
4. Show worker agents claiming tasks (logs)
5. Display real-time updates on Vibe board
6. Show translation in action (German → English)
7. Reveal final professional report
8. **Boom!** One sentence → Complete market research

### 💡 Judging Criteria Alignment

**Technical Complexity:** ⭐⭐⭐⭐⭐
- Multi-agent coordination
- Async parallel processing
- 4 different API integrations
- Real-time translation
- Sophisticated task decomposition

**Real-World Impact:** ⭐⭐⭐⭐⭐
- Solves actual startup problem
- Reduces research time: Days → Minutes
- Eliminates language barriers
- Scales globally instantly
- Production-ready architecture

### 🎓 Hackathon Tips

1. **Start with Mock Data**: Get the demo working with fake data first
2. **Visual Impact**: Vibe board updates are your "wow factor"
3. **Keep Scope Realistic**: Focus on 2 markets (Germany, Japan) for demo
4. **Error Handling**: Show what happens when things go wrong
5. **Polish the Pitch**: The story matters as much as the code

### 📝 Documentation Checklist

- ✅ README.md (Quick overview)
- ✅ FEATURES.md (Detailed feature list)
- ✅ PROJECT_STRUCTURE.md (Architecture)
- ✅ Config files (All APIs configured)
- ✅ Test fixtures (Sample data ready)
- ⏳ Implementation (Your turn!)

### 🆘 Need Help?

**Common Issues:**
- API keys not working? Check .env file
- Import errors? Make sure to `pip install -r requirements.txt`
- Async issues? Remember to use `await` with async functions

**Where to Start:**
1. Look at `tests/fixtures/` for sample data structure
2. Check `config/` to understand the settings
3. Start coding in `src/agents/manager/task_parser.py` (simplest)

---

## Ready to Build? 🔨

Pick your next step:
- **Want to start implementing?** Say "start with task parser" or "build the manager agent"
- **Need more planning?** Say "create implementation plan" or "design the API clients"
- **Want to see code?** Say "show me manager agent code" or "create the models"

Good luck with the hackathon! 🚀
