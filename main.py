import pygame
from sys import exit
import Configurations
pygame.init()
import Input
WIDTH=800
HEIGHT=600
screen=pygame.display.set_mode((WIDTH,HEIGHT))

speed=4
player=Configurations.Game_Object(Configurations.Object_types.Surface,(30,30),"orange",(WIDTH/2,HEIGHT/2))

grass_size_buffer=100
grass_color="green"
grass_surface=pygame.surface.Surface((WIDTH+grass_size_buffer,HEIGHT+grass_size_buffer))
grass_surface.fill(grass_color)
vector=(0,0)

Clock=pygame.time.Clock()
while True:
    for event in pygame.event.get():
        if event.type==pygame.QUIT:
            
            pygame.quit()
            exit()

    Input.update()
    screen.fill("black")
    vector=Input.get_movement()
    player.Move_object(vector,speed)
    screen.blit(player.surface,player.rect)

    
    pygame.display.update()
    Clock.tick(80)