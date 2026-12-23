import pygame

w=0
s=0
a=0
d=0
Horizontal=a+d
vertical=w+s


def update():
    global w, s, a, d, Horizontal, vertical

    keys = pygame.key.get_pressed()
    w = -1 if keys[pygame.K_w] else 0
    s = 1 if keys[pygame.K_s] else 0
    a = -1 if keys[pygame.K_a] else 0
    d = 1 if keys[pygame.K_d] else 0
    Horizontal = a + d
    vertical = w + s


def get_movement():
    return Horizontal, vertical