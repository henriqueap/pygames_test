import math
import pygame
import random
import sys

# Inicializa o pygame
pygame.init()
pygame.mixer.init()

# BG Music
pygame.mixer.music.load(
    "./sounds/asteroids/asteroids-theme.wav"
)
pygame.mixer.music.set_volume(0.5)
pygame.mixer.music.play(-1)

# Sons
laser_shot = pygame.mixer.Sound(
    "./sounds/asteroids/laser-shot.wav"
)
laser_shot.set_volume(0.3)
ship_explosion = pygame.mixer.Sound(
    "./sounds/asteroids/ship-explosion.wav"
)
ship_explosion.set_volume(0.3)
ship_explosion = pygame.mixer.Sound(
    "./sounds/asteroids/ship-explosion.wav"
)
ship_explosion.set_volume(0.4)
asteroid_explosion = pygame.mixer.Sound(
    "./sounds/asteroids/asteroid-explosion.wav"
)
asteroid_explosion.set_volume(0.3)

# Dimensões da tela
LARGURA = 800
ALTURA = 600

# Desenha a tela e coloca o título do jogo
tela = pygame.display.set_mode((LARGURA, ALTURA))
pygame.display.set_caption("Asteroids")

# FPS
clock = pygame.time.Clock()

# Configura as fontes das mensagens
fonte_gameover = pygame.font.SysFont(None, 60)
fonte_pontos = pygame.font.SysFont(None, 40)

# Coordenadas iniciais da Nave
player_x = 400
player_y = 300

# Carrega a imagem da nave
nave_img = pygame.image.load(
    "./images/asteroids_nave.png"
).convert_alpha()
# Escalando a imagem da nave para 64x64 pixels
nave_img = pygame.transform.scale(
    nave_img,
    (64, 64)
)

# Carrega a imagem do tiro
tiro_img = pygame.image.load(
    "./images/asteroids_tiro.png"
).convert_alpha()
# Escalando a imagem do tiro para 16x16 pixels
tiro_img = pygame.transform.scale(
    tiro_img,
    (16, 16)
)
# Carrega a imagem do meteoro e do meteorito
meteoro_img = pygame.image.load(
    "./images/asteroids_meteoro.png"
).convert_alpha()
meteorito_img = pygame.image.load(
    "./images/asteroids_meteorito.png"
).convert_alpha()
# Escalando a imagem do meteoro e do meteorito
meteoro_img = pygame.transform.scale(
    meteoro_img,
    (80, 80)
)
meteorito_img = pygame.transform.scale(
    meteorito_img,
    (40, 40)
)

# Definindo parâmetros
angulo = 0

vel_x = 0
vel_y = 0

aceleracao = 0.2
rotacao = 4

pontos = 0

VELOCIDADE_TIRO = 12

# Tiros
tiros = []

METEORO_TAMANHO = 80
METEORO_COLISAO = 70

METEORITO_TAMANHO = 40
METEORITO_COLISAO = 35

MAX_METEOROIDES = 12

RAIO_NAVE = 16

# Função para obter o círculo de colisão do meteoroide
def obter_circulo_meteoro(meteoro):
    # Define o círculo de colisão do meteoroide de acordo com o tipo
    if meteoro["tipo"] == "grande":
        return {
            "cx": meteoro["x"] + 41,
            "cy": meteoro["y"] + 40,
            "raio": 34
        }
    else:
        return {
            "cx": meteoro["x"] + 20,
            "cy": meteoro["y"] + 20,
            "raio": 14
        }

# Função para verificar colisão entre dois círculos
def colidiu_circulo(x1, y1, r1,
                    x2, y2, r2):

    distancia = math.hypot(
        x1 - x2,
        y1 - y2
    )

    return distancia <= (r1 + r2)

