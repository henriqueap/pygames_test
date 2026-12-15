import random
import pygame

from assets import Assets
from entidades.nave import Nave
from entidades.tiro import Tiro
from entidades.meteoro import Meteoro
from entidades.particula import Particula


class Game:

    LARGURA = 800
    ALTURA = 600
    FPS = 60

    def __init__(self):

        pygame.init()
        pygame.mixer.init()

        self.fonte = pygame.font.SysFont(None, 32)

        self.tela = pygame.display.set_mode(
            (self.LARGURA, self.ALTURA)
        )

        pygame.display.set_caption(
            "Asteroids"
        )

        self.clock = pygame.time.Clock()

        self.rodando = True

        Assets.carregar()

        pygame.mixer.music.play(-1)

        self.nave = Nave()

        self.tiros = []

        self.meteoroides = []

        self.fase = 1

        self.criar_fase()

        self.particulas = []

        self.pontos = 0

        self.vidas = 3

        self.recorde = 0

        self.invulneravel = 0

    # --------------------------------------------------
    # Explosões
    # --------------------------------------------------

    def criar_explosao_meteoro(
        self,
        x,
        y
    ):

        for _ in range(15):

            self.particulas.append(

                Particula(
                    x,
                    y,

                    random.uniform(-3, 3),
                    random.uniform(-3, 3),

                    30,

                    (180, 180, 180)
                )

            )

    def criar_explosao_nave(
        self,
        x,
        y
    ):

        for _ in range(50):

            self.particulas.append(

                Particula(
                    x,
                    y,

                    random.uniform(-6, 6),
                    random.uniform(-6, 6),

                    60,

                    random.choice(
                        [
                            (255, 255, 255),
                            (255, 255, 0),
                            (255, 150, 0),
                            (255, 40, 0)
                        ]
                    )
                )

            )

    # --------------------------------------------------
    # Eventos
    # --------------------------------------------------

    def processar_eventos(self):

        for evento in pygame.event.get():

            if evento.type == pygame.QUIT:

                self.rodando = False

            elif evento.type == pygame.KEYDOWN:

                if evento.key == pygame.K_SPACE:

                    self.atirar()

    # --------------------------------------------------
    # Tiros
    # --------------------------------------------------

    def atirar(self):

        x, y = self.nave.posicao

        self.tiros.append(

            Tiro(
                x,
                y,
                self.nave.angulo
            )

        )

        Assets.LASER_SHOT.play()

    # --------------------------------------------------
    # Input contínuo
    # --------------------------------------------------

    def processar_input(self):

        teclas = pygame.key.get_pressed()

        if teclas[pygame.K_LEFT]:

            self.nave.girar(
                "esquerda"
            )

        if teclas[pygame.K_RIGHT]:

            self.nave.girar(
                "direita"
            )

        if teclas[pygame.K_UP]:

            self.nave.acelerar()

    # --------------------------------------------------
    # Atualização
    # --------------------------------------------------

    def atualizar(self):

        self.nave.atualizar()

        if self.invulneravel > 0:

            self.invulneravel -= 1

        for tiro in self.tiros[:]:

            tiro.atualizar()

            if tiro.fora_tela():

                self.tiros.remove(
                    tiro
                )

        for meteoro in self.meteoroides:

            meteoro.atualizar()

        for particula in self.particulas[:]:

            particula.atualizar()

            if not particula.viva:

                self.particulas.remove(
                    particula
                )

        self.processar_colisoes()

        self.recorde = max(
            self.recorde,
            self.pontos
        )

        if len(self.meteoroides) == 0:

            # Avança a fase
            self.fase += 1

            # Limpa tiros remanescentes da fase anterior
            self.tiros.clear()

            # Cria os novos meteoros primeiro
            self.criar_fase()

            # Protege o jogador no início da nova fase
            self.invulneravel = 120

            # Exibe a mensagem com os novos meteoros já na tela
            self.mostrar_proxima_fase()

    # --------------------------------------------------
    # Colisões
    # --------------------------------------------------

    def processar_colisoes(self):

        for tiro in self.tiros[:]:

            for meteoro in self.meteoroides[:]:

                x, y = tiro.posicao

                if meteoro.colidiu(
                    x,
                    y,
                    tiro.raio
                ):

                    # Toca o som da explosão
                    Assets.ASTEROID_EXPLOSION.play()

                    # Desenha a explosão
                    self.criar_explosao_meteoro(
                        meteoro.x,
                        meteoro.y
                    )

                    if tiro in self.tiros:

                        self.tiros.remove(
                            tiro
                        )

                    self.meteoroides.remove(
                        meteoro
                    )

                    self.meteoroides.extend(
                        meteoro.quebrar()
                    )

                    self.pontos += (
                        meteoro.pontuacao
                    )

                    break

        if self.invulneravel <= 0:

            for meteoro in self.meteoroides:

                x, y = self.nave.posicao

                if meteoro.colidiu(
                    x,
                    y,
                    self.nave.raio
                ):

                    # Perde uma vida
                    self.vidas -= 1

                    ## Testa a quantidade de vidas

                    # Game over
                    if self.vidas <= 0:

                        self.game_over()

                    # Respawn da nave
                    else:

                        self.respawn_nave()

                    break

    def reiniciar(self):

        self.nave = Nave()

        self.tiros = []

        self.particulas = []

        self.fase = 1

        self.pontos = 0

        self.vidas = 3

        self.invulneravel = 120

        self.criar_fase()

        pygame.mixer.music.play(-1)

    # --------------------------------------------------
    # Game Over
    # --------------------------------------------------

    def game_over(self):

        pygame.mixer.music.stop()

        Assets.SHIP_EXPLOSION.play()

        x, y = self.nave.posicao

        self.criar_explosao_nave(
            x,
            y
        )

        # Exibir explosão por 1 segundo

        for _ in range(60):

            self.tela.fill(
                (0, 0, 0)
            )

            for particula in self.particulas[:]:

                particula.atualizar()

                if not particula.viva:

                    self.particulas.remove(
                        particula
                    )

            for particula in self.particulas:

                particula.desenhar(
                    self.tela
                )

            pygame.display.flip()

            self.clock.tick(60)

        ## Mostrar tela final

        esperando = True

        while esperando:

            for evento in pygame.event.get():

                if evento.type == pygame.QUIT:

                    esperando = False

                elif evento.type == pygame.KEYDOWN:

                    if evento.key == pygame.K_ESCAPE:

                        esperando = False

                    elif evento.key == pygame.K_RETURN:

                        self.reiniciar()

                        return

            self.tela.fill((0, 0, 0))

            texto_game_over = self.fonte.render(
                "GAME OVER",
                True,
                (255, 50, 50)
            )

            texto_pontos = self.fonte.render(
                f"Pontuacao Final: {self.pontos}",
                True,
                (255, 255, 255)
            )

            texto_recorde = self.fonte.render(
                   f"Recorde Atual: {self.recorde}",
                True,
             (255, 255, 255)
            )

            texto_saida = self.fonte.render(
                "Pressione ESC para sair ou ENTER para continuar",
                True,
                (180, 180, 180)
            )

            self.tela.blit(
                texto_game_over,
                (310, 200)
            )

            self.tela.blit(
                texto_pontos,
                (280, 250)
            )

            self.tela.blit(
                texto_recorde,
                (290, 300)
            )

            self.tela.blit(
                texto_saida,
                (120, 350)
            )

            pygame.display.flip()

            self.clock.tick(60)

        self.rodando = False

    def respawn_nave(self):

        while True:

            # Gera coordenadas aleatórias

            x = random.randint(100, 700)
            y = random.randint(100, 500)

            # Define seguro

            seguro = True

            # Testa de a nave foi colocada em um lugar perigoso

            for meteoro in self.meteoroides:

                if meteoro.colidiu(
                    x,
                    y,
                    120
                ):

                    seguro = False

                    break

            # Se o lugar for seguro

            if seguro:

                # Respawna a nave

                self.nave = Nave()

                # Define as coordenadas

                self.nave.x = x
                self.nave.y = y

                # Ativa o contador de invulnerabilidade

                self.invulneravel = 120

                return

    def mostrar_proxima_fase(self):

        # Fonte maior para destaque
        fonte_fase = pygame.font.SysFont(
            None,
            72
        )

        texto = fonte_fase.render(
            f"FASE {self.fase}",
            True,
            (255, 255, 0)
        )

        # Centraliza o texto
        texto_rect = texto.get_rect(
            center=(
                self.LARGURA // 2,
                self.ALTURA // 2
            )
        )

        # Aproximadamente 0,75s
        for _ in range(45):

            # Desenha a cena completa ao fundo
            self.desenhar_cena()

            # Sobrepõe a mensagem
            self.tela.blit(
                texto,
                texto_rect
            )

            pygame.display.flip()

            self.clock.tick(60)

    def criar_fase(self):

        quantidade = min(
            5 + self.fase,
            15
        )

        self.meteoroides = []

        for _ in range(quantidade):

            while True:

                meteoro = Meteoro()

                x, y = self.nave.posicao

                if not meteoro.colidiu(
                    x,
                    y,
                    180
                ):

                    self.meteoroides.append(
                        meteoro
                    )

                    break
    
    def desenhar_cena(self):
        # Cria a tela preta
        
        self.tela.fill(
            (0, 0, 0)
        )

        # Configurando o texto da pontuação

        texto = self.fonte.render(
            f"Pontos: {self.pontos}",
            True,
            (255, 255, 255)
        )

        # Desenhando o texto da pontuação na tela

        self.tela.blit(
            texto,
            (10, 10)
        )

        # Configurando o texto das vidas

        texto_vidas = self.fonte.render(
            f"Vidas: {self.vidas}",
            True,
            (255, 255, 255)
        )

        # Desenhando o texto das vidas na tela

        self.tela.blit(
            texto_vidas,
            (10, 40)
        )

        # Configurando o texto das fases

        texto_fase = self.fonte.render(
            f"Fase: {self.fase}",
            True,
            (255, 255, 255)
        )

        # Desenhando o texto das fases na tela

        self.tela.blit(
            texto_fase,
            (10, 70)
        )

        # Aplica a invunerabilidade visualmente, a nave pisca

        if (
            self.invulneravel == 0
            or
            self.invulneravel % 10 < 5
        ):

            self.nave.desenhar(
                self.tela
            )

        for tiro in self.tiros:

            tiro.desenhar(
                self.tela
            )

        for meteoro in self.meteoroides:

            meteoro.desenhar(
                self.tela
            )

        for particula in self.particulas:

            particula.desenhar(
                self.tela
            )
    
    # --------------------------------------------------
    # Renderização
    # --------------------------------------------------

    def desenhar(self):
        self.desenhar_cena()
        pygame.display.flip()

    # --------------------------------------------------
    # Loop principal
    # --------------------------------------------------

    def executar(self):

        while self.rodando:

            self.processar_eventos()

            self.processar_input()

            self.atualizar()

            self.desenhar()

            self.clock.tick(
                self.FPS
            )

        pygame.quit()
