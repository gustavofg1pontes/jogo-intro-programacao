import pygame

LARGURA, ALTURA = 1400, 800
FPS = 60

BRANCO = (255, 255, 255)
CINZA = (210, 210, 220)
CEU = (135, 206, 235)
AZUL_ESCURO = (40, 70, 110)
VERMELHO = (200, 40, 40)

OURO = (255, 200, 40)
PRATA = (200, 205, 215)
BRONZE = (205, 130, 70)


fonte_titulo = pygame.font.SysFont("arial", 110, bold=True)
fonte_secao = pygame.font.SysFont("arial", 80, bold=True)
fonte_botao = pygame.font.SysFont("arial", 38, bold=True)
fonte_texto = pygame.font.SysFont("arial", 28)
fonte_pequena = pygame.font.SysFont("arial", 22)


def desenhar_nuvens(tela, offset):
    for i, (nx, ny) in enumerate([
        (100, 100), (350, 180), (520, 80),
        (220, 300), (800, 150), (1000, 250), (1200, 100)
    ]):
        x = (nx - offset * (0.3 + i * 0.1)) % (LARGURA + 120) - 60
        pygame.draw.ellipse(tela, CINZA, (x, ny, 90, 30))
        pygame.draw.ellipse(tela, BRANCO, (x + 15, ny - 12, 50, 28))


def texto_central(tela, msg, y, fonte, cor=BRANCO):
    s = fonte.render(msg, True, cor)
    tela.blit(s, (LARGURA // 2 - s.get_width() // 2, y))
