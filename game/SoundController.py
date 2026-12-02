import pygame

class SoundController:
    def __init__(self):
        pygame.init()
        pygame.mixer.init()
        self.sound = None

    def set_file(self, name_file : str):
        self.sound = pygame.mixer.Sound(name_file)

    def play(self):
        self.sound.play()