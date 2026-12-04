import pygame

class Personagem:
    def __init__(self):
        sprite = pygame.image.load(
            "images/passarinho.png"
        ).convert_alpha()

        self.frames = []

        largura = 112
        altura = 75

        for i in range(8):
            frame = sprite.subsurface(
                (i * largura, 0, largura, altura)
            )
            self.frames.append(frame)

        self.frame_atual = 0

        self.x = 0
        self.y = 200

    def atualizar_animacao(self):
        self.frame_atual = (self.frame_atual + 0.2) % 8

    def desenhar(self, tela):
        frame = self.frames[int(self.frame_atual)]
        tela.blit(frame, (self.x, self.y))