# Architecture Overview - Global Market Research AI Team

## 🎯 Core Concept

**You are NOT building a Vibe Kanban plugin or extension.**

Instead, you are building a **separate, external team of AI agents** that use Vibe Kanban as the central "message bus" or "project dashboard."

---

## 🏗️ System Architecture

### The Complete Workflow

```
┌─────────────────────────────────────────────────────────────┐
│  HUMAN USER                                                  │
│  • Opens Vibe Kanban (npx vibe-kanban locally)              │
│  • Creates ONE card: "Research eco-friendly sneakers        │
│    in France and South Korea"                               │
└────────────────────┬────────────────────────────────────────┘
                     │
                     ▼
┌─────────────────────────────────────────────────────────────┐
│  VIBE KANBAN (Message Bus / Dashboard)                      │
│  • Acts as central communication hub                        │
│  • Displays all tasks and progress visually                 │
│  • API accessible by all agents                             │
└────────────────────┬────────────────────────────────────────┘
                     │
                     ▼ (Polls via API)
┌─────────────────────────────────────────────────────────────┐
│  MANAGER AGENT (Your Hackathon Project - Head Chef)         │
│  • WHERE: Hosted on Dedalus Labs                            │
│  • WHAT: Watches Vibe Kanban API constantly                 │
│  • WHEN: Sees new card → Springs into action                │
│                                                              │
│  JOB:                                                        │
│  1. Read card title                                         │
│  2. Parse: "eco-friendly sneakers" + "France" + "S.Korea"  │
│  3. Break into sub-tasks                                    │
│  4. Create NEW cards on Vibe board:                         │
│     - "Find 10 sneaker blogs in France"                     │
│     - "Find 10 sneaker blogs in South Korea"                │
│     - "Scrape coolsneakers.fr for pricing"                  │
│     - "Scrape seoulstyle.kr for reviews"                    │
└────────────────────┬────────────────────────────────────────┘
                     │
                     ▼ (Creates sub-task cards)
┌─────────────────────────────────────────────────────────────┐
│  VIBE KANBAN (Updated with Sub-tasks)                       │
│  • Original card still in "To Do"                           │
│  • 4 new sub-task cards created                             │
│  • Each tagged/labeled for workers                          │
└────────────────────┬────────────────────────────────────────┘
                     │
                     ▼ (Watched by workers)
┌─────────────────────────────────────────────────────────────┐
│  WORKER AGENTS (Line Cooks - Manus.im)                      │
│  • WHERE: Also hosted on Dedalus Labs                       │
│  • WHAT: Manus.im agents with browser automation            │
│  • WATCHING: Vibe Kanban for tasks with "Scraping" label   │
│                                                              │
│  ACTION LOOP (Example: Korean agent):                       │
│  1. Grab "Scrape seoulstyle.kr for reviews" card           │
│  2. Move card to "In Progress"                              │
│  3. Use Manus.im → Navigate to seoulstyle.kr                │
│  4. Use Manus.im → Find and extract reviews (in Korean)     │
│  5. Send Korean text → DeepL API → Get English back         │
│  6. Post English translation as COMMENT on Vibe card        │
│  7. Move card to "Done"                                     │
└────────────────────┬────────────────────────────────────────┘
                     │
                     ▼ (All sub-tasks complete)
┌─────────────────────────────────────────────────────────────┐
│  VIBE KANBAN (All Sub-tasks in "Done")                      │
│  • French blog search: Done ✓                               │
│  • Korean blog search: Done ✓                               │
│  • Pricing scrape: Done ✓                                   │
│  • Review scrape: Done ✓ (with translated comments)        │
└────────────────────┬────────────────────────────────────────┘
                     │
                     ▼ (Manager sees completion)
┌─────────────────────────────────────────────────────────────┐
│  MANAGER AGENT (Final Assembly)                             │
│  • Sees all sub-tasks are "Done"                            │
│  • Reads ALL comments from sub-task cards                   │
│  • Aggregates translated data                               │
│  • Uses DeepL Write API → Polished summary                  │
│  • Posts summary on ORIGINAL card                           │
│  • Moves original card to "Done"                            │
└────────────────────┬────────────────────────────────────────┘
                     │
                     ▼
┌─────────────────────────────────────────────────────────────┐
│  DONE! 🎉                                                    │
│  • User sees completed research on Vibe board               │
│  • All data visible in card comments                        │
│  • Professional summary ready                               │
└─────────────────────────────────────────────────────────────┘
```

---

## 🍽️ Restaurant Analogy (Perfect!)

| Role | Restaurant | Your System |
|------|-----------|-------------|
| **Customer** | You, placing an order | Human user creating Vibe card |
| **Order Rail** | Central ticket system | **Vibe Kanban** (message bus) |
| **Head Chef** | Reads order, breaks it down | **Manager Agent** (Dedalus Labs) |
| **Tickets** | "Chop Onions", "Grill Steak" | Sub-task cards on Vibe |
| **Line Cooks** | Grab tickets, execute | **Worker Agents** (Manus.im on Dedalus) |
| **Recipe Book** | French cookbook | **DeepL API** (translation tool) |
| **Pass** | Completed items | Sub-tasks in "Done" column |
| **Final Plate** | Assembled by Head Chef | **Final Report** on original card |
| **Served** | Order marked complete | Original card moved to "Done" |

---