# Função para criar um meteoroide em uma posição aleatória fora da tela
def criar_meteoro():
    # Define o centro da tela
    centro_x = LARGURA / 2
    centro_y = ALTURA / 2
    # Escolhe um ângulo aleatório para a posição inicial do meteoroide
    angulo = random.uniform(
        0,
        2 * math.pi
    )
    # Calcula a posição inicial do meteoroide fora da tela usando o ângulo escolhido
    x = centro_x + math.cos(angulo) * 550
    y = centro_y + math.sin(angulo) * 550
    # Define uma velocidade aleatória para o meteoroide
    velocidade = random.uniform(0.2, 0.4)
    # Calcula a direção do meteoroide em direção ao centro da tela
    direcao = math.atan2(
        centro_y - y,
        centro_x - x
    )
    # Calcula as componentes de velocidade do meteoroide
    vel_x = math.cos(direcao) * velocidade
    vel_y = math.sin(direcao) * velocidade
    # Retorna o meteoroide criado
    return {
        "x": x,
        "y": y,
        "vel_x": vel_x,
        "vel_y": vel_y,
        "tipo": "grande"
    }

# Função para criar um meteoroide na mesma linha do meteoroide destruído, mas em uma posição aleatória fora da tela
def criar_meteoro_na_mesma_linha(y):
    # Escolhe um lado aleatório da tela para criar o meteoroide
    lado = random.choice(["esquerda", "direita"])
    # Define a posição inicial do meteoroide de acordo com o lado escolhido
    if lado == "esquerda":
        x = -METEORO_TAMANHO
        vel_x = random.uniform(0.2, 0.4)
    else:
        x = LARGURA + METEORO_TAMANHO
        vel_x = random.uniform(-0.4, -0.2)
    
    # Define a posição y do meteoroide como a mesma do meteoroide destruído
    return {
        "x": x,
        "y": y,
        "vel_x": vel_x,
        "vel_y": random.uniform(-1.5, 1.5),
        "tipo": "grande"
    }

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
    # Pinta a tela e desenha os textos
    tela.fill((30, 30, 30))
    tela.blit(texto_gameover, (250, 250))
    tela.blit(texto_pontos, (250, 300))
    # Atualiza a tela e espera 3 segundos
    pygame.display.update()
    pygame.time.wait(3000)

# Lista de meteoroides
meteoroides = []

# Criando os meteoroides
for i in range(5):
    meteoroides.append(
        criar_meteoro()
    )

# Lista de partículas
particulas = []

# Função para criar explosão de asteroide
def criar_explosao_asteroide(x, y):
    for _ in range(15):
        particulas.append({
            "x": x,
            "y": y,
            "vx": random.uniform(-3, 3),
            "vy": random.uniform(-3, 3),
            "vida": 30,
            "cor": (180, 180, 180)
        })

# Função para criar explosão da nave
def criar_explosao_nave(x, y):
    for _ in range(300):
        angulo = random.uniform(
            0,
            2 * math.pi
        )
        velocidade = random.uniform(
            2,
            7
        )
        particulas.append({
            "x": x,
            "y": y,

            "vx": math.cos(angulo) * velocidade,
            "vy": math.sin(angulo) * velocidade,

            "vida": 60,

            "cor": random.choice([
                (255, 180, 0),
                (255, 100, 0),
                (255, 255, 100)
            ])
        })

# Controla se o jogo está rodando
rodando = True
     
# Função de criar fases

