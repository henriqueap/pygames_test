import pygame

pygame.init()

tela = pygame.display.set_mode((800, 600))
clock = pygame.time.Clock()

x = 400
y = 300
velocidade = 5

rodando = True

while rodando:
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            rodando = False

    teclas = pygame.key.get_pressed()

    if teclas[pygame.K_LEFT]:
        x -= velocidade

    if teclas[pygame.K_RIGHT]:
        x += velocidade

    if teclas[pygame.K_UP]:
        y -= velocidade

    if teclas[pygame.K_DOWN]:
        y += velocidade

    tela.fill((0, 0, 0))

    pygame.draw.rect(tela, (0, 255, 0), (x, y, 50, 50))

    pygame.display.flip()
    clock.tick(60)

pygame.quit()