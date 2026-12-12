import math
import pygame
import random


class Meteoro:

    RAIOS = {
        "grande": 20,
        "medio": 15,
        "pequeno": 10
    }

    VELOCIDADES = {
        "grande": 2,
        "medio": 3,
        "pequeno": 4
    }

    LARGURA_TELA = 800
    ALTURA_TELA = 600

    def __init__(self, x=None, y=None, tipo="grande"):

        self.tipo = tipo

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

    def obter_raio(self):
        return self.RAIOS[self.tipo]

    def atualizar(self):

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
        # Desenhar o meteoro como um círculo
        pygame.draw.circle(
            tela,
            (255, 255, 255),
            (
                int(self.x),
                int(self.y)
            ),
            self.obter_raio()
        )

    def colidiu(self, x, y, raio):
        # Calcular a distância entre o centro do meteoro e o ponto (x, y)
        distancia = math.hypot(
            self.x - x,
            self.y - y
        )

        return distancia < (
            self.obter_raio() + raio
        )

    def quebrar(self):

        if self.tipo == "grande":

            return [
                Meteoro(
                    self.x,
                    self.y,
                    "medio"
                )
                for _ in range(2)
            ]

        elif self.tipo == "medio":

            return [
                Meteoro(
                    self.x,
                    self.y,
                    "pequeno"
                )
                for _ in range(2)
            ]

        return []