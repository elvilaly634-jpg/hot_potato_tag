from enum import Enum
import pygame

class Object_types(Enum):
    Image="Image"
    Surface="Surface"

class Game_Object:
    rect=None
    sprite=None
    surface=None
    Object_type=None
    Object_size=None
    Object_color=None
    def __init__(self,Object_type:Object_types,Object_size:tuple,Object_color,Position:tuple):
        self.Object_type=Object_type
        if Object_type==Object_types.Surface:
            self.surface=pygame.surface.Surface(Object_size)
            self.Object_size=Object_size
            self.surface.fill(Object_color)
            self.Object_color=Object_color
            self.rect=self.surface.get_rect(center=Position)

        

    def Move_object(self,movment_vector:tuple,speed):
        self.rect.x,self.rect.y=(self.rect.x+movment_vector[0]*speed,self.rect.y+movment_vector[1]*speed)
        