## 🔑 Key Principles

### 1. **Vibe Kanban = Communication Hub**
- NOT extending Vibe
- NOT a plugin
- **Using Vibe's API** as the coordination layer
- Visual dashboard for humans to watch agents work

### 2. **Manager Agent = Orchestrator**
- Hosted on **Dedalus Labs**
- Constantly **polls Vibe Kanban API**
- **Creates** sub-task cards
- **Reads** completed sub-tasks
- **Posts** final reports

### 3. **Worker Agents = Executors**
- Hosted on **Dedalus Labs**
- Powered by **Manus.im** (browser automation)
- **Watch** Vibe for assigned tasks
- **Use DeepL** as a tool during execution
- **Post results** back to Vibe

### 4. **DeepL = Translation Tool**
- **NOT a hosting platform**
- Used by workers to translate scraped content
- Used by manager to polish final reports
- Simple API calls

---

## 🎯 Best Use of Each Technology

### Vibe Kanban ✅
**Best Use:** Message bus / visual workflow tracker
- ✅ Task creation
- ✅ Progress tracking
- ✅ Comment system for results
- ✅ Visual representation

### Dedalus Labs ✅
**Best Use:** Agent hosting platform
- ✅ Host Manager Agent
- ✅ Host Worker Agents
- ✅ Provide runtime for agent logic

### Manus.im ✅
**Best Use:** Browser automation ("hands")
- ✅ Navigate websites
- ✅ Scrape content
- ✅ Extract data
- ✅ Handle dynamic pages

### DeepL ✅
**Best Use:** Translation service ("tool")
- ✅ Translate scraped content
- ✅ Polish final reports with DeepL Write
- ✅ Support 30+ languages

---

## 💻 Implementation Details

### Manager Agent (src/agents/manager/)
```python
class ManagerAgent:
    def __init__(self, vibe_client, dedalus_client):
        self.vibe = vibe_client
        self.dedalus = dedalus_client
    
    async def run(self):
        """Main polling loop"""
        while True:
            # 1. Poll Vibe Kanban API
            new_cards = await self.vibe.get_cards(column="To Do")
            
            for card in new_cards:
                # 2. Parse the card
                task = self.parse_card(card)
                
                # 3. Break into sub-tasks
                subtasks = self.decompose_task(task)
                
                # 4. Create new cards on Vibe
                for subtask in subtasks:
                    await self.vibe.create_card(subtask)
            
            await asyncio.sleep(10)  # Poll every 10 seconds
```

### Worker Agent (src/agents/worker/)
```python
class WorkerAgent:
    def __init__(self, vibe_client, manus_client, deepl_client):
        self.vibe = vibe_client
        self.manus = manus_client
        self.deepl = deepl_client
    
    async def run(self):
        """Worker polling loop"""
        while True:
            # 1. Watch Vibe for assigned tasks
            my_tasks = await self.vibe.get_cards(
                label="Scraping",
                column="To Do"
            )
            
            for task in my_tasks:
                # 2. Claim task
                await self.vibe.move_card(task.id, "In Progress")
                
                # 3. Use Manus.im to scrape
                content = await self.manus.scrape(task.url)
                
                # 4. Use DeepL to translate
                translated = await self.deepl.translate(
                    text=content,
                    target_lang="EN"
                )
                
                # 5. Post result to Vibe
                await self.vibe.add_comment(task.id, translated)
                
                # 6. Mark complete
                await self.vibe.move_card(task.id, "Done")
            
            await asyncio.sleep(10)
```

---

## 🚀 Deployment

### Where Each Component Runs:

1. **Vibe Kanban**
   - Runs locally: `npx vibe-kanban`
   - Or deployed to web (doesn't matter for agents)

2. **Manager Agent**
   - Deployed to: **Dedalus Labs**
   - Language: Python
   - Dependencies: Vibe client, task parser

3. **Worker Agents**
   - Deployed to: **Dedalus Labs**
   - Language: Python
   - Dependencies: Vibe client, Manus.im client, DeepL client

4. **APIs (Manus, DeepL)**
   - Cloud services
   - Accessed via HTTP/REST

---

## ✅ This Architecture is Perfect Because:

1. ✅ **Separation of Concerns**
   - Vibe = UI/Message Bus
   - Dedalus = Agent Runtime
   - Manus = Browser Automation
   - DeepL = Translation

2. ✅ **Visual & Transparent**
   - Anyone can watch agents work on Vibe board
   - Clear progress tracking
   - Visible results in comments

3. ✅ **Scalable**
   - Add more workers easily
   - Parallel execution naturally
   - Market-specific agents

4. ✅ **Best Use of Each Tool**
   - Each technology used for its strength
   - No overlapping responsibilities
   - Clean integration points

---

## 📝 Summary

**You are building:** An external, autonomous AI agent system

**Vibe Kanban is:** Your message bus and visual dashboard (NOT extending it)

**Manager runs on:** Dedalus Labs (watching Vibe API)

**Workers run on:** Dedalus Labs (using Manus.im for browsing, DeepL for translation)

**The flow:** User → Vibe → Manager → Vibe → Workers → Vibe → Manager → Vibe → User

**The result:** One sentence input → Complete market research visible on Kanban board

---

## 🎯 You're 100% on the Right Track! ✅

Your current project structure perfectly supports this architecture. The only thing left is implementation!
