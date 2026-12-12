import pygame
import math

class Tiro:
    VELOCIDADE = 12
    # RAIO = 2

    def __init__(self, x, y, angulo):

        self.x = x
        self.y = y

        self.angulo = angulo
        
    def atualizar(self):
       self.x += self.VELOCIDADE * math.cos(math.radians(self.angulo))
       self.y -= self.VELOCIDADE * math.sin(math.radians(self.angulo))
        
    def desenhar(self, tela):
       pygame.draw.circle(tela, (255, 0, 0), (int(self.x), int(self.y)), 2)
        
    def fora_tela(self):
       return self.x < 0 or self.x > 800 or self.y < 0 or self.y > 600 
       
    def obter_posicao(self):
       return (self.x, self.y)
    
    # def colidiu_com_meteoro(self, meteoro):
    #    distancia = math.sqrt((self.x - meteoro.x) ** 2 + (self.y - meteoro.y) ** 2)
    #    return distancia < (
    #         self.raio + raio_alvo
    #    )