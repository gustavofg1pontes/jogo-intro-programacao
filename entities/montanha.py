import pygame
from pathlib import Path

PASTA = Path(__file__).parent.parent / "imagens" / "montanha"
NOMES = ("topo_esq", "topo_meio", "topo_dir", "corpo_esq", "corpo_meio", "corpo_dir")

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
    return p["topo_esq"].get_width() + p["topo_dir"].get_width()


def montar_montanha(largura, altura):
    """
    Monta uma montanha com exatamente largura x altura, repetindo os pedaços
    do meio em vez de esticar a imagem. Assim o desenho nunca fica
    achatado nem esticado.
    """
    p = _carregar_pecas()
    esq_w = p["topo_esq"].get_width()
    dir_w = p["topo_dir"].get_width()
    topo_h = p["topo_meio"].get_height()
    corpo_h = p["corpo_meio"].get_height()

    largura = max(largura, esq_w + dir_w)
    altura = max(altura, topo_h)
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

    linha(0, "topo_esq", "topo_meio", "topo_dir", topo_h)

    y = topo_h
    while y < altura:
        h = min(corpo_h, altura - y)
        linha(y, "corpo_esq", "corpo_meio", "corpo_dir", h)
        y += h

    return surf
