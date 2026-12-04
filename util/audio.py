import os

import pygame

PASTA = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "sons")

VOLUME_MUSICA = 0.2
VOLUME_EFEITOS = 0.1

mudo = False
efeitos = {}

def achar(nome):
    for ext in (".wav", ".ogg", ".mp3"):
        caminho = os.path.join(PASTA, nome + ext)
        if os.path.exists(caminho):
            return caminho
    return None


def iniciar():
    if not pygame.mixer.get_init():
        pygame.mixer.init()
    pygame.mixer.set_num_channels(16)
    for nome in ("bater", "fim", "mover", "ok"):
        caminho = achar(nome)
        if caminho:
            efeitos[nome] = pygame.mixer.Sound(caminho)
            efeitos[nome].set_volume(VOLUME_EFEITOS)


def esta_mudo():
    return mudo


def tocar(nome):
    if mudo or nome not in efeitos:
        return
    efeitos[nome].play()


def musica(nome):
    caminho = achar("musica_" + nome)
    if not caminho:
        return
    
    pygame.mixer.music.load(caminho)
    pygame.mixer.music.set_volume(0.0 if mudo else VOLUME_MUSICA)
    pygame.mixer.music.play(-1, fade_ms=400)


def parar_musica():
    pygame.mixer.music.stop()


def alternar_mudo():
    global mudo
    mudo = not mudo
    
    if mudo:
        pygame.mixer.music.set_volume(0.0)
        pygame.mixer.stop()
    else:
        pygame.mixer.music.set_volume(VOLUME_MUSICA)
    return mudo
