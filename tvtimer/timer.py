import curses
import math
import subprocess
import sys
import time
from pathlib import Path

sound = Path(__file__).parent / "done.wav"

digits = {
    "0": ["###", "# #", "# #", "# #", "###"],
    "1": [" # ", "## ", " # ", " # ", "###"],
    "2": ["###", "  #", "###", "#  ", "###"],
    "3": ["###", "  #", "###", "  #", "###"],
    "4": ["# #", "# #", "# #", "###", "  #"],
    "5": ["###", "#  ", "###", "  #", "###"],
    "6": ["###", "#  ", "###", "# #", "###"],
    "7": ["###", "  #", "  #", "  #", " # "],
    "8": ["###", "# #", "###", "# #", "###"],
    "9": ["###", "# #", "###", "  #", "###"],
    ":": ["   ", " # ", "   ", " # ", "   "],
}

faces = {
    "run": [
        " \\   / ",
        "┌─────┐",
        "│ o o │",
        "│  -  │",
        "└─────┘",
    ],
    "blink": [
        " \\   / ",
        "┌─────┐",
        "│ - - │",
        "│  -  │",
        "└─────┘",
    ],
    "pause": [
        "       ",
        "┌─────┐",
        "│ . . │",
        "│  ~  │",
        "└─────┘",
    ],
    "done": [
        " \\   / ",
        "┌─────┐",
        "│ ^ ^ │",
        "│  ◡  │",
        "└─────┘",
    ],
}

minuts = 25
if len(sys.argv) > 1:
    minuts = int(sys.argv[1])

startseconds = 0
if len(sys.argv) > 2:
    startseconds = int(sys.argv[2])


def play():
    try:
        subprocess.Popen(
            ["pw-play", str(sound)],
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
        )
    except FileNotFoundError:
        curses.beep()


def write(screen, y, text, color=0):
    height, width = screen.getmaxyx()
    x = max((width - len(text)) // 2, 0)
    if 0 <= y < height:
        screen.addstr(y, x, text[: width - 1], curses.color_pair(color))


def write_at(screen, y, x, text, color=0):
    height, width = screen.getmaxyx()
    if 0 <= y < height and x >= 0 and x + len(text) < width:
        screen.addstr(y, x, text, curses.color_pair(color))


def main(screen):
    curses.curs_set(0)
    screen.timeout(100)

    curses.start_color()
    curses.use_default_colors()

    curses.init_pair(1, curses.COLOR_CYAN, -1)
    if curses.COLORS >= 256:
        curses.init_pair(2, 32, -1)
        curses.init_pair(3, 93, -1)
    else:
        curses.init_pair(2, curses.COLOR_BLUE, -1)
        curses.init_pair(3, curses.COLOR_MAGENTA, -1)

    total = max(minuts * 60 + startseconds, 1)
    left = total
    paused = False
    played = False
    last = time.monotonic()

    while True:
        now = time.monotonic()
        if not paused:
            left = max(left - (now - last), 0)
        last = now

        if left == 0 and not played:
            play()
            played = True

        seconds = math.ceil(left)
        text = f"{seconds // 60:02}:{seconds % 60:02}"

        screen.erase()
        height, width = screen.getmaxyx()
        top = height // 2 - 4

        if left == 0:
            color = 3
            mood = "done"
        elif paused:
            color = 2
            mood = "pause"
        else:
            color = 1
            mood = "blink" if seconds % 5 == 0 else "run"

        for row in range(5):
            line = ""
            for char in text:
                line = line + digits[char][row] + " "
            write(screen, top + row, line.replace("#", "█"), color)

        if left == 0:
            write(screen, top + 6, "finished", 2)
        elif paused:
            write(screen, top + 6, "pause", 3)

        for row in range(5):
            write_at(screen, top + row, width // 2 - 20, faces[mood][row], 1)

        write(screen, top + 8, "+: +1 | space: pause   q: quit   r: restart | -: -1", 1)

        full = min(int(left / total * 30), 30)
        empty = 30 - full
        bar = "█" * full + "░" * empty
        write(screen, top + 7, bar, 1)

        screen.refresh()
        key = screen.getch()
        if key == ord("q"):
            break
        if key == ord(" "):
            paused = not paused
        if key == ord("r"):
            left = total
            played = False
        if key == ord("+"):
            left = left + 60
            played = False
        if key == ord("-"):
            left = max(left - 60, 0)

def run():
    curses.wrapper(main)


if __name__ == "__main__":
    run()