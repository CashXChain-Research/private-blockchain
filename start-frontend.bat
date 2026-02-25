@echo off
REM Start the Blockchain Frontend Server (Windows)

echo.
echo ========================================
echo ^(G^) Starting Blockchain Frontend Server
echo ========================================
echo.

REM Check if virtual environment exists
if not exist ".venv" (
    echo [!] Virtual environment not found!
    echo Please run: python -m venv .venv
    echo Then: .venv\Scripts\pip install flask web3
    pause
    exit /b 1
)

REM Activate virtual environment
call .venv\Scripts\activate.bat

REM Check if validators are running
echo Checking blockchain connection...
powershell -Command "& {try { $response = Invoke-WebRequest -Uri 'http://127.0.0.1:8545' -Method POST -Headers @{'Content-Type'='application/json'} -Body '{\"jsonrpc\":\"2.0\",\"method\":\"eth_blockNumber\",\"params\":[],\"id\":1}' -TimeoutSec 2 -ErrorAction SilentlyContinue; if ($null -eq $response) { exit 1 } else { exit 0 } } catch { exit 1 } }" 2>nul

if errorlevel 1 (
    echo.
    echo [WARNING] Cannot connect to blockchain at http://127.0.0.1:8545
    echo.
    echo Make sure validators are running:
    echo   start-all.bat
    echo.
    echo Continuing anyway (will connect when validators start)...
    echo.
)

REM Install Flask if not already installed
python -m pip show flask >nul 2>&1
if errorlevel 1 (
    echo Installing Flask...
    python -m pip install flask -q
)

REM Install web3 if not already installed
python -m pip show web3 >nul 2>&1
if errorlevel 1 (
    echo Installing web3...
    python -m pip install web3 -q
)

echo.
echo [*] Starting frontend server...
echo.

python blockchain_frontend.py

pause
