import pygame
import random
import sys

# Inicializa o pygame
pygame.init()
pygame.mixer.init()

# BG Music
pygame.mixer.music.load(
    "./sounds/space/space-theme.wav"
)
pygame.mixer.music.set_volume(0.5)
pygame.mixer.music.play(-1)

# Sons
laser_shot = pygame.mixer.Sound(
    "./sounds/space/laser-shot.wav"
)
laser_shot.set_volume(0.5)
alien_shot = pygame.mixer.Sound(
    "./sounds/space/alien-shot.wav"
)
alien_shot.set_volume(0.5)
alien_explosion = pygame.mixer.Sound(
    "./sounds/space/alien-explosion.wav"
)
alien_explosion.set_volume(0.5)

# Dimensões da tela
LARGURA = 800
ALTURA = 600

# Desenha a tela e coloca o título do jogo
tela = pygame.display.set_mode((LARGURA, ALTURA))
pygame.display.set_caption("Space Invaders")

# FPS
clock = pygame.time.Clock()

# Configura as fontes das mensagens
fonte_gameover = pygame.font.SysFont(None, 60)
fonte_pontos = pygame.font.SysFont(None, 40)

# Coordenadas iniciais da Nave
player_x = 400
player_y = 520

nave_img = pygame.image.load(
    "./images/player_ship.png"
).convert_alpha()
# Usa a nave como nave
player_img = pygame.transform.scale(
    nave_img,
    (80, 56)
)
# Usa a nave como vida
player_life_img = pygame.transform.scale(
    nave_img,
    (40, 28)
)

# Definindo parâmetros
velocidade = 6
pontos = 0
fase = 1
vidas = 3
velocidade_inimigos = 2
direcao = 1
OFFSET_CANHAO = 35
ALTURA_ALIEN = 48
LARGURA_ALIEN = 48

# Lista de tiros
tiros = []
tiros_inimigos = []

# Lista de inimigos
inimigos = []

# Controla se o jogo está rodando
rodando = True

# Função de vitória
def vitoria():
    # Define o texto da vitória
    texto_vitoria = fonte_gameover.render(
        "VOCE VENCEU!",
        True,
        (0, 255, 0)
    )
    # Define o texto da pontuação
    texto_pontos = fonte_pontos.render(
        f"Pontuacao: {pontos}",
        True,
        (255, 255, 255)
    )
    # Mensagem de alienígenas eliminados
    texto_bonus = fonte_pontos.render(
        "Todos os alienígenas eliminados!",
        True,
        (255, 255, 0)
    )
    # Pinta a tela
    tela.fill((0, 0, 20))
    # Desenha os dois primeiros textos
    tela.blit(texto_vitoria, (220, 250))
    tela.blit(texto_pontos, (220, 290))
    pygame.display.update()
    # Delay de 1s
    pygame.time.wait(1000)
   # Desenha os texto final
    tela.blit(texto_bonus, (180, 330))
    pygame.display.update()
    pygame.time.wait(3000)
    
# Função do Game Over
def game_over():
    pygame.mixer.music.stop()
    # Texto Game Over
    texto_gameover = fonte_gameover.render(
        "GAME OVER",
        True,
        (255, 0, 0)
    )
    # Texto Pontuação
    texto_pontos = fonte_pontos.render(
        f"Pontuacao: {pontos}",
        True,
        (255, 255, 255)
    )
     # Mensagem de alienígenas eliminados
    texto_onus = fonte_pontos.render(
        "Os alienígenas invadiram a Terra!",
        True,
        (255, 255, 0)
    )
    # Pinta a tela e desenha os textos
    tela.fill((30, 30, 30))
    tela.blit(texto_gameover, (250, 250))
    tela.blit(texto_pontos, (250, 300))
    pygame.display.update()
    # Delay de 1s
    pygame.time.wait(1000)
    # Desenha os texto final
    tela.blit(texto_onus, (160, 340))
    pygame.display.update()
    pygame.time.wait(3000)
      
# Função de criar fases
def criar_fase():
    # Lista de inimigos
    novos_inimigos = []
    # Monta a frota com 5 colunas
    for coluna in range(5):
        novos_inimigos.append({
            "x": 100 + coluna * 120,
            "y": 50,
            "sprite": alien_super_raro,
            "pontos": 30
        })
        novos_inimigos.append({
            "x": 100 + coluna * 120,
            "y": 100,
            "sprite": alien_raro,
            "pontos": 20
        })
        novos_inimigos.append({
            "x": 100 + coluna * 120,
            "y": 150,
            "sprite": alien_incomum,
            "pontos": 10
        })
        novos_inimigos.append({
            "x": 100 + coluna * 120,
            "y": 200,
            "sprite": alien_comum,
            "pontos": 5
        })
    return novos_inimigos

