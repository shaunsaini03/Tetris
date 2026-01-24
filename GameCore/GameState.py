from enum import Enum
from .Board import Board
import curses
from .PieceTypes import PIECE_TYPES
from .Pieces import Piece
import random
from Utils.debug import debug

class Status(Enum):
    LOSE = -1
    RUNNING = 0
    

class Action(Enum):
    LEFT = -1
    ROTATE = 0
    RIGHT = 1


class GameState():
    def __init__(self, board=Board(height=22, width=10, visible_height=20), mode='user'):
        self.board = board
        self.status = Status.RUNNING
        self.mode = mode
        self.tick = 0
        self.score = 0
        self.lines = 0
        self.curr_piece = self.generate_piece()
        self.piece_x = self.board.width // 2
        self.piece_y = 0

    def render_screen(self):
        board_ui = ''
        board_copy = [row[:] for row in self.board.grid]

        shape = self.curr_piece.rotation
        debug('render_screen', shape=shape, x=self.piece_x, y=self.piece_y)

        for dy in range(4):
            for dx in range(4):
                if shape[dy][dx] == '#':
                    by = self.piece_y + dy
                    bx = self.piece_x + dx
                    board_copy[by][bx] = '#'
        

        board_ui += '\n'.join([''.join(board_copy[i]) for i in range(self.board.height - self.board.visible_height, self.board.height)])

        board_ui += '\n' + f'Score: {self.score}' + '\n' + f'Lines: {self.lines}'
        
        return board_ui
    
    def apply_gravity(self):
        if self.board.is_valid_position(
            self.curr_piece,
            self.piece_x,
            self.piece_y + 1,
        ):
            self.piece_y += 1
        else:
            self.lock_piece()
            self.remove_lines()
            self.check_game_over()
            

    def lock_piece(self):
        self.board.lock_piece(self.curr_piece, self.piece_x, self.piece_y)
        self.curr_piece = self.generate_piece()

    def remove_lines(self):
        num_removed_lines = self.board.remove_lines()
        multiplier = num_removed_lines**2
        self.score += 10 * multiplier * num_removed_lines
        self.lines += num_removed_lines
    
    def check_game_over(self):
        game_over = self.board.check_game_over()
        if game_over:
            self.status = Status.LOSE

    def apply_action(self, action):
        if action == Action.LEFT and self.board.is_valid_position(self.curr_piece, self.piece_x -1, self.piece_y):
            self.piece_x -= 1
        if action == Action.RIGHT and self.board.is_valid_position(self.curr_piece, self.piece_x + 1, self.piece_y):
            self.piece_x += 1
        

        # Rotations: make a copy piece with the next rotation. If it is valid position then rotate the curr_piece. If not we just return none
        next_rotation = Piece(self.curr_piece.piece_type, rotation_idx=self.curr_piece.get_next_rotation_idx())
        if action == Action.ROTATE and self.board.is_valid_position(next_rotation, self.piece_x, self.piece_y):
            self.curr_piece.rotate_piece()

    def generate_piece(self):
        piece_key = random.sample(list(PIECE_TYPES.keys()), 1)[0]
        piece = Piece(piece_key)
        self.piece_x = self.board.width // 2
        self.piece_y = 0
        return piece 

    def set_action(self, key):
        match key:
            case curses.KEY_LEFT:
                return Action.LEFT
            case curses.KEY_RIGHT:
                return Action.RIGHT
            case 32: #SpaceBar Pressed
                return Action.ROTATE
            case -1:
                return None


    


