import pygame
from pathlib import Path

PASTA = Path(__file__).parent.parent / "imagens" / "nuvem_pixel"
NOMES = ("base_esq", "base_meio", "base_dir", "corpo_esq", "corpo_meio", "corpo_dir")

_pecas = {}


def _carregar_pecas():
    """Carrega os 6 pedaços uma vez só (precisa da janela já criada)."""
    if not _pecas:
        for nome in NOMES:
            with (PASTA / f"{nome}.png").open("rb") as arquivo:
                _pecas[nome] = pygame.image.load(arquivo).convert_alpha()
    return _pecas


def largura_minima():
    p = _carregar_pecas()
    return p["base_esq"].get_width() + p["base_dir"].get_width()


def montar_nuvem(largura, altura):
    """
    Monta uma nuvem com exatamente largura x altura, repetindo os pedaços
    do meio em vez de esticar a imagem. A parte fofinha fica embaixo
    (virada pro buraco) e o corpo sobe até o teto.
    """
    p = _carregar_pecas()
    esq_w = p["base_esq"].get_width()
    dir_w = p["base_dir"].get_width()
    base_h = p["base_meio"].get_height()
    corpo_h = p["corpo_meio"].get_height()

    largura = max(largura, esq_w + dir_w)
    altura = max(altura, base_h)
    surf = pygame.Surface((largura, altura), pygame.SRCALPHA)

    x_fim_meio = largura - dir_w            # onde termina a parte que repete

    def linha(y, esq, meio, dir_, h):
        surf.blit(p[esq], (0, y), (0, 0, esq_w, h))
        surf.blit(p[dir_], (x_fim_meio, y), (0, 0, dir_w, h))
        x = esq_w
        while x < x_fim_meio:
            w = min(p[meio].get_width(), x_fim_meio - x)
            surf.blit(p[meio], (x, y), (0, 0, w, h))
            x += w

    y_base = altura - base_h
    linha(y_base, "base_esq", "base_meio", "base_dir", base_h)

    y = y_base                              # corpo: de baixo pra cima até o teto
    while y > 0:
        h = min(corpo_h, y)
        y -= h
        # se o último pedaço for cortado, mostra a parte de baixo dele
        linha_y = y
        surf.blit(p["corpo_esq"], (0, linha_y), (0, corpo_h - h, esq_w, h))
        surf.blit(p["corpo_dir"], (x_fim_meio, linha_y), (0, corpo_h - h, dir_w, h))
        x = esq_w
        while x < x_fim_meio:
            w = min(p["corpo_meio"].get_width(), x_fim_meio - x)
            surf.blit(p["corpo_meio"], (x, linha_y), (0, corpo_h - h, w, h))
            x += w

    return surf