# Função para extrair os sprites de uma spritesheet
def cortar_sprite(sheet, x, y, largura, altura):
    # Define as dimensões da spritesheet
    sprite = pygame.Surface(
        (largura, altura),
        pygame.SRCALPHA
    )
    # Extrai o sprite
    sprite.blit(
        sheet,
        (0, 0),
        (x, y, largura, altura)
    )
    return sprite

# Carregando a spritesheet
spritesheet = pygame.image.load(
    "./images/space_spritesheet.png"
).convert_alpha()

# Lista de sprites de inimigos extraídos da spritesheet 4 X 3
SPRITES = []
# Calculando a altura e largura dos sprites
largura_sprite = spritesheet.get_width() // 4
altura_sprite = spritesheet.get_height() // 3
for linha in range(3):
    for coluna in range(4):
        # Corta os sprites
        sprite = cortar_sprite(
            spritesheet,
            coluna * largura_sprite,
            linha * altura_sprite,
            largura_sprite,
            altura_sprite
        )
        # Inclui na lista de sprites
        SPRITES.append(sprite)

# Selecionando os aliens
ALIEN_COMUM = SPRITES[0]
ALIEN_INCOMUM = SPRITES[3]
ALIEN_RARO = SPRITES[7]
ALIEN_SUPER_RARO = SPRITES[11]
alien_comum = pygame.transform.scale(ALIEN_COMUM, (LARGURA_ALIEN, ALTURA_ALIEN))
alien_incomum = pygame.transform.scale(ALIEN_INCOMUM, (LARGURA_ALIEN, ALTURA_ALIEN))
alien_raro = pygame.transform.scale(ALIEN_RARO, (LARGURA_ALIEN, ALTURA_ALIEN))
alien_super_raro = pygame.transform.scale(ALIEN_SUPER_RARO, (LARGURA_ALIEN, ALTURA_ALIEN))

# Colocando os inimigos da fase em inimigos
inimigos = criar_fase()

