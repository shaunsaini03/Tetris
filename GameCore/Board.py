


class Board():

    # Should handle 
    def __init__(self, width=10, height=22, visible_height=20):
        self.grid = [['-' for _ in range(width)] for _ in range(visible_height)]
        self.width = width
        self.height = height
        self.visible_height = visible_height

    

    
