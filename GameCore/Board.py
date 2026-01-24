# from Utils.debug import debug


class Board():

    # Handles the locked state of the board
    def __init__(self, width=10, height=22, visible_height=20):
        self.grid = [['-' for _ in range(width)] for _ in range(height)]
        self.width = width
        self.height = height
        self.visible_height = visible_height
    
    def is_valid_position(self, piece, x, y):
        shape = piece.rotation
        for dy in range(4):
            for dx in range(4):
                if shape[dy][dx] == '#':
                    by = y + dy
                    bx = x + dx

                    if bx < 0 or bx >= self.width:
                        return False
                    if by < 0 or by >= self.height:
                        return False
                    if self.grid[by][bx] == '#':
                        return False
        return True

    
    def lock_piece(self, piece, x, y):
        shape = piece.rotation
        for dy in range(4):
            for dx in range(4):
                if shape[dy][dx] == '#':
                    by = y + dy
                    bx = x + dx
                    self.grid[by][bx] = '#'
        #check the rows to see if we need any deletions and then delete from the board 
    
    def remove_lines(self):
        num_removed = 0
        for arr_idx in range(self.height):
            complete = True
            for char_idx in range(self.width):
                if self.grid[arr_idx][char_idx] == '-':
                    complete = False
                    break
            if complete:
                num_removed += 1
                for char_idx in range(self.width):
                    self.grid[arr_idx][char_idx] = '-'
                #shift rows down 1
                for col in range(self.width):
                    for row in range(arr_idx, 0, -1):
                        self.grid[row][col] = self.grid[row - 1][col]
        return num_removed


    def check_game_over(self):
        for row in range(self.height - self.visible_height):
            for col in range(self.width):
                if self.grid[row][col] == '#':
                    return True
        return False


    

    
