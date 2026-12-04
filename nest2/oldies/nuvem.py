import random
import pygame

class Nuvem:
    def __init__(self):
        self.imagem = pygame.image.load("images/nuvem.png").convert_alpha()
        self.x = random.randint(200, 700)
        self.y = random.randint(0, 425)

    def mover(self):
        self.x -= 1

    def recarregar(self):
        self.x = random.randint(700, 800)
        self.y = random.randint(10, 400)

    def desenhar(self, tela):
        tela.blit(self.imagem, (self.x, self.y))