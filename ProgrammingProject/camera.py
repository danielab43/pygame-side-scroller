import pygame
from settings import screen_width,screen_height
from abc import ABC, abstractmethod
vec = pygame.math.Vector2

class camera():
    def __init__(self, player):
        #Import player
        self.player = player
        #Create variables for storing the offset, Float will be updated and the int offset will be derived from the float
        self.offset = vec(0, 0)
        self.offset_float = vec(0, 0)
        #Import dimensions of screen
        self.screen_width, self.screen_height = screen_width, screen_height
        #Finds a constant value which will make sure the player is centre of the screen width, 
        #Same thing is done with the screen height but it is made sure that the level of the ground is acounted for
        self.CONST = vec(-self.screen_width / 2 + player.hitbox.w / 2, (-self.screen_height / 2 + self.player.hitbox.h /2)-self.player.ground_y)

    #Camera will feature 3 different methods of scrolling
    def set_method(self, method):
        self.method=method
    
    #Method to intiate the scrolling
    def scroll(self):
        self.method.scroll()

#Abstract parent class for the 3 methods of camera scrolling
class CamScroll(ABC):
    def __init__(self, camera, player):
        self.camera=camera
        self.player=player

    #Ensures that a scroll method is included
    @abstractmethod
    def scroll(self):
        pass

#First camera scrolling method, this will follow the player 
class Follow(CamScroll):
    def __init__(self, camera, player):
        #Inherit the attributes from the parent class
        CamScroll.__init__(self, camera, player)
    
    def scroll(self):
        #Find the camera offset for the x axis
        self.camera.offset_float.x += (self.player.hitbox.x - self.camera.offset_float.x + self.camera.CONST.x)
        #Find the camera offset for the y axis
        self.camera.offset_float.y += (self.player.hitbox.y - self.camera.offset_float.y + self.camera.CONST.y)
        #Int camera offset is derived from the float version
        self.camera.offset.x, self.camera.offset.y =int(self.camera.offset_float.x),int(self.camera.offset_float.y)

#Second camera method will follow the player but the camera won't move past a left and right border
class Border(CamScroll):
    def __init__(self, camera, player):
        #Inherit the attributes from the parent class
        CamScroll.__init__(self, camera, player)
    
    def scroll(self):
        #Find the camera offset for the x axis
        self.camera.offset_float.x += (self.player.hitbox.x - self.camera.offset_float.x + self.camera.CONST.x)
        #Find the camera offset for the y axis
        self.camera.offset_float.y += (self.player.hitbox.y - self.camera.offset_float.y + self.camera.CONST.y)
        #Int camera offset is derived from the float version
        self.camera.offset.x, self.camera.offset.y =int(self.camera.offset_float.x),int(self.camera.offset_float.y)
        #Makes it so the camera offset is constrained to the left and right border, nothing will be dispalyed to the screen past these values
        self.camera.offset.x = max(self.player.left_border, self.camera.offset.x)
        self.camera.offset.x = min(self.camera.offset.x, self.player.right_border - self.camera.screen_width)

#Third camera method will move independent to the player, the offset values will just be set at constants depending on the level used in
class Auto(CamScroll):
    def __init__(self, camera, player):
        #Inherit the attributes from the parent class
        CamScroll.__init__(self, camera, player)
    
    def scroll(self):
        self.camera.offset.x +=1