# Loop principal
while rodando:
    # O listener de eventos
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            rodando = False
        # Pressionando a tecla de espaço, atira    
        if evento.type == pygame.KEYDOWN:
            if evento.key == pygame.K_SPACE:
                # Toca o som do tiro
                laser_shot.play()
                # Adiciona um tiro na lista de tiros
                tiros.append({
                    "x": player_x,
                    "y": player_y,
                    "angulo": angulo
                })
    
    # Obtendo as teclas pressionadas
    teclas = pygame.key.get_pressed()
    # Pressionando a seta para a esquerda ou para a direita, rotaciona a nave
    if teclas[pygame.K_LEFT]:
        angulo += rotacao
    if teclas[pygame.K_RIGHT]:
        angulo -= rotacao
    # Pressionando a seta para cima, acelera a nave
    if teclas[pygame.K_UP]:
        vel_x += math.cos(
            math.radians(angulo)
        ) * aceleracao

        vel_y -= math.sin(
            math.radians(angulo)
        ) * aceleracao
    
    # Movimento da nave
    player_x += vel_x
    player_y += vel_y
    # Aplicando a fricção para reduzir a velocidade da nave
    vel_x *= 0.99
    vel_y *= 0.99
    # Fazendo a nave reaparecer do outro lado da tela
    # Controle de limite horizontal da nave
    if player_x > LARGURA:
        player_x = 0
    if player_x < 0:
        player_x = LARGURA
    # Controle de limite vertical da nave
    if player_y > ALTURA:
        player_y = 0
    if player_y < 0:
        player_y = ALTURA

    # Movimento dos tiros    
    for tiro in tiros[:]:
        # Movimento horizontal do tiro
        tiro["x"] += math.cos(
            math.radians(tiro["angulo"])
        ) * VELOCIDADE_TIRO
        # Movimento vertical do tiro
        tiro["y"] -= math.sin(
            math.radians(tiro["angulo"])
        ) * VELOCIDADE_TIRO
        # Removendo os tiros que saíram da tela
        if (
            tiro["x"] < 0
            or tiro["x"] > LARGURA
            or tiro["y"] < 0
            or tiro["y"] > ALTURA
            ):
            tiros.remove(tiro)

    # Movimento dos meteoroides
    for meteoroide in meteoroides:
        meteoroide["x"] += meteoroide["vel_x"]
        meteoroide["y"] += meteoroide["vel_y"]
        # Fazendo os meteoroides reaparecerem do outro lado da tela
        if meteoroide["x"] > LARGURA:
            meteoroide["x"] = 0
        if meteoroide["x"] < 0:
            meteoroide["x"] = LARGURA
        if meteoroide["y"] > ALTURA:
            meteoroide["y"] = 0
        if meteoroide["y"] < 0:
            meteoroide["y"] = ALTURA
    
    # Preenche a tela com a cor azul RGB(0,0,20)
    tela.fill((0, 0, 20))

    # Desenha a nave do player
    nave_rotacionada = pygame.transform.rotate(
            nave_img,
            angulo
        )
    # Obtendo o retângulo da nave rotacionada para centralizar a imagem
    rect = nave_rotacionada.get_rect(
        center=(player_x, player_y)
    )
    # Desenhando a nave na tela
    tela.blit(
        nave_rotacionada,
        rect
    )
    
    # Desenhando os tiros
    for tiro in tiros:
        # Rotacionando a imagem do tiro de acordo com o ângulo do tiro
        tiro_rotacionado = pygame.transform.rotate(
            tiro_img,
            tiro["angulo"]
        )
        # Obtendo o retângulo do tiro rotacionado para centralizar a imagem
        tiro_rect = tiro_rotacionado.get_rect(
            center=(tiro["x"], tiro["y"])
        )
        # Desenhando o tiro na tela
        tela.blit(
            tiro_rotacionado,
            tiro_rect
        )
    
    # Desenhando os meteoroides
    for meteoroide in meteoroides:
        if meteoroide["tipo"] == "grande":
            tela.blit(
                meteoro_img,
                (meteoroide["x"], meteoroide["y"])
            )
        else:
            tela.blit(
                meteorito_img,
                (meteoroide["x"], meteoroide["y"])
            )
    
    # Colisão do tiro com os meteoroides
    for tiro in tiros[:]:
        # Verifica a colisão do tiro com cada meteoroide
        for meteoroide in meteoroides[:]:
            # Obtendo o círculo de colisão do meteoroide
            circulo = obter_circulo_meteoro(meteoroide)
            # Verifica se houve colisão entre o tiro e o meteoroide
            if colidiu_circulo(
                tiro["x"],
                tiro["y"],
                4,
                circulo["cx"],
                circulo["cy"],
                circulo["raio"]
            ):
                # Toca o som da explosão do meteoroide
                asteroid_explosion.play()
                # Cria a explosão do meteoroide
                criar_explosao_asteroide(
                    circulo["cx"],
                    circulo["cy"]
                )
                
                # Remove o tiro da lista de tiros
                if tiro in tiros:
                    tiros.remove(tiro)
                # Identifica o tipo do meteoroide e cria dois meteoroides pequenos se for grande
                if meteoroide["tipo"] == "grande":
                    meteoroides.remove(meteoroide)
                    pontos += 20
                    # Cria dois meteoroides pequenos com velocidades aleatórias
                    for i in range(2):
                        # Adiciona um meteoroide pequeno na lista de meteoroides
                        meteoroides.append({
                            "x": meteoroide["x"],
                            "y": meteoroide["y"],
                            "vel_x": random.uniform(-2, 2),
                            "vel_y": random.uniform(-2, 2),
                            "tipo": "pequeno"
                        })
                # Se o meteoroide for pequeno, apenas remove da lista e adiciona pontos
                else:
                    # Armazena a posição y do meteoroide destruído
                    y_original = meteoroide["y"] + random.randint(-50, 50)
                    # Remove o meteoroide da lista e cria um novo meteoroide grande
                    meteoroides.remove(meteoroide)
                    pontos += 50
                    # Verifica se o número de meteoroides é menor que o máximo permitido antes de criar um novo meteoroide
                    if len(meteoroides) < MAX_METEOROIDES:
                        # Cria um novo meteoroide grande em uma posição aleatória fora da tela 
                        meteoroides.append(
                            criar_meteoro_na_mesma_linha(y_original)
                        )
                # Sai do loop de meteoroides para evitar erros de iteração
                break
    
    # # Desenhando o retângulo da nave para depuração
    # pygame.draw.circle(
    #     tela,
    #     (0, 255, 0),
    #     (int(player_x), int(player_y)),
    #     RAIO_NAVE, 1
    # )

    # # Desenhando os círculos de colisão dos meteoroides para depuração
    # for meteoroide in meteoroides:
    #     circulo = obter_circulo_meteoro(
    #         meteoroide
    #     )
    #     pygame.draw.circle(
    #         tela,
    #         (255, 0, 0),
    #         (
    #             int(circulo["cx"]),
    #             int(circulo["cy"])
    #         ),
    #         circulo["raio"],
    #         1
    #     )
    
    # Colisão da nave com meteoroide
    for meteoroide in meteoroides:
        # Obtendo o círculo de colisão do meteoroide
        circulo = obter_circulo_meteoro(
            meteoroide
        )
        # Verifica se houve colisão entre a nave e o meteoroide
        if colidiu_circulo(
            player_x,
            player_y,
            RAIO_NAVE,
            circulo["cx"],
            circulo["cy"],
            circulo["raio"]
        ):
            # Cria a explosão da nave
            criar_explosao_nave(player_x, player_y)
            ship_explosion.play()
            for _ in range(60):
                #tela.fill((0, 0, 20))
                # Atualizar partículas
                for p in particulas[:]:
                    # Atualiza a posição da partícula
                    p["x"] += p["vx"]
                    p["y"] += p["vy"]
                    # Diminui a vida da partícula
                    p["vida"] -= 1
                    # Remove a partícula se a vida for menor ou igual a zero
                    if p["vida"] <= 0:
                        particulas.remove(p)
                # Desenha as partículas na tela
                for p in particulas:
                    # Desenha cada partícula na tela
                    pygame.draw.circle(
                        tela, p["cor"],
                        (int(p["x"]), int(p["y"])), 3
                    )
                pygame.display.update()
                clock.tick(60)
            # Chama a função de Game Over e encerra o loop principal
            game_over()
            rodando = False
    
    # Atualiza as partículas para a explosão do meteoroide
    for p in particulas[:]:
        # Atualiza a posição da partícula
        p["x"] += p["vx"]
        p["y"] += p["vy"]
        # Diminui a vida da partícula
        p["vida"] -= 1
        # Remove a partícula se a vida for menor ou igual a zero
        if p["vida"] <= 0:
            particulas.remove(p)
    
    # Desenha as partículas na tela
    for p in particulas:
        pygame.draw.circle(
            tela,
            p["cor"],
            (
                int(p["x"]),
                int(p["y"])
            ),
            2
        )
    
    # Mostra os pontos
    pontuacao = fonte_pontos.render(
        f"Pontuacao: {pontos}",
        True,
        (255, 255, 255)
    )
    tela.blit(pontuacao, (10, 10))

    # Refresh da tela
    pygame.display.update()
    # Definindo o FPS
    clock.tick(60)

# Encerra o pygame e sai do terminal
pygame.quit()
sys.exit()