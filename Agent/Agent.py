from GameCore.GameState import GameState
from GameCore.Board import Board
from GameCore.Pieces import Piece
from GameCore.PieceTypes import PIECE_TYPES
from GameCore.GameState import Action

W_DELTA_HEIGHT = 35
W_HOLES = 70
W_LINES = 100


class Agent():

    def __init__(self, game_state: GameState):
        self.valid_positions = {} # (x, y, PieceType, rot_idx): score
        self.best_position = None
        self.game_state = game_state


    def simulate_position(self, piece: Piece, board: Board, x, y):
        board_copy = Board(board.width, board.height, board.visible_height)
        board_copy.grid = [row[:] for row in board.grid]
        board_copy.lock_piece(piece, x, y)
        num_lines = board_copy.remove_lines()
        return (self.get_delta_height(board, board_copy) * W_DELTA_HEIGHT) + (self.get_delta_num_holes(board, board_copy) * W_HOLES) \
        + (num_lines * W_LINES)

    
    # can be improved, support side stacking later
    def enumerate_positions(self):
        piece = Piece(self.game_state.curr_piece.piece_type)
        #without rotations first
        for _ in range(len(PIECE_TYPES[piece.piece_type])):
            # keep moving x left until beginning of board
            x = self.game_state.piece_x + 1
            y = self.game_state.piece_y
            while self.game_state.board.is_valid_position(piece, x, y):
                x -= 1
            
            x += 1
            # while we can move to the right, while we can move down go down, once we hit the bottom add that 
            # rotation, (x,y) pair to valid positions
            while self.game_state.board.is_valid_position(piece, x, y):
                y = self.game_state.piece_y
                while self.game_state.board.is_valid_position(piece, x, y + 1):
                    y += 1
                self.valid_positions[(x, y, piece.piece_type, piece.rotation_idx)] = None
                x += 1
            piece.rotate_piece()
        

    def rank_positions(self):
        for key, _ in self.valid_positions.items():
            x, y, piece_type, rotation_idx = key
            piece = Piece(piece_type=piece_type, rotation_idx=rotation_idx)
            score = self.simulate_position(piece, self.game_state.board, x, y)
            self.valid_positions[key] = score
        
        self.valid_positions = sorted(self.valid_positions.items(), key= lambda item: -item[1])
        self.best_position = next(iter(self.valid_positions))
    

    def select_action_for_position(self):
        x, y, piece_type, rotation_idx = self.best_position[0]
        curr_x, curr_y, curr_rot_idx = self.game_state.piece_x, self.game_state.piece_y, self.game_state.curr_piece.rotation_idx
        # first rotate to the correct orientation
        # move to the correct x
        # return None if we satisfy these
        if not rotation_idx == curr_rot_idx:
            return Action.ROTATE
        if x < curr_x:
            return Action.LEFT
        if x > curr_x:
            return Action.RIGHT
        return 
    

    #flush out past valid_positions once locked piece
    def clear_positions(self):
        self.valid_positions = {}
        self.best_position = None

    

    # Features

    def get_delta_height(self, old_board: Board, new_board: Board):
        return self.get_max_height(old_board) - self.get_max_height(new_board)

    def get_max_height(self, board: Board):
        best_y = board.height + 1
        for col in range(board.width):
            for row in range(board.height):
                if board.grid[row][col] == '#':
                    y = row
                    best_y = min(y, best_y)
                    break
        return board.height - best_y
    
    def get_delta_num_holes(self, old_board: Board, new_board: Board):
        return self.get_num_holes(old_board) - self.get_num_holes(new_board)

    def get_num_holes(self, board: Board):
        holes = 0
        for col in range(board.width):
            seen_block = False
            for row in range(board.height):
                if board.grid[row][col] == '#':
                    seen_block = True
                elif seen_block:
                    holes += 1
        return holes
    
    