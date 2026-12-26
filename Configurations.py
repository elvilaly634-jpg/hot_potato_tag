from __future__ import annotations
from enum import Enum
import pygame

class Object_types(Enum):
    Image="Image",
    Surface="Surface"
class Mvt_types(Enum):
    Fixed_To_Center="centered",
    Free="free"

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

        

    def Move_object(self,movment_vector:tuple,speed,movement_type:Mvt_types=None,Objects:list[Game_Object]=None):
        if movement_type==Mvt_types.Free or movement_type==None:
            self.rect.x,self.rect.y=(self.rect.x+movment_vector[0]*speed,self.rect.y+movment_vector[1]*speed)
        else:
            if Objects==None:raise KeyError("Ojects to move not given")
            else:
                for Object in Objects:
                    Object.rect.x,Object.rect.y=(Object.rect.x-movment_vector[0]*speed,Object.rect.y-movment_vector[1]*speed)
        