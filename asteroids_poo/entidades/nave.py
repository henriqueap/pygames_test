import pygame
import math

from assets import Assets

class Nave:
 
    RAIO_NAVE = 17
    ROTACAO = 5
    ACELERACAO = 0.1
    ATRITO = 0.99

    @property
    def posicao(self):
        return (
            self.x,
            self.y
        )
    
    @property
    def raio(self):
        return Nave.RAIO_NAVE

    def __init__(self):
        self.x = 400
        self.y = 300

        self.angulo = 0

        self.vel_x = 0
        self.vel_y = 0
        
        self.sprite = Assets.NAVE
            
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
        # Desenhar o círculo de colisão da nave
        # pygame.draw.circle(
        #     tela,
        #     (0, 255, 0),
        #     (
        #         int(self.x),
        #         int(self.y)
        #     ),
        #     self.raio,
        #     1
        # )
        # Desenhar a nave como um sprite
        sprite_rotacionado = pygame.transform.rotate(
            self.sprite,
            self.angulo
        )
        rect = sprite_rotacionado.get_rect(
            center=(self.x, self.y)
        )    
        tela.blit(
            sprite_rotacionado,
            rect
        )
       
    def girar(self, direcao):
        if direcao == "esquerda":
            self.angulo -= Nave.ROTACAO
        elif direcao == "direita":
            self.angulo += Nave.ROTACAO
            
    def acelerar(self):
        # Atualizar a velocidade da nave com base no ângulo atual
        self.vel_x += Nave.ACELERACAO * math.cos(math.radians(self.angulo))
        self.vel_y -= Nave.ACELERACAO * math.sin(math.radians(self.angulo))