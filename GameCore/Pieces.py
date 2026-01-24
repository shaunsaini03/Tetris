from .PieceTypes import PIECE_TYPES


class Piece():
    def __init__(self, piece_type, rotation_idx=0):
        self.piece_type = piece_type
        self.rotation = PIECE_TYPES[piece_type][rotation_idx]
        self.rotation_idx = rotation_idx
        


    def rotate_piece(self):
        self.rotation_idx = (self.rotation_idx + 1) % len(PIECE_TYPES[self.piece_type])
        self.rotation = PIECE_TYPES[self.piece_type][self.rotation_idx]
    

    def get_next_rotation_idx(self):
        return (self.rotation_idx + 1) % len(PIECE_TYPES[self.piece_type])
    


    