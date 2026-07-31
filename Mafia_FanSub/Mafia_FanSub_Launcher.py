#!/usr/bin/env python3
"""
Mafia: The Old Country - FanSub Launcher
Persian Subtitle Auto-Launcher

This script:
1. Creates MAP.txt from embedded data
2. Launches the game
3. Waits for ASI to read the MAP file
4. Deletes MAP.txt automatically
"""

import os
import sys
import time
import subprocess
import ctypes
from pathlib import Path

# ============================================
# Configuration - مسیر بازی رو اینجا تنظیم کنید
# ============================================
# مسیر پیش‌فرض Steam
GAME_PATHS = [
    r"C:\Program Files (x86)\Steam\steamapps\common\Mafia The Old Country",
    r"C:\Program Files\Steam\steamapps\common\Mafia The Old Country",
    r"D:\Steam\steamapps\common\Mafia The Old Country",
    r"E:\Steam\steamapps\common\Mafia The Old Country",
    r"D:\Games\Mafia The Old Country",
    r"C:\Games\Mafia The Old Country",
]

GAME_EXE = "MafiaTheOldCountry.exe"
MAP_FILE = "MAP.txt"
WAIT_SECONDS = 3  # ثانیه صبر قبل از حذف MAP.txt

# ============================================
# Embedded MAP.txt Data
# ============================================
MAP_DATA = """FFFF
TgWDaPFra=VnbURGbuVjdHJmXGNWbER5bGRfUcFvcTxWY351dlJxUG5gY0sWTxACIg01IiE2ZwImMxU2OTNCMjI0MkVTY2QmYjEDNGUlOWIjYWZPMncwTjRFQVEz"""

def print_banner():
    """Print launcher banner"""
    print("=" * 50)
    print("  Mafia: The Old Country - FanSub")
    print("  Persian Subtitle Launcher")
    print("=" * 50)
    print()

def find_game_path():
    """Find the game installation path"""
    for path in GAME_PATHS:
        exe_path = os.path.join(path, GAME_EXE)
        if os.path.exists(exe_path):
            return path
    return None

def create_map_file():
    """Create MAP.txt from embedded data"""
    if os.path.exists(MAP_FILE):
        print("[INFO] MAP.txt already exists, deleting old version...")
        os.remove(MAP_FILE)
    
    print("[INFO] Creating MAP.txt...")
    try:
        with open(MAP_FILE, 'w', encoding='utf-8') as f:
            f.write(MAP_DATA)
        print("[OK] MAP.txt created successfully.")
        return True
    except Exception as e:
        print(f"[ERROR] Failed to create MAP.txt: {e}")
        return False

def launch_game(game_path):
    """Launch the game"""
    exe_path = os.path.join(game_path, GAME_EXE)
    print(f"[INFO] Launching Mafia: The Old Country...")
    print(f"[INFO] Path: {exe_path}")
    
    try:
        # Change to game directory
        os.chdir(game_path)
        
        # Launch the game
        subprocess.Popen([exe_path], cwd=game_path)
        print("[OK] Game launched.")
        return True
    except Exception as e:
        print(f"[ERROR] Failed to launch game: {e}")
        return False

def delete_map_file():
    """Delete MAP.txt"""
    if os.path.exists(MAP_FILE):
        print(f"[INFO] Waiting {WAIT_SECONDS} seconds for ASI to read MAP.txt...")
        time.sleep(WAIT_SECONDS)
        
        print("[INFO] Deleting MAP.txt...")
        os.remove(MAP_FILE)
        print("[OK] MAP.txt deleted.")
    else:
        print("[INFO] MAP.txt was already deleted.")

def main():
    """Main function"""
    print_banner()
    
    # Find game path
    game_path = find_game_path()
    if not game_path:
        print("[ERROR] Could not find Mafia: The Old Country!")
        print("[INFO] Please edit this script and set GAME_PATHS to your game directory.")
        print()
        print("Available paths checked:")
        for path in GAME_PATHS:
            print(f"  - {path}")
        input("\nPress Enter to exit...")
        return 1
    
    print(f"[OK] Game found at: {game_path}")
    print()
    
    # Create MAP.txt
    if not create_map_file():
        input("\nPress Enter to exit...")
        return 1
    
    print()
    
    # Launch game
    if not launch_game(game_path):
        if os.path.exists(MAP_FILE):
            os.remove(MAP_FILE)
        input("\nPress Enter to exit...")
        return 1
    
    print()
    
    # Delete MAP.txt after delay
    delete_map_file()
    
    print()
    print("=" * 50)
    print("  Done! Game is running.")
    print("  Press Enter to close this window.")
    print("=" * 50)
    input()
    
    return 0

if __name__ == "__main__":
    sys.exit(main())
