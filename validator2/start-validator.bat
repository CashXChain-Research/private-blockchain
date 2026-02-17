@echo off
REM Start Validator 2 Node for Windows
REM This script starts the second validator node with Clique PoA consensus

echo Getting validator account address...
for /f "tokens=3" %%a in ('geth account list --datadir .\data ^| findstr /r "^Account"') do set VALIDATOR_ADDRESS=%%a
set VALIDATOR_ADDRESS=%VALIDATOR_ADDRESS:{=%
set VALIDATOR_ADDRESS=%VALIDATOR_ADDRESS:}=%

echo Starting Validator 2 with address: %VALIDATOR_ADDRESS%
echo Network ID: 1515
echo Block time: 5 seconds
echo.

REM Start the node
geth ^
  --datadir .\data ^
  --networkid 1515 ^
  --http ^
  --http.addr "127.0.0.1" ^
  --http.port 8547 ^
  --http.api "eth,net,web3,personal,miner,admin" ^
  --http.corsdomain "*" ^
  --ws ^
  --ws.addr "127.0.0.1" ^
  --ws.port 8548 ^
  --ws.api "eth,net,web3,personal,miner,admin" ^
  --ws.origins "*" ^
  --port 30304 ^
  --nodiscover ^
  --allow-insecure-unlock ^
  --unlock %VALIDATOR_ADDRESS% ^
  --password .\password.txt ^
  --mine ^
  --miner.etherbase %VALIDATOR_ADDRESS% ^
  --verbosity 3

pause
