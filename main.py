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
rock=Configurations.Game_Object(Configurations.Object_types.Surface,(20,20),"grey",(300,100))
grass=Configurations.Game_Object(Configurations.Object_types.Surface,(WIDTH+grass_size_buffer,HEIGHT+grass_size_buffer),(0, 145, 31),(WIDTH/2,HEIGHT/2))
Game_Objects=[grass,rock]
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
    player.Move_object(vector,speed,Configurations.Mvt_types.Fixed_To_Center,Game_Objects)
    screen.blit(grass.surface,grass.rect)
    screen.blit(player.surface,player.rect)
    screen.blit(rock.surface,rock.rect)
    
    pygame.display.update()
    Clock.tick(80)