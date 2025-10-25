# 🚀 Demo Quick Start Guide

## ⚠️ Important: Vibe Kanban Issue

If you get an `EPERM: operation not permitted` error when starting vibe-kanban:

**Solution:** Start Vibe Kanban from Windows Start Menu instead:
1. Press Windows key
2. Type "Vibe Kanban"
3. Click to open

OR close any running vibe-kanban instances first:
1. Open Task Manager (Ctrl+Shift+Esc)
2. Find "vibe-kanban.exe" 
3. End task
4. Then run `vibe-kanban` again

---

## 🎯 Demo Launch (Recommended Method)

**Step 1: Start Vibe Kanban**
- Open from Windows Start Menu: Search "Vibe Kanban"
- OR if not running, use terminal: `vibe-kanban`

**Step 2: Start AI Agents**
```bash
python launch.py
```

**That's it!** The agents are now watching for cards.

---

## 🚀 Using the System

1. **Open Vibe Kanban** (desktop app window)
2. **Navigate to project:** `global-market-research-ai`
3. **Create a card** in the "To Do" column with a research request

### Example Requests:
- "Research CRM software competitors in Germany"
- "Research smart speakers in Japan"
- "Research electric vehicles in France"

4. **Watch the terminal** - you'll see agents processing
5. **Check Vibe Kanban** - card moves through workflow
6. **View results** - click on the completed card

---

## 🛑 Stopping the System

**To stop agents:**
- Press `Ctrl+C` in the terminal

**To stop Vibe Kanban:**
- Close the Vibe Kanban window
- Or use Task Manager

---

## 🔧 Troubleshooting

### "Vibe Kanban not found"
- Make sure vibe-kanban is installed
- Check if it's in your PATH

### "No cards detected"
- Verify Vibe Kanban is running
- Check you're in the right project: `global-market-research-ai`
- Cards must be in "To Do" status

### "API errors"
- Check `.env` file has valid API keys
- System will fallback to mock data automatically

---

## 📊 Demo Tips

- **Start clean:** Clear old cards before demo
- **Show parallel:** Create 3-5 cards at once to show scale
- **Explain while running:** Point out real API calls in terminal
- **Have backup:** Screen recording just in case

---

## 🎤 Demo Script

1. **Hook:** "Market research in 30 seconds across 5 countries"
2. **Setup:** Run `start_demo.bat`
3. **Action:** Create card in Vibe Kanban
4. **Show:** Terminal logs + card moving
5. **Result:** Show completed report
6. **Scale:** Create 5 cards simultaneously
7. **Close:** "ChatGPT is a tool. We built a team."

Good luck! 🍀
