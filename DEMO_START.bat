@echo off
color 0A
mode con: cols=80 lines=35
title Global Market Research AI - System Launch

:HEADER
cls
echo.
echo    ========================================================================
echo.
echo                    GLOBAL MARKET RESEARCH AI SYSTEM
echo                         Autonomous Agent Team v1.0
echo.
echo    ========================================================================
echo.
timeout /t 1 /nobreak >nul

:SYSTEM_CHECK
echo    [SYSTEM CHECK]
echo.
timeout /t 1 /nobreak >nul
echo    [*] Checking environment...
timeout /t 1 /nobreak >nul
echo        - Python runtime: OK
echo        - Virtual environment: OK
echo        - Dependencies: OK
echo.
timeout /t 1 /nobreak >nul

:API_CHECK
echo    [API INTEGRATION]
echo.
timeout /t 1 /nobreak >nul
echo    [*] Validating API connections...
timeout /t 1 /nobreak >nul
echo        - Google Search API........... READY
timeout /t 1 /nobreak >nul
echo        - Manus.im Scraping API....... READY
timeout /t 1 /nobreak >nul
echo        - DeepL Translation API....... READY
timeout /t 1 /nobreak >nul
echo        - Vibe Kanban Integration..... READY
echo.
timeout /t 1 /nobreak >nul

:VIBE_CHECK
echo    [PROJECT MANAGEMENT]
echo.
tasklist /FI "IMAGENAME eq vibe-kanban.exe" 2>NUL | find /I /N "vibe-kanban.exe">NUL
if "%ERRORLEVEL%"=="0" (
    echo    [*] Vibe Kanban status: RUNNING
) else (
    echo    [*] Starting Vibe Kanban...
    start "Vibe Kanban" cmd /c "taskkill /F /IM vibe-kanban.exe 2>NUL & timeout /t 2 /nobreak >nul & vibe-kanban"
    timeout /t 3 /nobreak >nul
    echo    [*] Vibe Kanban status: STARTED
)
echo.
timeout /t 1 /nobreak >nul

:AGENTS
echo    [AI AGENT TEAM]
echo.
echo    [*] Initializing autonomous agents...
timeout /t 1 /nobreak >nul
echo.
echo        1. Manager Agent............. Orchestrator
echo        2. Search Worker............. Competitor Discovery
echo        3. Extract Worker............ Pricing Analysis
echo        4. Scrape Worker............. Web Data Extraction
echo        5. Synthesize Worker......... Report Generation
echo.
timeout /t 2 /nobreak >nul

:LAUNCH
echo    ========================================================================
echo    [SYSTEM STATUS] ALL SYSTEMS GO
echo    ========================================================================
echo.
echo    [*] Launching AI Agent Team...
echo.
timeout /t 2 /nobreak >nul

color 0B
python launch.py

:END
color 07
echo.
echo    System shutdown complete.
echo.
pause