# Loop principal
while rodando:
    # O listener de eventos
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            rodando = False
        # Pressionando a tecla de espaço
        if evento.type == pygame.KEYDOWN:
            # Pressionando a tecla de espaço
            if evento.key == pygame.K_SPACE:
                laser_shot.play()
                # Inclui um tiro na lista
                tiros.append([
                    player_x + OFFSET_CANHAO,
                    player_y
                ])
    
    # Listener das teclas
    teclas = pygame.key.get_pressed()

    # Movimento da nave
    # Para a esquerda
    if teclas[pygame.K_LEFT]:
        player_x -= velocidade
    # Para a direita
    if teclas[pygame.K_RIGHT]:
        player_x += velocidade
    # Limitando o movimento da nave  
    if player_x < 0:
        player_x = 0
    if player_x > LARGURA - 80:
        player_x = LARGURA - 80
        
    # Movimento dos tiros    
    for tiro in tiros[:]:
        tiro[1] -= 10
        if tiro[1] < 0:
            tiros.remove(tiro)

    # Preenche a tela com a cor azul RGB(0,0,20)
    tela.fill((0, 0, 20))

    # Desenha a nave do player
    player_rect = pygame.Rect(
        player_x,
        player_y,
        80,
        56
    )
    tela.blit(
        player_img,
        (player_x, player_y)
    )
        
    # Desenha os inimigos
    for inimigo in inimigos:
        tela.blit(
            inimigo["sprite"],
            (
                inimigo["x"],
                inimigo["y"]
            )
        )
    
    # Variável que controla a mudança de sentido das naves   
    trocar_direcao = False
    
    # Movimento dos inimigos
    for inimigo in inimigos:
        inimigo["x"] += velocidade_inimigos * direcao

    # Testa se os inimigos chegaram ao final da tela e muda o sentido
    for inimigo in inimigos:
        if inimigo["x"] > LARGURA - LARGURA_ALIEN:
            trocar_direcao = True
        if inimigo["x"] < 0:
            trocar_direcao = True
    
    # Ao chegar no final e mudar direção, desce e inverte o sentido
    if trocar_direcao:
        direcao *= -1
        for inimigo in inimigos:
            inimigo["y"] += 30
    
    # Testa se algum inimigo chegou na linha da nave do jogador      
    for inimigo in inimigos:
        if inimigo["y"] + ALTURA_ALIEN >= player_y:
            game_over()
            rodando = False
    
    # Mecânica de selecionar um inimigo para atirar
    if inimigos and random.randint(1, 60) == 1:
        # Lista de naves na frente
        linha_frontal = {}
        for inimigo in inimigos:
            coluna = round(inimigo["x"] / 120)
            if (
                coluna not in linha_frontal
                or
                inimigo["y"] > linha_frontal[coluna]["y"]
            ):
                linha_frontal[coluna] = inimigo
        # Escolhe aleatoriamente uma nave que possa atirar
        atirador = random.choice(
            list(linha_frontal.values())
        )
        # Cria um novo tiro
        #if not alien_shot.get_num_channels():
        alien_shot.play()
        tiros_inimigos.append([
            atirador["x"] + (LARGURA_ALIEN // 2),
            atirador["y"] + ALTURA_ALIEN
        ])
    
    # Desenhando os tiros
    for tiro in tiros:
        pygame.draw.rect(
            tela,
            (255, 255, 0),
            (tiro[0], tiro[1], 10, 20)
        )
        
    # Desenhando os tiros inimigos
    for tiro in tiros_inimigos:
        pygame.draw.rect(
            tela,
            (255, 0, 255),
            (tiro[0], tiro[1], 10, 20)
        )
        
    # Mecânica de colisão
    # Criando os retângulos de colisão
    for tiro in tiros[:]:
        tiro_rect = pygame.Rect(
            tiro[0],
            tiro[1],
            10,
            20
        )
        for inimigo in inimigos[:]:
            # Criando os retângulos de colisão
            inimigo_rect = pygame.Rect(
                inimigo["x"],
                inimigo["y"],
                LARGURA_ALIEN,
                ALTURA_ALIEN
            )
            # Testando se houve colisão e retirando tanto o tiro quanto o inimigo
            if tiro_rect.colliderect(inimigo_rect):
                alien_explosion.play()
                tiros.remove(tiro)
                inimigos.remove(inimigo)
                pontos += inimigo["pontos"]
                break

    # Movimento dos tiros dos inimigos
    for tiro in tiros_inimigos[:]:
        tiro[1] += 6
        if tiro[1] > ALTURA:
            tiros_inimigos.remove(tiro)
    
    for tiro in tiros_inimigos[:]:
        # Criando os retângulos de colisão
        tiro_rect = pygame.Rect(
            tiro[0],
            tiro[1],
            8,
            18
        )
        # Testando se o tiro inmigo acertou
        if tiro_rect.colliderect(player_rect):
            tiros_inimigos.remove(tiro)
            vidas -= 1
        
        # Contabilizando as vidas
        if vidas <= 0:
            game_over()
            rodando = False
    
    # Quando todos os aliens são eliminados
    if len(inimigos) == 0:
        # Reseta os tiros
        tiros.clear()
        tiros_inimigos.clear()
        # Mostra a mensagem de nova fase
        texto_fase = fonte_gameover.render(
            f"FASE {fase + 1}",
            True,
            (255, 255, 0)
        )
        # Nova fase
        fase += 1
        # Aumenta a velocidade dos inimigos
        velocidade_inimigos += 1
        # Cria a nova fase
        inimigos = criar_fase()
        # Repinta a tela
        tela.fill((0, 0, 20))
        # Escreve a mensagem de nova fase
        tela.blit(texto_fase, (300, 250))
        # Atualiza a tela
        pygame.display.update()
        # Delay de 1,5 s
        pygame.time.wait(1500)
        
    # Mostra os pontos
    pontuacao = fonte_pontos.render(
        f"Pontuacao: {pontos}",
        True,
        (255, 255, 255)
    )
    tela.blit(pontuacao, (10, 10))

    texto_fase = fonte_pontos.render(
        f"Fase: {fase}",
        True,
        (255, 255, 255)
    )

    tela.blit(texto_fase, (350, 10))
        
    # Contador visual de vidas
    for vida in range(vidas):
        tela.blit(
            player_life_img,
            (
                650 + vida * 35,
                10
            )
        )

    # Refresh da tela
    pygame.display.update()
    # Definindo o FPS
    clock.tick(60)

# Encerra o pygame e sai do terminal
pygame.quit()
sys.exit()