@echo off
REM Validator 2 Start Script for Geth 1.17+ with Engine API
REM SECURITY: Uses JWT authentication and restricted CORS

setlocal enabledelayedexpansion

set DATADIR=.\data
set NETWORKID=1515
set HTTP_PORT=8547
set P2P_PORT=30304
set AUTH_RPC_PORT=8552
set VALIDATOR_ADDR=0xc15E38Ab4D201dCB9f6876387F8252675D28Be77

REM SECURITY: Check if JWT secret exists
if not exist "..\jwt-secret.txt" (
    echo ERROR: JWT secret not found at ..\jwt-secret.txt
    echo The beacon client must be running first to generate the secret
    pause
    exit /b 1
)

for /f "tokens=*" %%I in (..\jwt-secret.txt) do set JWT_SECRET=%%I

echo Starting Validator 2 (Port %HTTP_PORT%)
echo SECURITY: JWT authentication enabled
echo.

"C:\Program Files\Geth\geth.exe" ^
  --syncmode full ^
  --datadir %DATADIR% ^
  --networkid %NETWORKID% ^
  --http ^
  --http.addr 127.0.0.1 ^
  --http.port %HTTP_PORT% ^
  --http.api eth,net,web3,admin ^
  --http.corsdomain "http://localhost,http://127.0.0.1" ^
  --port %P2P_PORT% ^
  --authrpc.port %AUTH_RPC_PORT% ^
  --authrpc.addr 127.0.0.1 ^
  --authrpc.vhosts localhost ^
  --authrpc.jwtsecret=..\jwt-secret.txt ^
  --ipcdisable ^
  --nodiscover ^
  --allow-insecure-unlock ^
  --unlock "%VALIDATOR_ADDR%" ^
  --password .\password.txt ^
  --mine ^
  --miner.etherbase "%VALIDATOR_ADDR%" ^
  --verbosity 2

pause

