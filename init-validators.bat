@echo off
REM Script to initialize validator accounts and blockchain for Windows
REM This script creates accounts for both validators and initializes the blockchain

echo === Initializing Validator 1 ===
REM Create account for validator 1
REM The account address will be displayed - save it to account.txt
geth account new --datadir .\validator1\data --password .\validator1\password.txt

echo.
echo === Initializing Validator 2 ===
REM Create account for validator 2
geth account new --datadir .\validator2\data --password .\validator2\password.txt

echo.
echo === Initializing Blockchain with Genesis ===
REM Initialize blockchain with genesis.json for validator 1
geth init --datadir .\validator1\data genesis.json

REM Initialize blockchain with genesis.json for validator 2
geth init --datadir .\validator2\data genesis.json

echo.
echo === Initialization Complete ===
echo Please note the account addresses above and update the genesis.json
echo with the validator addresses in the 'extraData' field.

pause
