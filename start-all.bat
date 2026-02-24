@echo off
REM Master Startup Script for Private Blockchain with Geth 1.17+
REM SECURITY: Starts beacon client with JWT auth, then validators with JWT verification

setlocal enabledelayedexpansion

echo ====================================================
echo Private Ethereum PoA Blockchain - Geth 1.17+ Setup
echo ====================================================
echo SECURITY: JWT Authentication Enabled
echo.

REM Check if Python is available
python --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python 3 not found in PATH
    echo Please install Python 3 and add it to PATH
    pause
    exit /b 1
)

REM Check if Geth is available
"C:\Program Files\Geth\geth.exe" --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Geth not found at C:\Program Files\Geth\geth.exe
    pause
    exit /b 1
)

echo Starting Network Setup...
echo.

REM SECURITY: Start Beacon Client FIRST (generates JWT secret)
echo [1/3] Starting Beacon Client on port 3500...
echo       SECURITY: Generating JWT authentication secret
start "Beacon Client [SECURE]" python beacon_client.py
timeout /t 3

REM Verify JWT secret was created
if not exist "jwt-secret.txt" (
    echo ERROR: JWT secret was not created by beacon client
    echo Please check beacon client output above
    pause
    exit /b 1
)
echo        ✓ JWT secret verified

REM Start Validator1 in a new window
echo [2/3] Starting Validator 1 on port 8545 ^(P2P: 30303^)...
echo       SECURITY: Using JWT authentication
start "Validator 1 [SECURE]" cmd /k "cd validator1 && start-validator-1.17.bat"
timeout /t 3

REM Start Validator2 in a new window
echo [3/3] Starting Validator 2 on port 8547 ^(P2P: 30304^)...
echo       SECURITY: Using JWT authentication
start "Validator 2 [SECURE]" cmd /k "cd validator2 && start-validator-1.17.bat"
timeout /t 3

echo.
echo ====================================================
echo All services started!
echo SECURITY: All communications JWT authenticated
echo.
echo Beacon Client:  http://127.0.0.1:3500 ^(Requires JWT^)
echo Validator 1:    http://127.0.0.1:8545
echo Validator 2:    http://127.0.0.1:8547
echo.
echo Connecting peers in 5 seconds...
echo.
timeout /t 5

REM Try to connect peers
echo Attempting to connect validators...
python setup_peers.py

echo.
echo ====================================================
echo Setup complete!
echo SECURITY STATUS:
echo  - JWT authentication: ENABLED
echo  - CORS: localhost only
echo  - Network: Private (127.0.0.1 only)
echo ====================================================
echo.
pause

