from enum import Enum
from .Board import Board

class Status(Enum):
    LOSE = -1
    RUNNING = 0
    WIN = 1
    

class GameState():
    def __init__(self, board=Board(height=22, width=10, visible_height=20), mode='user'):
        self.board = board
        self.status = Status.RUNNING
        self.mode = mode
        self.tick = 0
        self.score = 0
        self.lines = 0

    def __repr__(self):
        board_ui = ''
        visible_grid = self.board.grid[self.board.height - self.board.visible_height:]
        for i in range(len(visible_grid)):
            board_ui += ''.join(visible_grid[i]) + '\n'

        board_ui += '\n' + f'Score: {self.score}' + '\n' + f'Lines: {self.lines}'
        
        return board_ui
    

    


    


