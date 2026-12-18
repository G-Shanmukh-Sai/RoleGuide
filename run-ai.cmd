@echo off
setlocal
cd /d "%~dp0"
if not defined GEMINI_API_KEY (
  echo Enter your own Gemini API key from https://aistudio.google.com/apikey
  echo The key input is visible in this CMD window and is not saved to a file.
  set /p "GEMINI_API_KEY=Gemini API key: "
)
if not defined GEMINI_API_KEY (
  echo No API key provided. Use run.cmd to browse without AI.
  exit /b 1
)
if not defined GEMINI_MODEL set "GEMINI_MODEL=gemini-3.5-flash-lite"
call run.cmd
exit /b %errorlevel%
