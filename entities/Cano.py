import pygame
import random
from entities.montanha import montar_montanha, largura_minima as larg_min_montanha
from entities.nuvem import montar_nuvem, largura_minima as larg_min_nuvem

QUEDA = 1.2            
SUAVIZACAO = 0.2
VEL_CANOS = 30     #velocidade horizontal

LARGURA, ALTURA = 1400, 800

class Cano:
    def __init__(self):
        self.espaco_canos = random.randint(150, 300)      #entre um obstaculo e outro surgir
        self.largura_cano = random.randint(max(larg_min_montanha(), larg_min_nuvem()), 1400)   
                                                                   #espaco entre nuvem e montanha
        self.x = LARGURA + 20       # onde surgem os canos
        self.topo_h = random.randint(80, ALTURA - self.espaco_canos - 80)     
        self.passou = False
        self.img_montanha = None
        self.img_nuvem = None

    def mover(self):
        self.x -= VEL_CANOS

    def rects(self):
        topo = pygame.Rect(self.x, 0, self.largura_cano, self.topo_h)      #hitbox da nuvem e montanha
        base_y = self.topo_h + self.espaco_canos
        base = pygame.Rect(self.x, base_y, self.largura_cano, ALTURA - base_y)
        return topo, base

    def montar_sprites(self):
        if self.img_nuvem is None:
            topo_r, base_r = self.rects()
            self.img_nuvem = montar_nuvem(topo_r.width, topo_r.height)
            self.img_montanha = montar_montanha(base_r.width, base_r.height)

    def desenhar(self, tela):
        topo_r, base_r = self.rects()
        self.montar_sprites()

        tela.blit(self.img_nuvem, topo_r)
        tela.blit(self.img_montanha, base_r)
