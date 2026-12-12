import pygame
import math

class Nave:
 
    RAIO_NAVE = 20
    ROTACAO = 5
    ACELERACAO = 0.1
    ATRITO = 0.99

    def __init__(self):

        self.x = 400
        self.y = 300

        self.angulo = 0

        self.vel_x = 0
        self.vel_y = 0
        
    def atualizar(self):
        self.x += self.vel_x
        self.y += self.vel_y

        # Limitar a posição da nave dentro da tela
        if self.x < 0:
            self.x = 800
        elif self.x > 800:
            self.x = 0

        if self.y < 0:
            self.y = 600
        elif self.y > 600:
            self.y = 0
            
        self.vel_x *= Nave.ATRITO
        self.vel_y *= Nave.ATRITO
            
    def desenhar(self, tela):
        # Desenhar a nave como um triângulo
        ponto1 = (self.x + Nave.RAIO_NAVE * math.cos(math.radians(self.angulo)), self.y - Nave.RAIO_NAVE * math.sin(math.radians(self.angulo)))
        ponto2 = (self.x + Nave.RAIO_NAVE * math.cos(math.radians(self.angulo + 140)), self.y - Nave.RAIO_NAVE * math.sin(math.radians(self.angulo + 140)))
        ponto3 = (self.x + Nave.RAIO_NAVE * math.cos(math.radians(self.angulo - 140)), self.y - Nave.RAIO_NAVE * math.sin(math.radians(self.angulo - 140)))

        pygame.draw.polygon(tela, (255, 255, 255), [ponto1, ponto2, ponto3])
        
    def girar(self, direcao):
        if direcao == "esquerda":
            self.angulo -= Nave.ROTACAO
        elif direcao == "direita":
            self.angulo += Nave.ROTACAO
            
    def acelerar(self):
        # Atualizar a velocidade da nave com base no ângulo atual
        self.vel_x += Nave.ACELERACAO * math.cos(math.radians(self.angulo))
        self.vel_y += Nave.ACELERACAO * math.sin(math.radians(self.angulo))