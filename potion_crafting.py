import pyautogui
import time
import sys
from pynput.mouse import Button, Controller

mouse = Controller()
# Disable fail-safe to prevent script from crashing if mouse hits corner
pyautogui.FAILSAFE = False

# --- Configuration ---
# Set these coordinates based on your screen resolution and window position.
# You can use the 'find_coordinates' mode to get these values.

# Coordinates for "Register tools and materials" button
REGISTER_BUTTON_X = 0
REGISTER_BUTTON_Y = 0

# Coordinates for "Start" button
START_BUTTON_X = 0
START_BUTTON_Y = 0

# Time to wait for crafting to finish (in seconds)
# Adjust this based on how long it takes to craft your batch (e.g., 100 potions)
CRAFTING_DURATION = 190 

# Delay between clicks to ensure the game registers them
CLICK_DELAY = 0.5

# Number of batches to craft (set to a high number for "infinite")
BATCHES_TO_CRAFT = 100

# ---------------------

def find_coordinates():
    print("--- Coordinate Finder Mode ---")
    print("Move your mouse to the 'Register tools and materials' button.")
    input("Press Enter to capture coordinates...")
    reg_x, reg_y = pyautogui.position()
    print(f"Captured 'Register': X={reg_x}, Y={reg_y}")
    
    print("\nMove your mouse to the 'Start' button.")
    input("Press Enter to capture coordinates...")
    start_x, start_y = pyautogui.position()
    print(f"Captured 'Start': X={start_x}, Y={start_y}")
    
    print("\n--- Copy these values into the Configuration section of the script ---")
    print(f"REGISTER_BUTTON_X = {reg_x}")
    print(f"REGISTER_BUTTON_Y = {reg_y}")
    print(f"START_BUTTON_X = {start_x}")
    print(f"START_BUTTON_Y = {start_y}")

def game_click(x, y):
    """
    Performs a more robust click for games.
    Combines pyautogui for movement (smooth) and pynput for clicking (low-level).
    """
    print(f"Moving to {x}, {y}...")
    
    # 1. Move mouse smoothly (Games often ignore instant teleports)
    # duration=0.5 makes it take half a second to move there.
    pyautogui.moveTo(x, y, duration=0.5, tween=pyautogui.easeInOutQuad)
    
    # 2. Wait a tiny bit to settle
    time.sleep(0.1)
    
    # 3. Click using pynput (Hardware level simulation)
    # Ensure pynput knows where we are
    mouse.position = (x, y)
    time.sleep(0.05)
    
    print("Clicking...")
    mouse.press(Button.left)
    time.sleep(0.2) # Hold click for 200ms
    mouse.release(Button.left)
    time.sleep(0.1)

def craft_potions():
    print("--- Potion Crafting Script Started ---")
    print(f"Will craft {BATCHES_TO_CRAFT} batches.")
    print("Press Ctrl+C to stop early.")
    
    # Give user time to switch to the game window
    print("Starting in 5 seconds... switch to Mabinogi window!")
    time.sleep(5)
    
    try:
        for i in range(BATCHES_TO_CRAFT):
            print(f"\nStarting Batch {i+1}/{BATCHES_TO_CRAFT}")
            
            # 1. Click "Register tools and materials"
            print("Clicking 'Register tools and materials'...")
            game_click(REGISTER_BUTTON_X, REGISTER_BUTTON_Y)
            time.sleep(CLICK_DELAY)
            
            # 2. Click "Start"
            print("Clicking 'Start'...")
            game_click(START_BUTTON_X, START_BUTTON_Y)
            
            # 3. Wait for crafting to finish
            print(f"Waiting {CRAFTING_DURATION} seconds for crafting...")
            time.sleep(CRAFTING_DURATION)
            
        print("\n--- Crafting Complete ---")
        
    except KeyboardInterrupt:
        print("\nScript stopped by user.")

if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "setup":
        find_coordinates()
    else:
        # Check if coordinates are set (simple check if they are 0,0 which is unlikely to be correct)
        if REGISTER_BUTTON_X == 0 and REGISTER_BUTTON_Y == 0:
            print("Coordinates not set! Run 'python potion_crafting.py setup' first.")
        else:
            craft_potions()
