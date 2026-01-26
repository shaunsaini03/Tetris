# Main handles the game loop
from GameCore.GameState import Status, GameState
from GameCore.Board import Board

import time

TPS = 60
TICK_DURATION = 1 / TPS
GRAVITY_TICKS = 30

import os
import sys
import curses


def render_ascii(stdscr, state):
    stdscr.erase()
    stdscr.addstr(0, 0, state.render_screen())
    stdscr.refresh()




# Add Agent Mode
def main(stdscr):
    curses.curs_set(0)
    stdscr.nodelay(True)
    stdscr.keypad(True)
    last_time = time.perf_counter()
    accumulator = 0.0
    tick = 0
    key = None
    action = None
    state = GameState(mode='user')
    # piece generate piece
    while state.status == Status.RUNNING:
        now = time.perf_counter()
        delta = now - last_time
        last_time = now
        accumulator += delta
        while accumulator >= TICK_DURATION:
            tick += 1
            state.tick = tick
            #handle logic here
            key = stdscr.getch()
            action = state.set_action(key)
            state.apply_action(action)
            render_ascii(stdscr, state)
            if state.tick % GRAVITY_TICKS == 0:
                state.apply_gravity()
                render_ascii(stdscr, state)
            accumulator -= TICK_DURATION
    


            

            









if __name__ == "__main__":
    curses.wrapper(main)


