import pygame

pygame.joystick.init()

joystick = None

if pygame.joystick.get_count() > 0:
    joystick = pygame.joystick.Joystick(0)
    print("Joystick conectado:", joystick.get_name())
else:
    print("Nenhum joystick encontrado")