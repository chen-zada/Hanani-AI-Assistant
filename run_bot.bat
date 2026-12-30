@echo off
cd /d "%~dp0"
echo Starting the bot... (close this window to stop it)
python -m streamlit run app.py
pause
