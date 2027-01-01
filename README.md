# timer-tui
 so this is one of my first tui apps 
 it is just a little cute timer whcih shows you how much time is left on smthing you waned to do f
![Screenshot](Screenshot_2026-12-30-224016.png)
## how to start it
you need linux and pipx, then:

```
pipx install timer-tui
```

| command | what it does |
|---|---|
| `timer-tui` | 25 minutes |
| `timer-tui 10` | 10 minutes |
| `timer-tui 2 5` | 2 minutes and 5 seconds |

the sound needs `pw-play` (pipewire), without it your terminal just beeps
## all shortcuts
they are standing there but i am gona say them even though with - you can substract 1 minid and with + you can add 1 minit with q you can quit and wit space you can pause with r you can do a quick reset
## companioin
you have a cute little cmpanion on your side which has 4 cute expressions 
run:
         \   / 
        ┌─────┐
        │ o o │
        │  -  │
        └─────┘
blink:
         \   / 
        ┌─────┐
        │ - - │
        │  -  │
        └─────┘
pause: 
        ┌─────┐
        │ . . │
        │  ~  │
        └─────┘
finish:
         \   / 
        ┌─────┐
        │ ^ ^ │
        │  ◡  │
        └─────┘

## progressbar
is always limited on 30 tles and is just the percentage between start and now 
