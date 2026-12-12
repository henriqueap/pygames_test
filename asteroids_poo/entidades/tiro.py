import pygame
import math

from assets import Assets

class Tiro:
   VELOCIDADE = 12
   RAIO = 2
   
   @property
   def posicao(self):
      return (
         self.x,
         self.y
      )
   
   @property
   def raio(self):
      return self.RAIO
   
   def __init__(self, x, y, angulo):

      self.x = x
      self.y = y

      self.angulo = angulo
      
      self.sprite = Assets.TIRO
      
   def atualizar(self):
      self.x += self.VELOCIDADE * math.cos(math.radians(self.angulo))
      self.y -= self.VELOCIDADE * math.sin(math.radians(self.angulo))
      
   def desenhar(self, tela):
      rect = self.sprite.get_rect(center=(self.x, self.y))
      tela.blit(self.sprite, rect)
      
   def fora_tela(self):
      return self.x < 0 or self.x > 800 or self.y < 0 or self.y > 600 