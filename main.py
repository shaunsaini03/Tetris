# Main handles the game loop
from GameCore.GameState import Status, GameState
from GameCore.Board import Board

import time

TPS = 60
TICK_DURATION = 1 / TPS
GRAVITY_TICKS = 30

import os
import sys

def clear_screen():
    os.system("cls" if os.name == "nt" else "clear")

def render_ascii(state):
    clear_screen()
    print((state))





def main():
    mode = input("what mode would you like to play (type 'user' or 'agent')")
    last_time = time.perf_counter()
    accumulator = 0.0
    tick = 0
    if mode == 'user':
        state = GameState(mode='user')
        while state.status == Status.RUNNING:
            now = time.perf_counter()
            delta = now - last_time
            last_time = now
            accumulator += delta
            while accumulator >= TICK_DURATION:
                tick += 1
                state.tick = tick
                #handle logic here
                render_ascii(state)
                accumulator -= TICK_DURATION
    
            









if __name__ == "__main__":
    main()


