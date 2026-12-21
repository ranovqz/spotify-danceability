@echo off
cd /d "%~dp0"
chcp 65001 >nul
set "PYTHONUTF8=1"
set "PY=.venv\Scripts\python.exe"
if exist "%PY%" goto check
set "BASE=%LocalAppData%\Programs\Python\Python313\python.exe"
if not exist "%BASE%" set "BASE=python"
"%BASE%" -m venv .venv
if errorlevel 1 goto failed
:check
"%PY%" -c "import numpy, matplotlib" 2>nul
if not errorlevel 1 goto start
"%PY%" -m pip install -r requirements.txt
if errorlevel 1 goto failed
:start
"%PY%" src\main.py
if errorlevel 1 goto failed
echo.
echo Готово. Результаты в results\answers.txt, графики в charts.
pause
exit /b 0
:failed
echo Проверь установку Python и сообщения об ошибке выше.
pause
exit /b 1
