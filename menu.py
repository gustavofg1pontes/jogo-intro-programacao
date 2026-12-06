import math
import sys
from collections import defaultdict
import pygame

pygame.init()

import flappy
from flappy import (
    tela, clock
)
from entities.Aviao import Aviao
from util.load_joystick import joystick
from util.RecordeManager import RecordeManager
from util.common import (
    BRANCO, CEU, LARGURA, ALTURA, FPS,
    fonte_botao, fonte_pequena, fonte_secao, fonte_titulo, fonte_texto,
    desenhar_nuvens, texto_central, AZUL_ESCURO, VERMELHO
)
from util import audio


recorde_manager = RecordeManager()
audio.iniciar()

TEXTO = AZUL_ESCURO

# opções que aparecem no menu principal
OPCOES = ["Jogar", "Recordes", "Controles", "Sair"]

# tamanho dos botões e espaço entre eles
BOTAO_L, BOTAO_A, ESPACO = 360, 70, 22

# textos que aparecem na tela de controles
LINHAS_CONTROLES = [
    "S: sobe",
    "W: desce",
    "Joystick: analógico esquerdo (cima / baixo)",
    "M ou ESC: volta para o menu durante o jogo",
    "R: reinicia depois de bater",
    "N: liga / desliga o som",
]


# organiza os botões no centro da tela
def rects_botoes():
    y0 = 330
    x = LARGURA // 2 - BOTAO_L // 2
    return [pygame.Rect(x, y0 + i * (BOTAO_A + ESPACO), BOTAO_L, BOTAO_A)
            for i in range(len(OPCOES))]


# desenha um botão e muda sua cor quando ele está selecionado
def desenhar_botao(rect, rotulo, selecionado):
    pygame.draw.rect(tela, VERMELHO if selecionado else BRANCO, rect, border_radius=18)
    s = fonte_botao.render(rotulo, True, BRANCO if selecionado else TEXTO)
    tela.blit(s, s.get_rect(center=rect.center))


# desenha o fundo e, se necessário, também o avião
def fundo(offset, aviao):
    tela.fill(CEU)
    desenhar_nuvens(tela, offset)
    if aviao is not None:
        aviao.desenhar(tela)


# cria um avião que fica aparecendo no menu como decoração
def novo_aviao_decorativo():
    a = Aviao()
    a.x = 1080
    return a


# faz o avião do menu ficar subindo e descendo suavemente
def animar_aviao(aviao, t):
    aviao.mover(defaultdict(bool))
    aviao.y = 560 + math.sin(t / 500) * 40
    aviao.inclinacao = math.cos(t / 500) * 12
    aviao.x = 1080


# mostra uma tela com informações e espera o jogador apertar algo para voltar
def tela_info(titulo, linhas):
    offset = 0
    while True:
        for e in pygame.event.get():
            if e.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            if e.type == pygame.KEYDOWN and e.key == pygame.K_n:
                audio.alternar_mudo()
            elif e.type in (pygame.KEYDOWN, pygame.MOUSEBUTTONDOWN, pygame.JOYBUTTONDOWN):
                audio.tocar("mover")
                return

        offset += 1
        fundo(offset, None)
        texto_central(tela, titulo, 100, fonte_secao)

        # organiza as informações em linhas, mantendo um espaço entre elas
        for i, linha in enumerate(linhas):
            texto_central(tela, linha, 270 + i * 60, fonte_texto, TEXTO)

        texto_central(tela, "Aperte qualquer tecla para voltar", 680, fonte_pequena)

        pygame.display.flip()
        clock.tick(FPS)


# carrega e mostra as três melhores pontuações
def tela_recordes():
    pontuacoes = recorde_manager.carregar_pontuacoes()
    linhas = [f"{i + 1}º: {pontuacoes[i]} pontos" for i in range(3)]
    tela_info("RECORDES", linhas)


# mostra as instruções de como jogar
def tela_controles():
    tela_info("CONTROLES", LINHAS_CONTROLES)


def executar():
    # prepara o menu e deixa o primeiro botão selecionado
    selecionado = 0
    offset = 0
    aviao = novo_aviao_decorativo()
    ultimo_joy = 0
    botoes = rects_botoes()

    # executa a opção escolhida pelo jogador
    def escolher(indice):
        nonlocal aviao
        opcao = OPCOES[indice]
        audio.tocar("ok")

        if opcao == "Jogar":
            flappy.main()
            aviao = novo_aviao_decorativo()

        elif opcao == "Recordes":
            tela_recordes()

        elif opcao == "Controles":
            tela_controles()

        elif opcao == "Sair":
            pygame.quit()
            sys.exit()

    while True:
        agora = pygame.time.get_ticks()

        # verifica os comandos do teclado, mouse e joystick
        for e in pygame.event.get():
            if e.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            if e.type == pygame.KEYDOWN:
                if e.key in (pygame.K_s, pygame.K_DOWN):
                    selecionado = (selecionado + 1) % len(OPCOES)
                    audio.tocar("mover")

                elif e.key in (pygame.K_w, pygame.K_UP):
                    selecionado = (selecionado - 1) % len(OPCOES)
                    audio.tocar("mover")

                elif e.key == pygame.K_n:
                    audio.alternar_mudo()

                elif e.key in (pygame.K_RETURN, pygame.K_KP_ENTER, pygame.K_SPACE):
                    escolher(selecionado)

                elif e.key == pygame.K_ESCAPE:
                    pygame.quit()
                    sys.exit()

            # destaca o botão quando o mouse passa por cima dele
            if e.type == pygame.MOUSEMOTION:
                for i, r in enumerate(botoes):
                    if r.collidepoint(e.pos):
                        if selecionado != i:
                            audio.tocar("mover")
                        selecionado = i

            # abre a opção clicada com o mouse
            if e.type == pygame.MOUSEBUTTONDOWN and e.button == 1:
                for i, r in enumerate(botoes):
                    if r.collidepoint(e.pos):
                        selecionado = i
                        escolher(i)

            # confirma a opção selecionada usando o botão do joystick
            if e.type == pygame.JOYBUTTONDOWN and e.button == 0:
                escolher(selecionado)

        # permite navegar pelo menu usando o analógico do joystick
        if joystick is not None and agora - ultimo_joy > 250:
            eixo = joystick.get_axis(1)

            if eixo > 0.6:
                selecionado = (selecionado + 1) % len(OPCOES)
                ultimo_joy = agora
                audio.tocar("mover")

            elif eixo < -0.6:
                selecionado = (selecionado - 1) % len(OPCOES)
                ultimo_joy = agora
                audio.tocar("mover")

        # atualiza o cenário e a animação do avião a cada quadro
        offset += 1
        animar_aviao(aviao, agora)
        fundo(offset, aviao)

        # mostra o título, as instruções e o estado atual do som
        texto_central(tela, "Flappy Plane", 90, fonte_titulo)
        texto_central(tela, "W / S ou setas para escolher  •  ENTER para confirmar", 230, fonte_pequena)

        texto_central(
            tela,
            "Som: desligado (N para ligar)" if audio.esta_mudo() else "Som: ligado (N para desligar)",
            ALTURA - 50,
            fonte_pequena
        )

        # desenha todas as opções e destaca a que está selecionada
        for r, rotulo, sel in zip(botoes, OPCOES, range(len(OPCOES))):
            desenhar_botao(r, rotulo, sel == selecionado)

        pygame.display.flip()
        clock.tick(FPS)


if __name__ == "__main__":
    executar()