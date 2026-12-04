import pygame
from classes.nuvem import Nuvem
from classes.personagem import Personagem

pygame.init()

LARGURA = 640
ALTURA = 425

tela = pygame.display.set_mode((LARGURA, ALTURA))
pygame.display.set_caption("Nest")

clock = pygame.time.Clock()

fundo = pygame.image.load("images/ceu.png")
ninho = pygame.image.load("images/ninho.png")

passaro = Personagem()

nuvens = [Nuvem() for _ in range(10)]

tempo = 30
distancia_ninho = 1500

estado = "JOGANDO"
resultado = ""

fonte = pygame.font.SysFont(None, 30)

def tem_nuvem(px, py):

    for nuvem in nuvens:

        if (
            nuvem.x - 80 < px < nuvem.x + 80
            and
            nuvem.y - 40 < py < nuvem.y + 60
        ):
            return True

    return False

rodando = True

while rodando:

    dt = clock.tick(60) / 1000

    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            rodando = False

    if estado == "JOGANDO":

        tempo -= dt

        if distancia_ninho > 500:
            distancia_ninho -= 1

        passaro.atualizar_animacao()

        for nuvem in nuvens:

            nuvem.mover()

            if nuvem.x < -100:
                nuvem.recarregar()

        teclas = pygame.key.get_pressed()

        if teclas[pygame.K_UP]:
            ny = passaro.y - 10

            if ny >= 10 and not tem_nuvem(passaro.x, ny):
                passaro.y = ny

        if teclas[pygame.K_DOWN]:
            ny = passaro.y + 10

            if ny <= ALTURA - 70 and not tem_nuvem(passaro.x, ny):
                passaro.y = ny

        if teclas[pygame.K_LEFT]:
            nx = passaro.x - 10

            if nx >= 5 and not tem_nuvem(nx, passaro.y):
                passaro.x = nx

        if teclas[pygame.K_RIGHT]:
            nx = passaro.x + 10

            if nx <= LARGURA - 100 and not tem_nuvem(nx, passaro.y):
                passaro.x = nx

        if tempo <= 0:
            estado = "FIM"
            resultado = "PERDEU"

        elif (
            distancia_ninho == 500
            and 500 < passaro.x < 540
            and 300 < passaro.y < 425
        ):
            estado = "FIM"
            resultado = "VENCEU"

    tela.blit(fundo, (0, 0))

    tela.blit(ninho, (distancia_ninho, 310))

    for nuvem in nuvens:
        nuvem.desenhar(tela)

    passaro.desenhar(tela)

    texto = fonte.render(
        f"TEMPO: {int(tempo)}",
        True,
        (255, 255, 255)
    )

    tela.blit(texto, (10, 10))

    if estado == "FIM":

        if resultado == "VENCEU":
            cor = (0, 0, 255)
            msg = "PARABENS! VOCE CHEGOU AO NINHO!"
        else:
            cor = (255, 0, 0)
            msg = "FIM DE JOGO!"

        texto = fonte.render(msg, True, cor)

        rect = texto.get_rect(
            center=(LARGURA // 2, ALTURA // 2)
        )

        tela.blit(texto, rect)

    pygame.display.flip()

pygame.quit()