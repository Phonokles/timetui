import curses
import math
import sys
import time

digits = {
    "0": ["###","# #","# #","# #","###"],
    "1": [" # ","## "," # "," # ","###"],
    "2": ["###","  #","###","#  ","###"],
    "3": ["###","  #","###","  #","###"],
    "4": ["# #","# #","# #","###","  #"],
    "5": ["###","#  ","###","  #","###"],
    "6": ["###","#  ","###","# #","###"],
    "7": ["###","  #","  #","  #"," # "],
    "8": ["###","# #","###","# #","###"],
    "9": ["###","# #","###","  #","###"],
    ":": ["   "," # ","   "," # ","   "],
}

minuts = 25
if len(sys.argv) > 1:
    minuts = int(sys.argv[1])

startseconds = 0
if len(sys.argv) > 2:
    startseconds = int(sys.argv[2])


def write(screen, y, text):
    height, width = screen.getmaxyx()
    x = max((width - len(text)) // 2, 0)
    if 0 <= y < height:
        screen.addstr(y, x, text[:width - 1])

def main(screen):
    curses.curs_set(0)
    screen.timeout(100)

    total = max(minuts * 60 + startseconds, 1)
    left = total
    paused = False
    last = time.monotonic()
    while True:
        now = time.monotonic()
        if not paused:
            left = max(left - (now - last), 0)
        last = now

        seconds = math.ceil(left)
        text = f"{seconds // 60:02}:{seconds % 60:02}"

        screen.erase()
        height, width = screen.getmaxyx()
        top = height // 2 - 4

        for row in range(5):
            line = ""
            for char in text:
                line = line + digits[char][row] + " "
            write(screen, top + row, line.replace("#", "█"))

        if left == 0:
            write(screen, top + 6, "finished")
        elif paused:
            write(screen, top + 6, "pause")

        write(screen, top + 8, "+: +1 | space: pause   q: quit   r: restart | -: -1")

        full = min(int(left / total * 30), 30)
        empty = 30 - full
        bar = "█" * full + "░" * empty
        write(screen, top +7, bar)
        screen.refresh()
        key = screen.getch()
        if key == ord("q"):
            break
        if key == ord(" "):
            paused = not paused
        if key == ord("r"):
            left = total
        if key == ord("+"):
            left = left + 60
        if key == ord("-"):
            left = max(left - 60, 0)
curses.wrapper(main)