import pygame

from config import *

from entities.personagem import Personagem
from entities.nuvem import Nuvem


pygame.init()

tela = pygame.display.set_mode(
    (LARGURA, ALTURA)
)

pygame.display.set_caption("Nest")

clock = pygame.time.Clock()

fonte = pygame.font.SysFont(
    None,
    24
)

fonte_fim = pygame.font.SysFont(
    None,
    36
)

fundo = pygame.image.load(
    "./nest2/images/ceu.png"
).convert()

ninho = pygame.image.load(
    "./nest2/images/ninho.png"
).convert_alpha()

sprite_sheet = pygame.image.load(
    "./nest2/images/passarinho.png"
).convert_alpha()

imagem_nuvem = pygame.image.load(
    "./nest2/images/nuvem.png"
).convert_alpha()

passaro = Personagem(
    sprite_sheet
)

nuvens = [
    Nuvem(imagem_nuvem)
    for _ in range(10)
]

tempo = TEMPO_INICIAL

distancia_ninho = DISTANCIA_INICIAL_NINHO

resultado = ""

fim_de_jogo = False


def colisao_nuvem(rect):

    for nuvem in nuvens:

        if rect.colliderect(
            nuvem.rect
        ):
            return True

    return False

rodando = True

while rodando:

    dt = clock.tick(FPS) / 1000

    for evento in pygame.event.get():

        if evento.type == pygame.QUIT:

            rodando = False

    if not fim_de_jogo:

        tempo -= dt

        if distancia_ninho > DISTANCIA_FINAL_NINHO:
            distancia_ninho -= 1

        teclas = pygame.key.get_pressed()

        dx = 0
        dy = 0

        if teclas[pygame.K_LEFT]:
            dx = -VELOCIDADE_PASSARO * dt

        if teclas[pygame.K_RIGHT]:
            dx = VELOCIDADE_PASSARO * dt

        if teclas[pygame.K_UP]:
            dy = -VELOCIDADE_PASSARO * dt

        if teclas[pygame.K_DOWN]:
            dy = VELOCIDADE_PASSARO * dt

        proximo = passaro.rect.move(
            dx,
            dy
        )

        if not colisao_nuvem(proximo):

            passaro.mover(
                dx,
                dy
            )

        passaro.x = max(
            0,
            min(
                passaro.x,
                LARGURA - passaro.rect.width
            )
        )

        passaro.y = max(
            0,
            min(
                passaro.y,
                ALTURA - passaro.rect.height
            )
        )

        passaro.update(dt)

        for nuvem in nuvens:
            nuvem.update(dt, nuvens)

        rect_ninho = pygame.Rect(
            distancia_ninho + 40,
            310 + 40,
            90,
            70
        )

        if passaro.rect.colliderect(rect_ninho):

            passaro.x = distancia_ninho + 40
            passaro.y = 340

            resultado = "VENCEU"
            fim_de_jogo = True

        if tempo <= 0:

            resultado = "PERDEU"
            fim_de_jogo = True

    tela.blit(
        fundo,
        (0, 0)
    )

    tela.blit(
        ninho,
        (
            distancia_ninho,
            310
        )
    )

    for nuvem in nuvens:
        nuvem.draw(tela)

    passaro.draw(tela)

    contador = fonte.render(
        f"TEMPO: {int(max(tempo,0))}",
        True,
        BRANCO
    )

    tela.blit(
        contador,
        (10, 10)
    )

    if fim_de_jogo:

        cor = AZUL

        if resultado == "PERDEU":
            cor = VERMELHO

        texto = fonte_fim.render(
            resultado,
            True,
            cor
        )

        rect = texto.get_rect(
            center=(
                LARGURA // 2,
                ALTURA // 2
            )
        )

        tela.blit(
            texto,
            rect
        )

    pygame.display.flip()

pygame.quit()