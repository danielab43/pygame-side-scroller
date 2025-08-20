import pygame

class spritesheet():
    def __init__(self, sheetname):
        self.sheet=pygame.image.load(sheetname)

    #Loads a specfic sprite from a sprite sheet
    def single_sprite(self, dimension, colourkey=None):
        #Dimensions would be (start x of sprite,start y of sprite, size in x, size in y)
        rect=pygame.Rect(dimension)
        image=pygame.Surface(rect.size).convert()
        image.blit(self.sheet, (0,0), rect)
        if colourkey is not None:
            if colourkey == -1:
                colourkey=image.get_at((0,0))
            image.set_colorkey(colourkey, pygame.RLEACCEL)    
        return image
    
    #Uses the previous method but loops through different dimensions to return a list of sprites
    def multiple_sprite(self, dimensions, colourkey = None):
        return [self.single_sprite(rect, colourkey) 
        for rect in dimensions]
    
    def sprite_strip(self, dimension, sprite_count, colourkey=None):
        strip_coords= [(dimension[0]+dimension[2]*count,dimension[1],dimension[2],dimension[3])
        for count in range(sprite_count)]
        
        return self.multiple_sprite(strip_coords, colourkey)
