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


# prepara a tela, o relógio e as fontes usadas durante o jogo
tela = pygame.display.set_mode((LARGURA, ALTURA))
pygame.display.set_caption("Flappy Plane")
clock = pygame.time.Clock()
fonte = pygame.font.SysFont("arial", 36, bold=True)
recorde_manager = RecordeManager()

# define de quanto em quanto tempo aparece um novo cano
INTERVALO_CANOS = 1500  # ms

# fontes usadas na tela que aparece quando o jogo termina
fonte_gigante = pygame.font.SysFont("arial", 110, bold=True)
fonte_titulo_fim = pygame.font.SysFont("arial", 72, bold=True)
fonte_botao = pygame.font.SysFont("arial", 34, bold=True)

# opções disponíveis depois que o jogador perde
OPCOES_FIM = ["Jogar de novo", "Menu"]

# define o tamanho do painel e a posição dos botões da tela final
PAINEL = pygame.Rect(LARGURA // 2 - 340, 70, 680, 660)
BOTOES_FIM = [
    pygame.Rect(LARGURA // 2 - 150, 530 + i * 90, 300, 66)
    for i in range(2)
]


# escreve um texto na tela usando a posição, a fonte e a cor escolhidas
def texto(msg, centro, f, cor=BRANCO):
    s = f.render(msg, True, cor)
    tela.blit(s, s.get_rect(center=centro))


# mostra os pontos, o recorde e as opções para continuar ou sair do jogo
def desenhar_tela_fim(pontos, pontuacoes, novo_recorde, selecionado, agora):
    pygame.draw.rect(tela, BRANCO, PAINEL, border_radius=28)
    faixa = pygame.Rect(PAINEL.x, PAINEL.y, PAINEL.width, 120)
    pygame.draw.rect(tela, VERMELHO, faixa, border_top_left_radius=28, border_top_right_radius=28)
    texto("FIM DE JOGO", faixa.center, fonte_titulo_fim)

    cx = PAINEL.centerx
    texto("PONTOS", (cx, 205), fonte_pequena, AZUL_ESCURO)
    texto(str(pontos), (cx, 280), fonte_gigante, VERMELHO)

    # mostra uma mensagem diferente caso o jogador tenha batido o recorde
    if novo_recorde:
        texto("NOVO RECORDE!", (cx, 370), fonte_botao, OURO)
    else:
        texto(f"Recorde: {pontuacoes[0]}", (cx, 370), fonte_pequena, AZUL_ESCURO)

    # exibe as três melhores pontuações
    for i in range(3):
        texto(f"{i + 1}. {pontuacoes[i]} pontos", (cx, 425 + i * 36), fonte_pequena, AZUL_ESCURO)

    # desenha os botões e destaca aquele que está selecionado
    for i, (r, rotulo) in enumerate(zip(BOTOES_FIM, OPCOES_FIM)):
        sel = i == selecionado
        pygame.draw.rect(tela, VERMELHO if sel else (235, 238, 245), r, border_radius=18)
        texto(rotulo, r.center, fonte_botao, BRANCO if sel else AZUL_ESCURO)


def main():
    # começa uma nova partida com o avião e sem nenhum cano na tela
    aviao = Aviao()
    canos = []
    pontos = 0
    estado = "jogando"
    ultimo_cano = pygame.time.get_ticks()
    offset = 0

    # carrega as pontuações salvas e prepara as opções da tela final
    pontuacoes = recorde_manager.carregar_pontuacoes()
    novo_recorde = False
    selecionado = 0

    audio.musica("jogo")

    while True:
        agora = pygame.time.get_ticks()
        acao = None  # 0 = jogar de novo, 1 = menu

        # verifica se o jogador apertou alguma tecla ou botão
        for e in pygame.event.get():
            if e.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            if e.type == pygame.KEYDOWN:
                if e.key == pygame.K_n:
                    audio.alternar_mudo()

                # ESC ou M levam de volta ao menu principal
                if e.key in (pygame.K_ESCAPE, pygame.K_m):
                    audio.parar_musica()
                    return

                # na tela final, permite navegar pelas opções usando o teclado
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

            # permite escolher uma opção passando o mouse ou clicando nela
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

                # o botão do joystick também confirma a opção selecionada
                if e.type == pygame.JOYBUTTONDOWN and e.button == 0:
                    acao = selecionado

        # volta para o menu caso essa opção tenha sido escolhida
        if acao == 1:
            return

        # reinicia a partida quando o jogador escolhe jogar novamente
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
            # atualiza o movimento do avião de acordo com os controles usados
            aviao.mover(teclas, joystick)

            # cria um novo cano quando chega a hora
            if agora - ultimo_cano > INTERVALO_CANOS:
                canos.append(Cano())
                ultimo_cano = agora

            for cano in canos:
                cano.mover()

                # soma um ponto quando o avião consegue passar pelo cano
                if not cano.passou and cano.x + cano.largura_cano < aviao.x:
                    cano.passou = True
                    pontos += 1
                    audio.tocar("ponto")

                # verifica se o avião bateu em alguma parte do cano
                for r in cano.rects():
                    if estado == "jogando" and aviao.rect().colliderect(r):
                        estado = "fim"
                        novo_recorde = pontos > pontuacoes[0]

                        # para a música, toca os sons da colisão e salva a pontuação
                        audio.parar_musica()
                        audio.tocar("bater")
                        audio.tocar("fim")
                        recorde_manager.atualizar(pontos)

            # remove os canos que já saíram da tela para não acumular objetos
            canos = [cano for cano in canos if cano.x > -cano.largura_cano - 10]

        # desenha o cenário e os objetos da partida
        tela.fill(CEU)
        desenhar_nuvens(tela, offset)

        for cano in canos:
            cano.desenhar(tela)

        aviao.desenhar(tela)

        # mostra a pontuação durante a partida ou o resultado quando ela termina
        if estado == "jogando":
            texto_central(tela, str(pontos), 30, fonte)
        elif estado == "fim":
            desenhar_tela_fim(pontos, pontuacoes, novo_recorde, selecionado, agora)

        # atualiza a tela e mantém o jogo na velocidade definida
        pygame.display.flip()
        clock.tick(FPS)