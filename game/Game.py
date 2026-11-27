import pygame
from Player import Player
class Game:
    def __init__(self):
        pygame.init()
        self.WIDTH_SCREEN = 1280
        self.HEIGHT_SCREEN = 720
        TITLE = "Pong Game | Héctor Méndez"
        FONT = pygame.font.SysFont("Consolas", int(self.WIDTH_SCREEN/20))
        self.BACKGROUND_COLOR = (0,0,0)
        self.gameloop = True
        self.screen = pygame.display.set_mode((self.WIDTH_SCREEN, self.HEIGHT_SCREEN))
        self.player_1 = Player("Héctor", (255,255,255), pygame.K_UP, pygame.K_DOWN)
        self.player_2 = Player("Junior", (255,255,255), pygame.K_w, pygame.K_s)
        pygame.display.set_caption(TITLE)
        self.screen.fill(self.BACKGROUND_COLOR)
        self.clock =  pygame.time.Clock()
        self.obj_player_1 = pygame.Rect(self.WIDTH_SCREEN - 110, self.HEIGHT_SCREEN / 2 - 50, 10, 100)
        self.obj_player_2 = pygame.Rect(110, self.HEIGHT_SCREEN / 2 - 50, 10, 100)
        self.points_player_1 = 0
        self.points_player_2 = 0
    
    def run(self):
        while self.gameloop:    
            self.draw()
            self.check_player_movement()
            for event in pygame.event.get():
                if event.type == pygame.QUIT or self.check_game_over():
                    self.gameloop = False
            
            pygame.display.update()
            self.clock.tick(60)
            self.screen.fill(self.BACKGROUND_COLOR)

        pygame.quit()

    def draw(self):
        pygame.draw.rect(self.screen, self.player_1.PLAYER_COLOR, self.obj_player_1)
        pygame.draw.rect(self.screen, self.player_2.PLAYER_COLOR, self.obj_player_2)
        
    def check_game_over(self):
        return False

    def check_player_movement(self):
        keys_pressed = pygame.key.get_pressed()
        if keys_pressed[self.player_1.up_control]:
            if self.obj_player_1.top > 0:
                self.obj_player_1.top -= self.player_1.vel_y
        if keys_pressed[self.player_1.down_control]:
            if self.obj_player_1.bottom < self.HEIGHT_SCREEN:
                self.obj_player_1.bottom += self.player_1.vel_y
        if keys_pressed[self.player_2.up_control]:
            if self.obj_player_2.top > 0:
                self.obj_player_2.top -= self.player_2.vel_y
        if keys_pressed[self.player_2.down_control]:
            if self.obj_player_2.bottom < self.HEIGHT_SCREEN:
                self.obj_player_2.bottom += self.player_2.vel_y
            
if __name__ == "__main__":
    game = Game()
    game.run()