import pygame
from pathlib import Path

PASTA = Path(__file__).parent.parent / "imagens" / "nuvem_pixel"
NOMES = ("base_esq", "base_meio", "base_dir", "corpo_esq", "corpo_meio", "corpo_dir")

_pecas = {}


def _carregar_pecas():
    
    if not _pecas:
        for nome in NOMES:
            with (PASTA / f"{nome}.png").open("rb") as arquivo:
                _pecas[nome] = pygame.image.load(arquivo).convert_alpha()
    return _pecas


def largura_minima():
    p = _carregar_pecas()
    return p["base_esq"].get_width() + p["base_dir"].get_width()


def montar_nuvem(largura, altura):
    
    p = _carregar_pecas()
    esq_w = p["base_esq"].get_width()         #pega as dimensoes das imagens
    dir_w = p["base_dir"].get_width() 
    base_h = p["base_meio"].get_height()
    corpo_h = p["corpo_meio"].get_height()

    largura = max(largura, esq_w + dir_w)
    altura = max(altura, base_h)
    surf = pygame.Surface((largura, altura), pygame.SRCALPHA)

    x_fim_meio = largura - dir_w            # onde termina a parte que repete

    def linha(y, esq, meio, dir_, h):
        surf.blit(p[esq], (0, y), (0, 0, esq_w, h))            #desenha a parte esquerda da montanha
        surf.blit(p[dir_], (x_fim_meio, y), (0, 0, dir_w, h))  #desenha a parte direita da montanha
        x = esq_w
        while x < x_fim_meio:
            w = min(p[meio].get_width(), x_fim_meio - x)
            surf.blit(p[meio], (x, y), (0, 0, w, h))            #desenha o meio
            x += w

    y_base = altura - base_h
    linha(y_base, "base_esq", "base_meio", "base_dir", base_h)       #cria uma linha de imagem com a 
                                                                      # esquerda, meio e direita da montanha
    y = y_base                              
    while y > 0:
        h = min(corpo_h, y)
        y -= h
        linha(y, "corpo_esq", "corpo_meio", "corpo_dir", h)        #repete a linha até o final da tela
        y += h
        

    return surf
