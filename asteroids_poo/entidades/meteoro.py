import math
import pygame
import random

from assets import Assets

class Meteoro:

    RAIOS = {
        "grande": 36,
        "pequeno": 16
    }

    VELOCIDADES = {
        "grande": 2,
        "pequeno": 3
    }
    
    PONTOS = {
        "grande": 10,
        "pequeno": 30
    }

    LARGURA_TELA = 800
    ALTURA_TELA = 600
    
    @property
    def pontuacao(self):
        return self.PONTOS[self.tipo]

    @property
    def raio(self):
        return self.RAIOS[self.tipo]
    
    def __init__(self, x=None, y=None, tipo="grande"):

        self.tipo = tipo
        ## Carregar o sprite do meteoro com base no tipo
        # Meteoro grande
        if self.tipo == "grande":
            self.sprite = Assets.METEORO
        else:
            # Meteoro pequeno
            self.sprite = Assets.METEORITO

        self.x = (
            x if x is not None
            else random.randint(0, self.LARGURA_TELA)
        )

        self.y = (
            y if y is not None
            else random.randint(0, self.ALTURA_TELA)
        )

        velocidade = self.VELOCIDADES[self.tipo]

        self.vel_x = random.uniform(
            -velocidade,
            velocidade
        )

        self.vel_y = random.uniform(
            -velocidade,
            velocidade
        )
        # Define o ângulo de rotação
        self.angulo = random.randint(0, 360)
        # Define a velocidade de rotação dos meteoros
        if self.tipo == "grande":
            self.vel_rotacao = random.uniform(-1.5, 1.5)
        else:
            self.vel_rotacao = random.uniform(-4, 4)

    def atualizar(self):
        self.angulo += self.vel_rotacao

        self.x += self.vel_x
        self.y += self.vel_y

        if self.x < 0:
            self.x = self.LARGURA_TELA

        elif self.x > self.LARGURA_TELA:
            self.x = 0

        if self.y < 0:
            self.y = self.ALTURA_TELA

        elif self.y > self.ALTURA_TELA:
            self.y = 0

    def desenhar(self, tela):
        sprite_rotacionado = pygame.transform.rotate(
            self.sprite,
            self.angulo
        )

        rect = sprite_rotacionado.get_rect(
            center=(
                self.x,
                self.y
            )
        )

        tela.blit(
            sprite_rotacionado,
            rect
        )

    def colidiu(self, x, y, raio):
        # Calcular a distância entre o centro do meteoro e o ponto (x, y)
        distancia = math.hypot(
            self.x - x,
            self.y - y
        )

        return distancia < (
            self.raio + raio
        )

    def quebrar(self):

        if self.tipo == "grande":

            return [
                Meteoro(
                    self.x,
                    self.y,
                    "pequeno"
                )
                for _ in range(2)
            ]

        return []