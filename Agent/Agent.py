from GameCore.GameState import GameState
from GameCore.Board import Board
from GameCore.Pieces import Piece
from GameCore.PieceTypes import PIECE_TYPES

W_DELTA_HEIGHT = 10
W_DELTA_SURFACE_AREA = 5


class Agent():

    def __init__(self, game_state: GameState):
        self.valid_positions = {} # (x, y, PieceType, rot_idx): score
        self.best_position = None
        self.game_state = game_state


    def simulate_position(self, piece: Piece, board: Board, x, y):
        board_copy = Board(board.width, board.height, board.visible_height)
        board_copy.grid = [row[:] for row in board.grid]
        board_copy.lock_piece(piece, x, y)
        return self.get_delta_height(board_copy, board) * W_DELTA_HEIGHT
        

    def get_delta_height(self, board1: Board, board2: Board):
        return self.get_max_height(board1) - self.get_max_height(board2)

    def get_max_height(self, board: Board):
        best_y = board.height + 1
        for col in range(board.width):
            for row in range(board.height):
                if board[row][col] == '#':
                    y = row
                    best_y = min(y, best_y)
                    break
        return best_y

    
    #bug here make sure that y is going up not down
    def enumerate_positions(self):
        piece = Piece(self.game_state.curr_piece.piece_type)
        #without rotations first
        for _ in range(len(PIECE_TYPES[piece.piece_type])):
            # keep moving x left until beginning of board
            x = self.game_state.piece_x + 1
            y = self.game_state.piece_y
            while self.game_state.board.is_valid_position(piece, x, y):
                x -= 1
            

            # while we can move to the right, while we can move down go down, once we hit the bottom add that 
            # rotation, (x,y) pair to valid positions
            while self.game_state.board.is_valid_position(piece, x + 1, y):
                y = self.game_state.piece_y
                while self.game_state.board.is_valid_position(piece, x + 1, y + 1):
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
    


    def select_best_action_for_position(self, position):
        pass

    

