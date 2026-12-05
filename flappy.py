import pygame
from entities.Aviao import Aviao
from util import audio
from entities.Cano import Cano
import sys
from util.load_joystick import joystick
from util.RecordeManager import RecordeManager
from util.common import (
    desenhar_nuvens, texto_central,
    LARGURA, ALTURA, BRANCO, CEU, FPS,
    fonte_pequena, AZUL_ESCURO, VERMELHO, OURO
)


tela = pygame.display.set_mode((LARGURA, ALTURA))
pygame.display.set_caption("Flappy Plane")
clock = pygame.time.Clock()
fonte = pygame.font.SysFont("arial", 36, bold=True)
recorde_manager = RecordeManager()

INTERVALO_CANOS = 1500  # ms

fonte_gigante = pygame.font.SysFont("arial", 110, bold=True)
fonte_titulo_fim = pygame.font.SysFont("arial", 72, bold=True)
fonte_botao = pygame.font.SysFont("arial", 34, bold=True)

OPCOES_FIM = ["Jogar de novo", "Menu"]

PAINEL = pygame.Rect(LARGURA // 2 - 340, 70, 680, 660)
BOTOES_FIM = [
    pygame.Rect(LARGURA // 2 - 150, 530 + i * 90, 300, 66)
    for i in range(2)
]


def texto(msg, centro, f, cor=BRANCO):
    s = f.render(msg, True, cor)
    tela.blit(s, s.get_rect(center=centro))


def desenhar_tela_fim(pontos, pontuacoes, novo_recorde, selecionado, agora):
    pygame.draw.rect(tela, BRANCO, PAINEL, border_radius=28)
    faixa = pygame.Rect(PAINEL.x, PAINEL.y, PAINEL.width, 120)
    pygame.draw.rect(tela, VERMELHO, faixa, border_top_left_radius=28, border_top_right_radius=28)
    texto("FIM DE JOGO", faixa.center, fonte_titulo_fim)

    cx = PAINEL.centerx
    texto("PONTOS", (cx, 205), fonte_pequena, AZUL_ESCURO)
    texto(str(pontos), (cx, 280), fonte_gigante, VERMELHO)

    if novo_recorde:
        texto("NOVO RECORDE!", (cx, 370), fonte_botao, OURO)
    else:
        texto(f"Recorde: {pontuacoes[0]}", (cx, 370), fonte_pequena, AZUL_ESCURO)

    for i in range(3):
        texto(f"{i + 1}. {pontuacoes[i]} pontos", (cx, 425 + i * 36), fonte_pequena, AZUL_ESCURO)

    for i, (r, rotulo) in enumerate(zip(BOTOES_FIM, OPCOES_FIM)):
        sel = i == selecionado
        pygame.draw.rect(tela, VERMELHO if sel else (235, 238, 245), r, border_radius=18)
        texto(rotulo, r.center, fonte_botao, BRANCO if sel else AZUL_ESCURO)


def main():
    aviao = Aviao()
    canos = []
    pontos = 0
    estado = "jogando"
    ultimo_cano = pygame.time.get_ticks()
    offset = 0

    pontuacoes = recorde_manager.carregar_pontuacoes()
    novo_recorde = False
    selecionado = 0

    audio.musica("jogo")

    while True:
        agora = pygame.time.get_ticks()
        acao = None  # 0 = jogar de novo, 1 = menu

        for e in pygame.event.get():
            if e.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            if e.type == pygame.KEYDOWN:
                if e.key == pygame.K_n:
                    audio.alternar_mudo()

                if e.key in (pygame.K_ESCAPE, pygame.K_m):
                    audio.parar_musica()
                    return  # volta para o menu principal

                if estado == "fim":
                    if e.key in (pygame.K_w, pygame.K_UP, pygame.K_s, pygame.K_DOWN):
                        selecionado = (selecionado + 1) % len(OPCOES_FIM)
                        audio.tocar("mover")
                    elif e.key == pygame.K_r:
                        acao = 0 
                    elif e.key in (
                        pygame.K_RETURN, pygame.K_KP_ENTER, pygame.K_SPACE
                    ):
                        acao = selecionado

            if estado == "fim":
                if e.type == pygame.MOUSEMOTION:
                    for i, r in enumerate(BOTOES_FIM):
                        if r.collidepoint(e.pos):
                            if selecionado != i:
                                audio.tocar("mover")
                            selecionado = i

                if e.type == pygame.MOUSEBUTTONDOWN and e.button == 1:
                    for i, r in enumerate(BOTOES_FIM):
                        if r.collidepoint(e.pos):
                            acao = i

                if e.type == pygame.JOYBUTTONDOWN and e.button == 0:
                    acao = selecionado

        if acao == 1:
            return  

        if acao == 0:
            audio.musica("jogo")

            aviao = Aviao()
            canos = []
            pontos = 0
            estado = "jogando"
            ultimo_cano = agora
            selecionado = 0

        teclas = pygame.key.get_pressed()
        offset += 1

        if estado == "jogando":
            aviao.mover(teclas, joystick)

            if agora - ultimo_cano > INTERVALO_CANOS:
                canos.append(Cano())
                ultimo_cano = agora

            for cano in canos:
                cano.mover()

                if not cano.passou and cano.x + cano.largura_cano < aviao.x:
                    cano.passou = True
                    pontos += 1
                    audio.tocar("ponto")

                for r in cano.rects():
                    if estado == "jogando" and aviao.rect().colliderect(r):
                        estado = "fim"
                        novo_recorde = pontos > pontuacoes[0]

                        audio.parar_musica()
                        audio.tocar("bater")
                        audio.tocar("fim")
                        recorde_manager.atualizar(pontos) #coleta recorde

            canos = [cano for cano in canos if cano.x > -cano.largura_cano - 10]

        tela.fill(CEU)
        desenhar_nuvens(tela, offset)

        for cano in canos:
            cano.desenhar(tela)

        aviao.desenhar(tela)

        if estado == "jogando":
            texto_central(tela, str(pontos), 30, fonte)
        elif estado == "fim":
            desenhar_tela_fim(pontos, pontuacoes, novo_recorde, selecionado, agora)

        pygame.display.flip()
        clock.tick(FPS)
