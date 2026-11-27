class Player:
    def __init__(self,name : str, color : dict, up, down):
        self.name = name
        self.PLAYER_COLOR = color
        self.up_control = up
        self.down_control = down
        self.vel_y = 5