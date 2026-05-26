from pynput import mouse, keyboard
import sys

# Keep track of the current live position and saved coordinates
current_pos = (0, 0)
saved_coordinates = []

print("--- Mouse Position Locker ---")
print("1. Move your mouse to the target spot.")
print("2. Press [SPACEBAR] to save the coordinates.")
print("3. Press [ESC] when you are finished to print the final list.\n")

# This tracks where the mouse is in real-time
def on_move(x, y):
    global current_pos
    current_pos = (x, y)
    # Clear the current line and show live coordinates
    sys.stdout.write(f"\rLive Position -> X: {str(x).rjust(4)}  Y: {str(y).rjust(4)}  |  Saved so far: {len(saved_coordinates)}")
    sys.stdout.flush()

# This listens for your keyboard presses
def on_press(key):
    global current_pos, saved_coordinates
    try:
        # Check if Spacebar was pressed
        if key == keyboard.Key.space:
            saved_coordinates.append(current_pos)
            # Print the locked coordinate on a new line so it stays visible
            print(f"\n[LOCKED] Saved point {len(saved_coordinates)}: X={current_pos[0]}, Y={current_pos[1]}")
            
        # Check if Escape was pressed to finish
        elif key == keyboard.Key.esc:
            print("\n\n--- Final Logged Coordinates ---")
            for i, pos in enumerate(saved_coordinates, 1):
                print(f"Point {i}: pyautogui.click({pos[0]}, {pos[1]})")
            print("--------------------------------")
            return False # This stops the keyboard listener
            
    except Exception as e:
        print(f"\nError: {e}")

# Start both listeners together
mouse_listener = mouse.Listener(on_move=on_move)
keyboard_listener = keyboard.Listener(on_press=on_press)

mouse_listener.start()
keyboard_listener.start()

# Keep the script running until the keyboard listener stops (via Esc)
keyboard_listener.join()
mouse_listener.stop()
