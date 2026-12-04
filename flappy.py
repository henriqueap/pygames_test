import pygame
import random
import sys

pygame.init()
pygame.mixer.init()

# BG Music
pygame.mixer.music.load(
    "./sounds/flappy/theme.wav"
)
pygame.mixer.music.set_volume(0.3)
pygame.mixer.music.play(-1)

# Sons
som_pulo = pygame.mixer.Sound(
    "./sounds/flappy/jump.wav"
)
som_pulo.set_volume(0.4)
som_ponto = pygame.mixer.Sound(
    "./sounds/flappy/point.wav"
)
som_ponto.set_volume(0.7)
som_bateu = pygame.mixer.Sound(
    "./sounds/flappy/hit.wav"
)
som_bateu.set_volume(0.5)

# Janela
LARGURA = 800
ALTURA = 600

tela = pygame.display.set_mode((LARGURA, ALTURA))
pygame.display.set_caption("Flappy Bird")

clock = pygame.time.Clock()

# Configura as fontes das mensagens
fonte_gameover = pygame.font.SysFont(None, 60)
fonte_pontos = pygame.font.SysFont(None, 40)

# Canos
canos = [
    {
        "x": 600,
        "abertura_y": random.randint(100, 320),
        "pontuado": False
    },
    {
        "x": 1200,
        "abertura_y": random.randint(100, 320),
        "pontuado": False
    }
]
cano_largura = 100
abertura_altura = 200

# Pássaro
bird_x = 200
bird_y = 300
bird_largura = 50
bird_altura = 50    
# Movimento de asas
bird_up = pygame.image.load(
    "./images/flappy_up.png"
).convert_alpha()
bird_down = pygame.image.load(
    "./images/flappy_down.png"
).convert_alpha()
bird_up = pygame.transform.scale(
    bird_up,
    (50, 50)
)
bird_down = pygame.transform.scale(
    bird_down,
    (50, 50)
)

# Textura canos
# Corpo
pipe_body = pygame.image.load(
    "./images/pipe_body.png"
).convert_alpha()
# Tampa
pipe_cap = pygame.image.load(
    "./images/pipe_cap.png"
).convert_alpha()

# Configura a gravidade
velocidade_y = 0
gravidade = 0.5
forca_pulo = -10

# Inicia o contador de pontos
pontos = 0

# Indica se o jogo acabou ou não
rodando = True

def game_over():
    pygame.mixer.music.stop()
    texto_gameover = fonte_gameover.render(
        "GAME OVER",
        True,
        (255, 0, 0)
    )

    texto_pontos = fonte_pontos.render(
        f"Pontuacao: {pontos}",
        True,
        (255, 255, 255)
    )

    tela.fill((30, 30, 30))
    tela.blit(texto_gameover, (250, 250))
    tela.blit(texto_pontos, (250, 300))

    pygame.display.update()
    pygame.time.wait(3000)

# Loop principal, o jogo
while rodando:
    for cano in canos:
        cano["x"] -= 4
    
    # Eventos
    for evento in pygame.event.get():

        if evento.type == pygame.QUIT:
            rodando = False

        if evento.type == pygame.KEYDOWN:

            if evento.key == pygame.K_SPACE:
                velocidade_y = forca_pulo
                som_pulo.play()

    # Física
    velocidade_y += gravidade
    bird_y += velocidade_y

    # Fundo
    tela.fill((135, 206, 235))
    
    # Pássaro
    if velocidade_y < 0:
        bird_img = bird_up
    else:
        bird_img = bird_down

    bird_rect = bird_img.get_rect(
        topleft=(bird_x, bird_y)
    )
    angulo = -velocidade_y * 3
    bird_rotacionado = pygame.transform.rotate(
        bird_img,
        angulo
    )
    tela.blit(
        bird_rotacionado,
        (bird_x, bird_y)
    )

    # Desenha os canos
    for cano in canos:
        # Retângulos de Colisão
        cano_superior = pygame.Rect(
            cano["x"],
            0,
            cano_largura,
            cano["abertura_y"]
        )
        cano_inferior = pygame.Rect(
            cano["x"],
            cano["abertura_y"] + abertura_altura,
            cano_largura,
            ALTURA - cano["abertura_y"] - abertura_altura
        )
        
        # Canos com textura
        # Corpo do cano inferior
        body_bottom = pygame.transform.scale(
            pipe_body,
            (cano_largura, cano_inferior.height)
        )
        tela.blit(
            body_bottom,
            (cano_inferior.x, cano_inferior.y)
        )
        # Tampa inferior
        cap_bottom = pygame.transform.scale(
            pipe_cap,
            (cano_largura + 20, 40)
        )
        # O cano inferior completo
        tela.blit(
            cap_bottom,
            (
                cano_inferior.x - 10,
                cano_inferior.y - 20
            )
        )
        
        # Corpo do cano superior
        body_top = pygame.transform.scale(
            pygame.transform.flip(
                pipe_body,
                False,
                True
            ),
            (cano_largura, cano_superior.height)
        )
        tela.blit(
            body_top,
            (cano_superior.x, 0)
        )
        # Tampa superior
        cap_top = pygame.transform.flip(
            cap_bottom,
            False,
            True
        )
        tela.blit(
            cap_top,
            (
                cano_superior.x - 10,
                cano_superior.height - 20
            )
        )

        # Retângulos de colisão
        if (
            bird_rect.colliderect(cano_superior)
            or
            bird_rect.colliderect(cano_inferior)
        ):
            pygame.mixer.music.stop()
            som_bateu.play()
            pygame.time.wait(500)
            # Mensagem de Game Over
            game_over()
            # Encerra o jogo
            rodando = False 
    
    # Pontuação
    for cano in canos:
        if (
            not cano["pontuado"]
            and bird_x > cano["x"] + cano_largura
        ):
            pontos += 1
            som_ponto.play()
            cano["pontuado"] = True
    
        # Reaproveitando os canos
        if cano["x"] < -cano_largura:
            cano["x"] = LARGURA + 300
            cano["abertura_y"] = random.randint(
                100,
                ALTURA - abertura_altura - 150
            )
            cano["pontuado"] = False
    
    # Controlando a altura do pássaro           
    if (bird_y < 0) or (bird_y + bird_altura > ALTURA):
            pygame.mixer.music.stop()
            som_bateu.play()
            pygame.time.wait(500)
            # Mensagem de Game Over
            game_over()
            # Encerra o jogo
            rodando = False

    # Mostra os pontos
    pontuacao = fonte_pontos.render(
        f"Pontuacao: {pontos}",
        True,
        (255, 255, 255)
    )
    tela.blit(pontuacao, (10, 10))
    
    pygame.display.update()
    clock.tick(60)

pygame.quit()
sys.exit()