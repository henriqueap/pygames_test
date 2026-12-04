import pygame


class Personagem:

    FRAME_WIDTH = 112
    FRAME_HEIGHT = 75

    def __init__(self, sprite_sheet):

        self.frames = []

        cols = 4
        rows = 2

        for linha in range(rows):
            for coluna in range(cols):

                x = coluna * self.FRAME_WIDTH
                y = linha * self.FRAME_HEIGHT

                frame = sprite_sheet.subsurface(
                    (
                        x,
                        y,
                        self.FRAME_WIDTH,
                        self.FRAME_HEIGHT
                    )
                )

                self.frames.append(frame)

        self.frame_atual = 0
        self.tempo_animacao = 0

        self.x = 50
        self.y = 200

    def update(self, dt):

        self.tempo_animacao += dt

        if self.tempo_animacao > 0.1:

            self.tempo_animacao = 0

            self.frame_atual = (
                self.frame_atual + 1
            ) % len(self.frames)

    def mover(self, dx, dy):

        self.x += dx
        self.y += dy

    @property
    def imagem(self):
        return self.frames[self.frame_atual]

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