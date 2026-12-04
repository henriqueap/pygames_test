import pygame
import random
import sys

pygame.init()

# Configurações da janela
LARGURA = 600
ALTURA = 400

# Título do jogo
tela = pygame.display.set_mode((LARGURA, ALTURA))
pygame.display.set_caption("Snake")

# FPS
clock = pygame.time.Clock()

# indica que o jogo está ativo
rodando = True

# Inicia o contador de pontos
pontos = 0

direcao_x = 20
direcao_y = 0

# A cobra
cobra = [
    [300, 200]
]

# Posicionando a comida 
comida_x = random.randrange(0, LARGURA, 20)
comida_y = random.randrange(0, ALTURA, 20)

# Configura as fontes das mensagens
fonte_gameover = pygame.font.SysFont(None, 60)
fonte_pontos = pygame.font.SysFont(None, 40)

while rodando:
    velocidade = 20
    
    # Eventos    
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            rodando = False
    
    # Leitura do input das setas
    teclas = pygame.key.get_pressed()

    if teclas[pygame.K_UP] and direcao_y != 20:
        direcao_x = 0
        direcao_y = -20

    elif teclas[pygame.K_DOWN] and direcao_y != -20:
        direcao_x = 0
        direcao_y = 20

    elif teclas[pygame.K_LEFT] and direcao_x != 20:
        direcao_x = -20
        direcao_y = 0

    elif teclas[pygame.K_RIGHT] and direcao_x != -20:
        direcao_x = 20
        direcao_y = 0
        
    # Calcular nova cabeça
    cabeca = cobra[-1]
    nova_cabeca = [
        cabeca[0] + direcao_x,
        cabeca[1] + direcao_y
    ]
    
    # Game Over na parede
    if (
        nova_cabeca[0] < 0
        or nova_cabeca[0] >= LARGURA
        or nova_cabeca[1] < 0
        or nova_cabeca[1] >= ALTURA
        or nova_cabeca in cobra
    ):
        # Tela de Game Over
        
        # Mensagem de Game Over
        texto_gameover = fonte_gameover.render(
            "GAME OVER",
            True,
            (255, 0, 0)
        )
        # Mostra os pontos
        texto_pontos = fonte_pontos.render(
            f"Pontuacao: {pontos}",
            True,
            (255, 255, 255)
        )
        # Pinta a tela de cinza
        tela.fill((30, 30, 30))
        tela.blit(texto_gameover, (180, 180))
        tela.blit(texto_pontos, (180, 220))
        pygame.display.update()

        # Delay de 3 segundos
        pygame.time.wait(3000)
        
        # Termina o jogo
        rodando = False
    
    # Aumentar a cobra
    cobra.append(nova_cabeca)  
    
    # Crescimento da cobra
    if nova_cabeca[0] == comida_x and nova_cabeca[1] == comida_y:
        # Pontuando
        pontos += 1
        # Gerando uma nova comida
        comida_x = random.randrange(0, LARGURA, 20)
        comida_y = random.randrange(0, ALTURA, 20)
    else:
        cobra.pop(0)

    # Pinta a tela de cinza
    tela.fill((30, 30, 30))

    # Desenha a cobra
    for bloco in cobra:
       pygame.draw.rect(  
           tela,
           (0, 255, 0),
           (bloco[0], bloco[1], 20, 20)
       )
       
   # Desenhando a comida 
    pygame.draw.rect(
        tela,
        (255, 0, 0),
        (comida_x, comida_y, 20, 20)
    )
    
    # Mostra os pontos
    pontuacao = fonte_pontos.render(
        f"Pontuacao: {pontos}",
        True,
        (255, 255, 255)
    )
    tela.blit(pontuacao, (10, 10))

    pygame.display.update()

    clock.tick(10)

pygame.quit()
sys.exit()