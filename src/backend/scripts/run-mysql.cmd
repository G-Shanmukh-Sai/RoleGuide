@echo off
setlocal
cd /d "%~dp0..\.."
where javac >nul 2>&1
if errorlevel 1 (
  echo JDK 17 or newer is required.
  exit /b 1
)
if not exist backend\lib mkdir backend\lib
if not exist backend\lib\mysql-connector-j-9.3.0.jar (
  echo Downloading MySQL JDBC driver - first run only...
  curl.exe --fail --location --retry 2 "https://repo.maven.apache.org/maven2/com/mysql/mysql-connector-j/9.3.0/mysql-connector-j-9.3.0.jar" -o backend\lib\mysql-connector-j-9.3.0.jar.tmp
  if errorlevel 1 (
    echo Download failed. Check your internet connection.
    exit /b 1
  )
  move /y backend\lib\mysql-connector-j-9.3.0.jar.tmp backend\lib\mysql-connector-j-9.3.0.jar >nul
)
if not defined DB_USER set "DB_USER=root"
if not defined DB_PASSWORD (
  echo Enter your MySQL password when prompted. It will not be saved.
  set /p "DB_PASSWORD=MySQL password: "
)
if not exist backend\out mkdir backend\out
javac -encoding UTF-8 --release 17 -d backend\out backend\src\RoleGuide.java backend\src\Interview.java
if errorlevel 1 exit /b 1
java -cp "backend/out;backend/lib/*" RoleGuide --mysql
exit /b %errorlevel%
