import pyautogui
import random
import time
import keyboard
from colorama import init, Fore, Style

# Initialize colorama
init()

running = False
countries = []

def main():
    global running
    global countries
    
    # Load country names from file
    countries = load_countries_from_file("c.txt")
    
    print("Press 'P' to start automation and 'Q' to stop.")
    print_status()

    # Register key press handlers
    keyboard.on_press_key('p', lambda _: start_automation())
    keyboard.on_press_key('q', lambda _: stop_automation())
    
    try:
        while True:
            if running:
                perform_actions()
                # Wait 30 seconds before repeating
                time.sleep(20)
            else:
                time.sleep(0.2)
                
    except KeyboardInterrupt:
        print("\nProgram terminated by user.")

def start_automation():
    global running
    print("Starting automation in 3 seconds. Position your mouse.")
    time.sleep(1)  # Wait 3 seconds for mouse positioning
    running = True
    print_status()

def stop_automation():
    global running
    running = False
    print_status()

def print_status():
    if running:
        print(Fore.GREEN + "Status: ON" + Style.RESET_ALL)
    else:
        print(Fore.RED + "Status: OFF" + Style.RESET_ALL)

def load_countries_from_file(filename):
    try:
        with open(filename, 'r') as file:
            return [line.strip() for line in file if line.strip()]
    except FileNotFoundError:
        print(f"File {filename} not found. Please make sure the file exists.")
        return []

def perform_actions():
    # Left click
    pyautogui.click()

    # Wait 0.4 seconds
    time.sleep(0.1)

    # Choose a random country from the list
    if countries:
        country = random.choice(countries)
    else:
        country = "Unknown Country"

    # Type the name of the random country
    pyautogui.typewrite(country)

    # Wait 0.9 seconds
    time.sleep(0.2)

    # Move mouse 235 pixels up and left click
    current_x, current_y = pyautogui.position()
    pyautogui.moveTo(current_x, current_y - 235)
    pyautogui.click()

    # Move mouse back to original position
    pyautogui.moveTo(current_x, current_y)

if __name__ == "__main__":
    main()
