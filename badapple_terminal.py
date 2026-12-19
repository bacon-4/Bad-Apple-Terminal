
import cv2
import os
import time
import shutil
from colorama import just_fix_windows_console

# Initialize Windows terminal support
just_fix_windows_console()

# SETTINGS
VIDEO = "badapple.mp4"
WIDTH = 120
FPS = 30

CHARS = " .:-=+*#%@"

# Locate video in the script's folder
folder = os.path.dirname(os.path.abspath(__file__))
video_path = os.path.join(folder, VIDEO)

cap = cv2.VideoCapture(video_path)

if not cap.isOpened():
    print("Could not open badapple.mp4!")
    input("Press Enter to exit...")
    exit()

def frame_to_ascii(frame):
    height, width = frame.shape
    new_height = int(height * WIDTH / width * 0.5)

    frame = cv2.resize(frame, (WIDTH, new_height))

    lines = []

    for row in frame:
        line = ""

        for pixel in row:
            index = int(pixel / 255 * (len(CHARS) - 1))
            line += CHARS[index]

        lines.append(line)

    return lines


try:
    # Hide cursor
    print("\033[?25l", end="", flush=True)

    while True:
        frame_start = time.perf_counter()

        success, frame = cap.read()

        if not success:
            break

        # Convert frame to grayscale
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

        # Convert to ASCII
        lines = frame_to_ascii(gray)

        # Get terminal dimensions
        terminal = shutil.get_terminal_size()

        terminal_width = terminal.columns
        terminal_height = terminal.lines

        # Center animation
        x = max(0, (terminal_width - WIDTH) // 2)
        y = max(0, (terminal_height - len(lines)) // 2)

        # Clear screen
        output = "\033[2J\033[H"

        output += "\n" * y

        for line in lines:
            output += " " * x + line + "\n"

        print(output, end="", flush=True)

        # Maintain target FPS
        elapsed = time.perf_counter() - frame_start
        time.sleep(max(0, (1 / FPS) - elapsed))

finally:
    cap.release()

    # Restore cursor and clear terminal
    print("\033[2J\033[H\033[?25h")

    print("Bad Apple finished!")
    input("Press Enter to exit...")
