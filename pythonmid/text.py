def print_colored(text, color_code):
   print(f"\033[{color_code}m{text}\033[0m")

print_colored("You leveled up by killing an advanced creature",32)

import time
import sys

# Text animation function
def move_text(text, times=3, delay=0.05, color_code="31"):
    """Animates the text moving left and right with a given color."""
    for _ in range(times):
        # Move text to the right
        for i in range(10):
            print(f"\033[{color_code}m{' ' * i}{text}\033[0m", end="\r", flush=True)
            time.sleep(delay)
        # Move text back to the left
        for i in range(10, 0, -1):
            print(f"\033[{color_code}m{' ' * i}{text}\033[0m", end="\r", flush=True)
            time.sleep(delay)
    print("\033[0m", end="")  # Reset color and move to the next line

# Example of integrating the animation into your main code
def simulate_punch():
    print("You hit the creature with a powerful...")
    time.sleep(0.5)
    move_text("PUNCH!", color_code="33")  # Yellow color

def simulate_explosion():
    print("There was a massive...")
    time.sleep(0.5)
    move_text("BOOM!", color_code="31")  # Red color

# Call the functions to test animations
simulate_punch()
time.sleep(1)
simulate_explosion()


