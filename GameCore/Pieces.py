from .PieceTypes import PIECE_TYPES


class Piece():
    def __init__(self, piece_key):
        self.piece_type = piece_key
        self.rotation = PIECE_TYPES[piece_key][0]
        self.rotation_idx = 0
        


    def rotate_piece(self):
        self.rotation_idx = self.rotation_idx + 1 % len(PIECE_TYPES[self.piece_type])
        self.rotation = self.rotation[self.rotation_idx]
        
    


    