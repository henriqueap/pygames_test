import pygame


class Assets:
 
    carregado = False

    @staticmethod
    def carregar():
     
        if Assets.carregado:
            return

        Assets.carregado = True

        # ------------------
        # Sprites
        # ------------------

        Assets.NAVE = pygame.image.load("./images/asteroids_nave.png").convert_alpha()
        Assets.NAVE = pygame.transform.scale(Assets.NAVE, (64, 64))

        Assets.METEORO = pygame.image.load("./images/asteroids_meteoro.png").convert_alpha()
        Assets.METEORO = pygame.transform.scale(Assets.METEORO, (80, 80))

        Assets.METEORITO = pygame.image.load("./images/asteroids_meteorito.png").convert_alpha()
        Assets.METEORITO = pygame.transform.scale(Assets.METEORITO, (40, 40))
        
        Assets.TIRO = pygame.image.load("./images/asteroids_tiro.png").convert_alpha()
        Assets.TIRO = pygame.transform.scale(Assets.TIRO, (8, 8)) 

        # ------------------
        # Sons
        # ------------------

        Assets.LASER_SHOT = pygame.mixer.Sound(
            "./sounds/asteroids/laser-shot.wav"
        )

        Assets.LASER_SHOT.set_volume(0.3)

        Assets.SHIP_EXPLOSION = pygame.mixer.Sound(
            "./sounds/asteroids/ship-explosion.wav"
        )

        Assets.SHIP_EXPLOSION.set_volume(0.4)

        Assets.ASTEROID_EXPLOSION = pygame.mixer.Sound(
            "./sounds/asteroids/asteroid-explosion.wav"
        )

        Assets.ASTEROID_EXPLOSION.set_volume(0.3)

        # ------------------
        # Música
        # ------------------

        pygame.mixer.music.load(
            "./sounds/asteroids/asteroids-theme.wav"
        )

        pygame.mixer.music.set_volume(0.5)