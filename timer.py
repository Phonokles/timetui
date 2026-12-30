import time
import sys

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
seconds = minuts * 60 + startseconds
print("\n" * 5, end="")

while seconds > 0:
    print("\033[5A", end="")
    text = f"{seconds // 60:02}:{seconds % 60:02}"
    for row in range(5):
        line = ""
        for char in text:
            line = line + digits[char][row] + " "
        print(line.replace("#", "█"))
    time.sleep(1)
    seconds = seconds - 1
print("finished")