import time 
import sys
minuts = int(sys.argv[1])
startseconds = int(sys.argv[2])
seconds = minuts*60 + startseconds
while seconds > 0:
    print(f"\r{seconds // 60:02}:{seconds % 60:02}", end="",flush=True)
    time.sleep(1)
    seconds = seconds-1

print("\nfinished")