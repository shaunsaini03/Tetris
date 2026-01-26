# CONFIG
MODE = 'agent'

# Main handles the game loop
from GameCore.GameState import Status, GameState
from GameCore.Board import Board
from Agent.Agent import Agent
from Utils.debug import debug

import time

TPS = 120
TICK_DURATION = 1 / TPS
GRAVITY_TICKS = 15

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
    if MODE == 'user':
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
                key = stdscr.getch()
                action = state.set_action(key)
                state.apply_action(action)
                render_ascii(stdscr, state)
                if state.tick % GRAVITY_TICKS == 0:
                    state.apply_gravity()
                    render_ascii(stdscr, state)
                accumulator -= TICK_DURATION
    elif MODE == 'agent':
        state = GameState(mode='agent')
        agent = Agent(state)
        agent.enumerate_positions()
        agent.rank_positions()
        while state.status == Status.RUNNING:
            now = time.perf_counter()
            delta = now - last_time
            last_time = now
            accumulator += delta
            while accumulator >= TICK_DURATION:
                tick += 1
                state.tick = tick
                action = agent.select_action_for_position()
                state.apply_action(action)
                render_ascii(stdscr, state)
                if state.tick % GRAVITY_TICKS == 0:
                    check_clear = state.apply_gravity()
                    if check_clear == 'clear':
                        agent.clear_positions()
                        agent.enumerate_positions()
                        agent.rank_positions()
                    render_ascii(stdscr, state)
                accumulator -= TICK_DURATION
    


            

            









if __name__ == "__main__":
    curses.wrapper(main)


