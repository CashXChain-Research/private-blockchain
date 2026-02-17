@echo off
REM Setup script to configure the network after account creation for Windows
REM This script helps you update genesis.json with validator addresses

echo === Network Setup Script ===
echo.
echo This script will help you configure the genesis.json with validator addresses.
echo.

REM Get validator 1 address
echo Getting Validator 1 address...
for /f "tokens=3" %%a in ('geth account list --datadir .\validator1\data ^| findstr /r "^Account"') do set VALIDATOR1=%%a
set VALIDATOR1=%VALIDATOR1:{=%
set VALIDATOR1=%VALIDATOR1:}=%

REM Get validator 2 address
echo Getting Validator 2 address...
for /f "tokens=3" %%a in ('geth account list --datadir .\validator2\data ^| findstr /r "^Account"') do set VALIDATOR2=%%a
set VALIDATOR2=%VALIDATOR2:{=%
set VALIDATOR2=%VALIDATOR2:}=%

echo.
echo Validator 1: %VALIDATOR1%
echo Validator 2: %VALIDATOR2%
echo.

REM Remove 0x prefix for extraData construction
set VAL1=%VALIDATOR1:0x=%
set VAL2=%VALIDATOR2:0x=%

REM Create extraData for Clique (32 bytes of zeros + validator addresses)
set EXTRA_DATA=0x0000000000000000000000000000000000000000000000000000000000000000%VAL1%%VAL2%

echo Generated extraData: %EXTRA_DATA%
echo.
echo Please update genesis.json with this extraData field:
echo "extraData": "%EXTRA_DATA%"
echo.

pause
