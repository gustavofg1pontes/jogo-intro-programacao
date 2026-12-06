import pygame

VEL_AVIAO = 20   #velocidade vertical
QUEDA = 1.2
SUAVIZACAO = 0.2
VEL_CANOS = 30     #velocidade horizontal
LARGURA, ALTURA = 1400, 800
#configuracao controle
ZONA_MORTA = 0.1
VEL_JOYSTICK = 15

VERMELHO = (200, 40, 40)


class Aviao:
    def __init__(self):
        self.x = 400       #posicao na tela
        
        self.y = float(ALTURA // 2)    #posicao na tela 
        self.w = 60        #width do aviao
        self.h = 26        # height do aviao
        self.vy = 0.0
        self.inclinacao = 0.0
        self.helice = 0
        self.fumaca = []        # [x, y, raio]

    def mover(self, teclas, joystick=None):
        if teclas[pygame.K_s]:
            alvo = -VEL_AVIAO
        elif teclas[pygame.K_w]:    #movimentacao
            alvo = VEL_AVIAO
        else:
            alvo = QUEDA

        # joystick conectado ou nao
        if joystick is not None:
            eixo_y = joystick.get_axis(1)

            if abs(eixo_y) > ZONA_MORTA:
                alvo = -eixo_y * VEL_JOYSTICK

        self.vy += (alvo - self.vy) * SUAVIZACAO
        self.y += self.vy                                #queda

        self.y = max(
            self.h // 2,
            min(ALTURA - self.h // 2, self.y)
        )                                                 #maximos e minimos 
        
        alvo_inc = max(-30, min(30, -self.vy * 5))
        self.inclinacao += (alvo_inc - self.inclinacao) * 0.15

    
        self.helice += 1

        
        if self.helice % 4 == 0:                            # animacao helice e fumaca
            self.fumaca.append([self.x - 32, self.y, 5.0])

        for f in self.fumaca:
            f[0] -= VEL_CANOS
            f[2] -= 0.15

        self.fumaca = [
            f for f in self.fumaca if f[2] > 0.5
        ]


    def rect(self):
        return pygame.Rect(int(self.x - self.w // 2 + 4), int(self.y - self.h // 2 + 2),
                           self.w - 8, self.h - 4)                                        #hitbox do aviao

    def desenhar(self, tela):
        # desenha fumaça
        for fx, fy, r in self.fumaca:
            pygame.draw.circle(tela, (235, 235, 240), (int(fx), int(fy)), int(r))

        # desenha aviao
        surf = pygame.Surface((100, 70), pygame.SRCALPHA)
        cx, cy = 50, 35
        # cauda
        pygame.draw.polygon(surf, (150, 20, 20), [(cx - 30, cy - 2), (cx - 18, cy - 2), (cx - 32, cy - 16)])
        # corpo
        pygame.draw.ellipse(surf, VERMELHO, (cx - 30, cy - 10, 60, 20))
        # cabine
        pygame.draw.ellipse(surf, (150, 220, 255), (cx + 2, cy - 10, 18, 11))
        # asa
        pygame.draw.polygon(surf, (150, 20, 20), [(cx - 8, cy), (cx + 8, cy), (cx - 8, cy + 18)])
        # hélice
        altura_helice = 18 if (self.helice // 2) % 2 == 0 else 8
        pygame.draw.rect(surf, (60, 60, 60), (cx + 29, cy - altura_helice // 2, 3, altura_helice))

        girado = pygame.transform.rotate(surf, self.inclinacao)
        tela.blit(girado, girado.get_rect(center=(int(self.x), int(self.y))))
