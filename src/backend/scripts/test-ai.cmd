@echo off
setlocal
cd /d "%~dp0..\.."
if not defined GEMINI_API_KEY (
  echo Use a private Gemini API key. Input is visible and not saved.
  set /p "GEMINI_API_KEY=Gemini API key: "
)
if not defined GEMINI_API_KEY exit /b 1
if not defined GEMINI_MODEL set "GEMINI_MODEL=gemini-3.5-flash-lite"
if not exist backend\out mkdir backend\out
javac -encoding UTF-8 --release 17 -d backend\out backend\src\RoleGuide.java backend\src\Interview.java
if errorlevel 1 exit /b 1
java -cp backend\out Interview
exit /b %errorlevel%
