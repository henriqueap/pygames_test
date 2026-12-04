from random import randint
import pygame


class Nuvem:

    VELOCIDADE = 60

    def __init__(self, imagem):

        self.imagem = imagem

        self.recarregar()

    def recarregar(self, nuvens=None):
        
        while True:

            novo_x = randint(700, 1200)
            novo_y = randint(20, 350)

            if nuvens is None:
                break

            sobreposta = False

            for nuvem in nuvens:

                if nuvem is self:
                    continue

                if (
                    abs(novo_x - nuvem.x) < 150
                    and
                    abs(novo_y - nuvem.y) < 80
                ):
                    sobreposta = True
                    break

            if not sobreposta:
                break

        self.x = novo_x
        self.y = novo_y

    def update(self, dt, nuvens):

        self.x -= self.VELOCIDADE * dt

        if self.x < -self.imagem.get_width():

            self.recarregar(nuvens)

    @property
    def rect(self):

        return self.imagem.get_rect(
            topleft=(self.x, self.y)
        )

    def draw(self, tela):

        tela.blit(
            self.imagem,
            (self.x, self.y)
        )