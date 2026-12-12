import pygame

class Particula:

    def __init__(
        self,
        x,
        y,
        vel_x,
        vel_y,
        vida,
        cor
    ):

        self.x = x
        self.y = y

        self.vel_x = vel_x
        self.vel_y = vel_y

        self.vida = vida

        self.cor = cor

    @property
    def viva(self):

        return self.vida > 0

    def atualizar(self):

        self.x += self.vel_x
        self.y += self.vel_y

        self.vida -= 1

    def desenhar(self, tela):

        pygame.draw.circle(
            tela,
            self.cor,
            (
                int(self.x),
                int(self.y)
            ),
            2
        )