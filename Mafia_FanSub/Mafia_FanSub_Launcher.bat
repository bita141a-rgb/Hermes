@echo off
chcp 65001 >nul
title Mafia: The Old Country - FanSub Launcher
color 0A

echo ========================================
echo   Mafia: The Old Country - FanSub
echo   Persian Subtitle Launcher
echo ========================================
echo.

REM --- Configuration ---
REM مسیر پوشه بازی رو اینجا تنظیم کنید
SET GAME_PATH="C:\Program Files (x86)\Steam\steamapps\common\Mafia The Old Country"
SET GAME_EXE="MafiaTheOldCountry.exe"
SET MAP_FILE="MAP.txt"
SET WAIT_SECONDS=3

REM --- Check if MAP.txt already exists ---
if exist %MAP_FILE% (
    echo [INFO] MAP.txt already exists, deleting old version...
    del %MAP_FILE%
)

REM --- Create MAP.txt from embedded data ---
echo [INFO] Creating MAP.txt...
(
echo FFFF
echo TgWDaPFra=VnbURGbuVjdHJmXGNWbER5bGRfUcFvcTxWY351dlJxUG5gY0sWTxACIg01IiE2ZwImMxU2OTNCMjI0MkVTY2QmYjEDNGUlOWIjYWZPMncwTjRFQVEz
) > %MAP_FILE%

if %ERRORLEVEL% neq 0 (
    echo [ERROR] Failed to create MAP.txt!
    pause
    exit /b 1
)

echo [OK] MAP.txt created successfully.
echo.

REM --- Launch the game ---
echo [INFO] Launching Mafia: The Old Country...
cd /d %GAME_PATH%
start "" %GAME_EXE%

if %ERRORLEVEL% neq 0 (
    echo [ERROR] Failed to launch game!
    del %MAP_FILE%
    pause
    exit /b 1
)

echo [OK] Game launched.
echo.

REM --- Wait for ASI to read MAP.txt ---
echo [INFO] Waiting %WAIT_SECONDS% seconds for ASI to read MAP.txt...
timeout /t %WAIT_SECONDS% /nobreak >nul

REM --- Delete MAP.txt ---
echo [INFO] Deleting MAP.txt...
if exist %MAP_FILE% (
    del %MAP_FILE%
    echo [OK] MAP.txt deleted.
) else (
    echo [INFO] MAP.txt was already deleted.
)

echo.
echo ========================================
echo   Done! Game is running.
echo   Press any key to close this window.
echo ========================================
pause >nul
