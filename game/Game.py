import pygame
from Player import Player
from Ball import Ball
from SoundController import SoundController
import random
class Game:
    def __init__(self):
        pygame.init()
        self.WIDTH_SCREEN = 1280
        self.HEIGHT_SCREEN = 720
        TITLE = "Pong Game | Héctor Méndez"
        self.FONT = pygame.font.SysFont("Consolas", int(self.WIDTH_SCREEN/24))
        self.BACKGROUND_COLOR = (0,0,0)
        self.BALL_COLOR = (255,255,255)
        self.gameloop = True
        self.screen = pygame.display.set_mode((self.WIDTH_SCREEN, self.HEIGHT_SCREEN))
        self.player_1 = Player("Player 1", (255,255,255), pygame.K_UP, pygame.K_DOWN)
        self.player_2 = Player("Player 2", (0,255,0), pygame.K_w, pygame.K_s)
        self.ball = Ball()
        pygame.display.set_caption(TITLE)
        self.screen.fill(self.BACKGROUND_COLOR)
        self.clock =  pygame.time.Clock()
        self.obj_player_1 = pygame.Rect(self.WIDTH_SCREEN - 110, self.HEIGHT_SCREEN / 2 - 50, 10, 100)
        self.obj_player_2 = pygame.Rect(110, self.HEIGHT_SCREEN / 2 - 50, 10, 100)
        self.obj_ball = pygame.Rect(self.WIDTH_SCREEN / 2, self.HEIGHT_SCREEN / 2, 20, 20)
        self.max_time = 0
        self.max_points = 0
        self.points_player_1 = 0
        self.points_player_2 = 0
        self.player_1_name_text = self.FONT.render(self.player_1.name, True, self.player_1.PLAYER_COLOR)
        self.player_2_name_text = self.FONT.render(self.player_2.name, True, self.player_2.PLAYER_COLOR)
        self.sound_controller = SoundController()
        
    def run(self):
        while self.gameloop:
            self.draw()
            self.check_ball_movement()
            self.check_player_movement()
            for event in pygame.event.get():
                if event.type == pygame.QUIT or self.check_game_over():
                    self.gameloop = False
            pygame.display.update()
            self.clock.tick(60)
            self.screen.fill(self.BACKGROUND_COLOR)

        pygame.quit()

    def draw(self):
        player_1_score_text = self.FONT.render(str(self.points_player_1), True, self.player_1.PLAYER_COLOR)
        player_2_score_text = self.FONT.render(str(self.points_player_2), True, self.player_2.PLAYER_COLOR)
        pygame.draw.rect(self.screen, self.player_1.PLAYER_COLOR, self.obj_player_1)
        pygame.draw.rect(self.screen, self.player_2.PLAYER_COLOR, self.obj_player_2)
        pygame.draw.circle(self.screen, self.BALL_COLOR, self.obj_ball.center, 10)
        #self.screen.blit(self.player_1_name_text, (self.WIDTH_SCREEN - 300, 30))
        #self.screen.blit(self.player_2_name_text, (30, 30))
        self.screen.blit(player_1_score_text, (self.WIDTH_SCREEN/2+50, 30))
        self.screen.blit(player_2_score_text, (self.WIDTH_SCREEN/2-50, 30))

    def check_game_over(self):
        return False

    def check_ball_movement(self):
        if self.obj_ball.y >= self.HEIGHT_SCREEN:
            self.ball.speed_y = - 3
        if self.obj_ball.y <= 0:
            self.ball.speed_y = + 3
        if self.obj_ball.x <= 0:
            self.sound_controller.set_file("sounds/point.mp3")
            self.sound_controller.play()
            self.points_player_1 = self.points_player_1 +1
            self.obj_ball.center = (self.WIDTH_SCREEN/2, self.HEIGHT_SCREEN/2)
            self.ball.speed_x = random.choice([3,-3])
            self.ball.speed_y = random.choice([3,-3])
            self.ball.speed = 5
        if self.obj_ball.x >= self.WIDTH_SCREEN:
            self.sound_controller.set_file("sounds/point.mp3")
            self.sound_controller.play()
            self.points_player_2 = self.points_player_2 +1
            self.ball.speed = 5
            self.obj_ball.center = (self.WIDTH_SCREEN/2, self.HEIGHT_SCREEN/2)
            self.ball.speed_x = random.choice([3,-3])
            self.ball.speed_y = random.choice([3,-3])
        if self.obj_player_1.x - self.obj_ball.width <= self.obj_ball.x <= self.obj_player_1.x and self.obj_ball.y in range(self.obj_player_1.top - self.obj_ball.width, self.obj_player_1.bottom +self.obj_ball.width):
            self.sound_controller.set_file("sounds/ball_hit.mp3")
            self.sound_controller.play()
            self.ball.speed_x = - self.ball.speed         
            self.ball.speed = self.ball.speed + 1.5  
        if self.obj_player_2.x - self.obj_ball.width <= self.obj_ball.x <= self.obj_player_2.x and self.obj_ball.y in range(self.obj_player_2.top - self.obj_ball.width, self.obj_player_2.bottom +self.obj_ball.width):
            self.sound_controller.set_file("sounds/ball_hit.mp3")
            self.sound_controller.play()
            self.ball.speed_x = + self.ball.speed 
            self.ball.speed = self.ball.speed + 1.5

        self.obj_ball.x += self.ball.speed_x * 2
        self.obj_ball.y += self.ball.speed_y * 2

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