@echo off
setlocal
cd /d "%~dp0src"
where javac >nul 2>&1
if errorlevel 1 (
  echo JDK 17 or newer is required. Run javac -version to check.
  exit /b 1
)
if not exist backend\out mkdir backend\out
javac -encoding UTF-8 --release 17 -d backend\out backend\src\RoleGuide.java backend\src\Interview.java
if errorlevel 1 exit /b 1
java -cp backend\out RoleGuide
exit /b %errorlevel%
