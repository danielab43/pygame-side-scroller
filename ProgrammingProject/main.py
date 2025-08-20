
import pygame
from pygame import *
from settings import *
from spritesheet import spritesheet
from sys import exit
from camera import *


#Player Sprite- 50x37 Px
#Tiles are 16x16px
#Classes
#Player class
class player(pygame.sprite.Sprite):
    def __init__(self, pos):
        #Player Sprites
        #Player Sprite Sheet
        self.ss = spritesheet(current_directory+"\player_ss2.png") #The sprite sheet for all the player frames
        #Player Idle Frames
        self.idle_1=self.ss.sprite_strip((0,0,20,30), 4, colourkey=(0, 0, 0)) #Idle frame cycle
        self.idle=[]
        for idle in self.idle_1:
            self.idle.append(pygame.transform.scale(idle, (60,90)))
        #Player Running Frames
        self.running_1=self.ss.sprite_strip((160,0,20,30), 6, colourkey=(0, 0, 0)) #Running frame cycle
        self.running=[]
        for running in self.running_1:
            self.running.append(pygame.transform.scale(running, (60,90)))
        #Player Jumping Frames
        self.jumping_1=self.ss.sprite_strip((40,30,20,30), 6, colourkey=(0, 0, 0)) #Jumping frame cycle
        self.jumping=[]
        for jumping in self.jumping_1:
            self.jumping.append(pygame.transform.scale(jumping, (60,90)))
        #Player Falling Frames
        self.falling_1=self.ss.sprite_strip((280,0,20,30), 2, colourkey=(0, 0, 0)) #Falling frame cycle
        self.falling=[]
        for falling in self.falling_1:
            self.falling.append(pygame.transform.scale(falling, (60,90)))
        #Player Crocuhing Frames
        self.crouching_1=self.ss.sprite_strip((80,8,20,21), 4, colourkey=(0, 0, 0)) #Falling frame cycle
        self.crouching=[]
        for crouch in self.crouching_1:
            self.crouching.append(pygame.transform.scale(crouch, (60,63)))

        #Animation Variables
        #Dictionary for storing all the states and the list of frames associated with them
        self.animations={'idle':self.idle,'running':self.running,'walking':self.running,'jumping':self.jumping,'falling':self.falling,'crouching':self.crouching}
        #A tracker for the current frame the animation is currently on
        self.current_frame=0
        #A variable for controling how fast the animation should play
        self.animation_speed=1/8
        #a variable tracking the current state the player should be animated on
        self.state="idle"
        #a variable tracking the previous state the player should be animated on
        self.prevstate="idle"
        #Player Variables
        #A variable, which is a pygame rect to track the posistion of the player
        self.hitbox=self.animations['idle'][self.current_frame].get_rect(topleft= (pos))
        #2D vector tracking if the player is moving along the x axis and the y axis
        self.movement= pygame.math.Vector2(0,0)
        #A variable tracking how fast the player moves along the x axis
        self.speed=4
        #A variable tracking if the player is facing left
        self.direction_l=False 
        #A variable tracking if the player is crouching
        self.crouching_state=False
        #Jump Variables
        #A variable tracking if the player is on the ground
        self.onground=False
        self.onceiling=False
        #A variable tracking if the player is collding with a wall
        self.onwall=False
        #A variable controling how fast the player falls
        self.gravity=0.8
        #A variable tracking how far the player moves along the y axis
        self.jump_height= -18
        #Lives
        savedata=open(current_directory+"\savedata.txt")
        for pos, line in enumerate(savedata):
            if pos ==3:
                if line =="easy":
                    self.lives=3
                elif line =="medium":
                    self.lives=2
                elif line =="hard":
                    self.lives=1
        self.finish=False
        #Camera variables
        self.ground_y=332
        self.left_border=64
        self.right_border=7808
    
    #Method which will find out useing the information of the player what state the player is in
    def get_state(self):
        #If the y movement is negative then the player will be moving closer to 0 and therefore jumping
        if self.movement.y < 0:
            self.state="jumping"
            self.animation_speed=1/4
        #If the y movement is greater than 1 then gravity is being applied so they are falling
        elif self.movement.y > 1:
            self.state="falling"
            self.animation_speed=1/4
        else: #If the x movement is not 0 then the player is moving and currently that means they are running
            #If x movement is more than 0 the player is facing right
            if self.movement.x >0:
                self.direction_l=False
                if self.movement.x * self.speed>=8:
                    if self.crouching_state:
                        self.state="crouching"
                        self.animation_speed=1/8
                    else:
                        self.state="running"
                        self.animation_speed=1/4
                else:
                    if self.crouching_state:
                        self.state="crouching"
                    else:
                        self.state="walking"
                    self.animation_speed=1/8
            #If x movement is more than 0 the player is facing left
            elif self.movement.x<0:
                self.direction_l=True
                if self.movement.x * self.speed<=-8:
                    if self.crouching_state:
                        self.state="crouching"
                        self.animation_speed=1/8
                    else:
                        self.state="running"
                        self.animation_speed=1/4
                else:
                    if self.crouching_state:
                        self.state="crouching"
                    else:
                        self.state="walking"
                    self.animation_speed=1/8
            else:
                #If all other cases aren't true then the player is doing nothing which means they are idle
                if self.crouching_state:
                    self.state="crouching"
                else:
                    self.state="idle"
                self.animation_speed=1/8
        #This statgement will check if the player is changed state, if the case is true then the player should start at the first frame
        if self.state != self.prevstate:
            self.current_frame=0
        self.prevstate=self.state
        
    #Method which will blit the correct frame of the player onto the screen, called with each run through of the main loop to give the illlusion of motion to the player
    def player_animation(self, camera):
        #Get state method used to find which animation frames will be ran through, then these are associated to the frames and fram variable
        self.get_state()
        frames=self.animations[self.state]
        frame=frames[int(self.current_frame)]
        
        #Checks what direction the player is facing, flipping the sprite image dependent on direction
        if self.direction_l==False:
            screen.blit(frame, (self.hitbox.x-camera.offset.x, self.hitbox.y-camera.offset.y))
        elif self.direction_l==True:
            screen.blit(pygame.transform.flip(frame, True, False), (self.hitbox.x-camera.offset.x, self.hitbox.y-camera.offset.y))
            
        #After each, to ensure the frames are looped through
        self.current_frame+= self.animation_speed
        if self.current_frame >=len(frames):
            self.current_frame=0
    
    #A method which will constant increase the player along the y axis so the player doesn't float, and so the player falls when they jump
    def apply_gravity(self):
        self.movement.y += self.gravity
        self.hitbox.y += self.movement.y
    
    def speed_increment(self):
        if self.crouching_state:
            self.max_speed=3
        else:
            self.max_speed=8
        if self.movement.y <=0.8 and self.movement.y >=0.8:
            self.speed +=0.4
        if self.speed >= self.max_speed:
            self.speed=self.max_speed

    #A method handling update the movement vector of the player depending on if certain inputs are true
    def update(self, left, right, jump, crouch, dt):
        if not(jump) and crouch:
            self.hitbox=self.animations['crouching'][0].get_rect(topleft=self.hitbox.topleft)
            self.crouching_state=True
            
        else:
            self.hitbox=self.animations['idle'][0].get_rect(topleft=self.hitbox.topleft)
            self.crouching_state=False
        if not(crouch) and not(self.onceiling):
            if jump and (self.onground):
                self.movement.y = self.jump_height
        if left:
            self.movement.x = -1       
        elif right:
            self.movement.x = 1
        else:
            self.speed=4
            self.movement.x=0
        self.speed_increment()

class sprite(pygame.sprite.Sprite):
    def __init__(self,pos,size):
        super().__init__()
        self.hazard=False
        self.endlevel=False
        self.image= pygame.Surface((size, size))
        self.image.fill((65, 33, 52))
        self.rect = self.image.get_rect(topleft = pos)
        
    def blit(self, screen, camera):
        screen.blit(self.image,(self.rect.x-camera.offset.x, self.rect.y-camera.offset.y))

class sprite_top(sprite):
    def __init__(self,pos,size):
        sprite.__init__(self,pos,size)
        self.image=sprite_top_image
        self.rect = self.image.get_rect(topleft = pos)

class sprite_bot(sprite):
    def __init__(self,pos,size):
        sprite.__init__(self,pos,size)
        self.image= sprite_bot_image
        self.rect = self.image.get_rect(topleft = pos)

class sprite_top_grass(sprite):
    def __init__(self,pos,size,num):
        sprite.__init__(self,pos,size)
        self.image=sprite_top_grass_image
        self.rect = self.image[0].get_rect(topleft = pos)
        self.num=num
    
    def blit(self, screen, camera):
        screen.blit(self.image[self.num],(self.rect.x-camera.offset.x, self.rect.y-camera.offset.y))

class sprite_wall(sprite):
    def __init__(self,pos,size,num):
        sprite.__init__(self,pos,size)
        self.image=sprite_wall_image
        self.rect = self.image[0].get_rect(topleft = pos)
        self.num=num
    
    def blit(self, screen, camera):
        screen.blit(self.image[self.num],(self.rect.x-camera.offset.x, self.rect.y-camera.offset.y))

class sprite_corner(sprite):
    def __init__(self,pos,size,num):
        sprite.__init__(self,pos,size)
        self.image=sprite_corner_image
        self.rect = self.image[0].get_rect(topleft = pos)
        self.num=num
    
    def blit(self, screen, camera):
        screen.blit(self.image[self.num],(self.rect.x-camera.offset.x, self.rect.y-camera.offset.y))

class sprite_bush(sprite):
    def __init__(self,pos,size,num):
        sprite.__init__(self,pos,size)
        self.image=sprite_bush_image
        self.rect = self.image[0].get_rect(topleft = pos)
        self.num=num
    
    def blit(self, screen, camera):
        screen.blit(self.image[self.num],(self.rect.x-camera.offset.x, self.rect.y-camera.offset.y))

class sprite_spike(sprite):
    def __init__(self,pos,size,num):
        sprite.__init__(self,pos,size)
        self.hazard=True
        self.image=sprite_spike_image
        self.rect = self.image[0].get_rect(topleft = pos)
        self.num=num
    
    def blit(self, screen, camera):
        screen.blit(self.image[self.num],(self.rect.x-camera.offset.x, self.rect.y-camera.offset.y))

class sprite_tree(sprite):
    def __init__(self,pos,size,num):
        sprite.__init__(self,pos,size)
        self.image=sprite_tree_image
        self.rect = self.image[0].get_rect(topleft = pos)
        self.num=num
    
    def blit(self, screen, camera):
        screen.blit(self.image[self.num],(self.rect.x-camera.offset.x, self.rect.y-camera.offset.y))

class sprite_endlevel(sprite):
    def __init__(self,pos,size,num):
        sprite.__init__(self,pos,size)
        self.endlevel=True
        self.image=sprite_endlevel_image
        self.rect = self.image[0].get_rect(topleft = pos)
        self.num=num
    
    def blit(self, screen, camera):
        screen.blit(self.image[self.num],(self.rect.x-camera.offset.x, self.rect.y-camera.offset.y))

class level():
    def __init__(self,level_data,surface):
        self.display_surface = surface
        self.setup_level(level_data)
        
    def setup_level(self, layout):
        self.player_sprite=player((0,0))
        self.tiles_collide= pygame.sprite.Group()
        self.tiles_blit=pygame.sprite.Group()
        for row_index,row in enumerate(layout):
            for column_index,column in enumerate(row):
                tile=None
                tile_blit=None
                air_values=["A","B","S","T","E","P"]
                if column == "X":
                    #Ground
                    if row_index > 0:
                        if layout[row_index-1][column_index] in air_values:
                            tile= sprite_top((tile_size*column_index,tile_size*row_index),tile_size)
                            tile_blit= sprite_top_grass((tile_size*column_index,(tile_size*row_index)-12),tile_size,1)
                    #Below
                    if row_index < len(layout)-1:
                        if layout[row_index+1][column_index] in air_values:
                            tile=sprite_bot((tile_size*column_index,tile_size*row_index),tile_size)
                    #Left Wall
                    if column_index > 0:
                        if row[column_index-1] in air_values:
                            tile= sprite_wall((tile_size*column_index,tile_size*row_index),tile_size,0)
                    #Right Wall
                    if column_index <len(row)-1:
                        if row[column_index+1] in air_values:
                            tile= sprite_wall((tile_size*column_index,tile_size*row_index),tile_size,1)
                    #Top left Corner
                    if row_index > 0:
                        if layout[row_index-1][column_index] in air_values:
                            if column_index > 0:
                                if row[column_index-1] in air_values:
                                    if layout[row_index-1][column_index-1] in air_values:
                                        tile =sprite_corner((tile_size*column_index,tile_size*row_index),tile_size,2)
                                        tile_blit= sprite_top_grass((tile_size*column_index,(tile_size*row_index)-12),tile_size,0)
                    #Top Right Corner
                    if row_index > 0:
                        if layout[row_index-1][column_index] in air_values:
                            if column_index <len(row)-1:
                                if row[column_index+1] in air_values:
                                    if layout[row_index-1][column_index+1] in air_values:
                                        tile =sprite_corner((tile_size*column_index,tile_size*row_index),tile_size,3)
                                        tile_blit= sprite_top_grass((tile_size*column_index,(tile_size*row_index)-12),tile_size,2)
                    #Bottom Right Corner
                    if column_index <len(row)-1:
                        if row[column_index+1] in air_values:
                            if row_index < len(layout)-1:
                                if layout[row_index+1][column_index] in air_values:
                                    if layout[row_index-1][column_index+1] in air_values:
                                        tile =sprite_corner((tile_size*column_index,tile_size*row_index),tile_size,5)
                    #Bottom Left Corner
                    if column_index > 0:
                        if row[column_index-1] in air_values:
                            if row_index < len(layout)-1:
                                if layout[row_index+1][column_index] in air_values:
                                    if layout[row_index-1][column_index-1] in air_values:
                                        tile =sprite_corner((tile_size*column_index,tile_size*row_index),tile_size,4)
                                        
                    #Bottom Right Corner-UnderGround
                    if row_index > 0:
                        if layout[row_index-1][column_index] =="X":
                            if column_index > 0:
                                if row[column_index-1] =="X":
                                    if layout[row_index-1][column_index-1] in air_values:
                                        tile =sprite_corner((tile_size*column_index,tile_size*row_index),tile_size,0)
                                        tile_blit= sprite_top_grass((tile_size*column_index,(tile_size*row_index)-12),tile_size,3)
                    #Bottom Left Corner-UnderGround
                    if row_index > 0:
                        if layout[row_index-1][column_index] =="X":
                            if column_index <len(row)-1:
                                if row[column_index+1] =="X":
                                    if layout[row_index-1][column_index+1] in air_values:
                                        tile =sprite_corner((tile_size*column_index,tile_size*row_index),tile_size,1)
                                        tile_blit= sprite_top_grass((tile_size*column_index,(tile_size*row_index)-12),tile_size,4)
                    if tile ==None:
                        tile= sprite((tile_size*column_index,tile_size*row_index),tile_size)
                    self.tiles_collide.add(tile)
                    if tile_blit !=None:
                        self.tiles_blit.add(tile_blit)
                if column =="B":
                    if column_index > 0:
                        if row[column_index-1] =="B":
                            if column_index <len(row)-1:
                                if row[column_index+1] =="B":
                                    tile_blit=sprite_bush(((tile_size*column_index)-64,tile_size*row_index),tile_size,0)
                                    self.tiles_blit.add(tile_blit)
                                    tile_blit=sprite_bush((tile_size*column_index,tile_size*row_index+1),tile_size,1)
                                    self.tiles_blit.add(tile_blit)
                                    tile_blit=sprite_bush(((tile_size*column_index)+64,tile_size*row_index),tile_size,2)
                                    self.tiles_blit.add(tile_blit)
                if column =="S":
                     #Right Wall
                    if column_index > 0:
                        if row[column_index-1] == "X":
                            tile= sprite_spike(((tile_size*column_index)-20,tile_size*row_index),tile_size, 1)
                    #Left Wall
                    if column_index <len(row)-1:
                        if row[column_index+1] =="X":
                            tile= sprite_spike(((tile_size*column_index)+20,tile_size*row_index),tile_size, 3)
                    #Above
                    if row_index > 0:
                        if layout[row_index-1][column_index] == "X":
                             tile= sprite_spike((tile_size*column_index,tile_size*row_index),tile_size, 2)
                    #Below
                    if row_index < len(layout)-1:
                        if layout[row_index+1][column_index] in "X":
                            tile= sprite_spike((tile_size*column_index,tile_size*row_index),tile_size, 0)
                    if tile != None:
                        self.tiles_collide.add(tile)
                if column =="E":
                    tile=sprite_endlevel(((tile_size*column_index),(tile_size*row_index)),tile_size,1)
                    self.tiles_collide.add(tile)
                    tile=sprite_endlevel(((tile_size*column_index),(tile_size*row_index)-64),tile_size,0)
                    self.tiles_collide.add(tile)
                if column =="T":
                    num=-1
                    for increment_r in range(0,7):
                        for increment_c in range(0,4):
                            num+=1
                            tile_blit= sprite_tree(((tile_size*column_index)+(64*increment_c),(tile_size*row_index)+(64*increment_r)),tile_size,num)
                            self.tiles_blit.add(tile_blit)
                if column == "P":
                    self.player_sprite.hitbox=self.player_sprite.animations['idle'][self.player_sprite.current_frame].get_rect(topleft= ((tile_size*column_index,tile_size*row_index)))
                    self.camera=camera(self.player_sprite)
                    self.follow = Follow(self.camera, self.player_sprite)
                    self.border = Border(self.camera, self.player_sprite)
                    self.auto = Auto(self.camera, self.player_sprite)
                    self.camera.set_method(self.border)

    def horizontal_movement_collision(self):
        player=self.player_sprite
        player.hitbox.x += player.movement.x *player.speed

        for sprite in self.tiles_collide:
            if sprite.rect.colliderect(player.hitbox):
                if player.movement.x < 0:
                    player.hitbox.left = sprite.rect.right
                    player.onwall=True
                    if sprite.endlevel ==True:
                        player.finish=True
                    if sprite.hazard == True:
                        player.lives += -1
                        player.movement.x=1
                        player.movement.y=-20
                    self.current_x= player.hitbox.left
                elif player.movement.x > 0:
                    player.hitbox.right = sprite.rect.left
                    player.onwall=True
                    if sprite.endlevel ==True:
                        player.finish=True
                    if sprite.hazard == True:
                        player.lives += -1
                        player.movement.x=-1
                        player.movement.y=-20
                    self.current_x= player.hitbox.right
        if player.onwall and (player.hitbox.left < self.current_x or player.movement.x >= 0):
            player.onwall = False
        if player.onwall and (player.hitbox.right > self.current_x or player.movement.x <= 0):
            player.onwall = False

    def vertical_movement_collision(self):
        player=self.player_sprite
        player.apply_gravity()

        for sprite in self.tiles_collide:
            if sprite.rect.colliderect(player.hitbox):
                if player.movement.y > 0:
                    player.hitbox.bottom = sprite.rect.top
                    player.movement.y=0
                    player.onground=True
                    if sprite.endlevel ==True:
                        player.finish=True
                    if sprite.hazard == True:
                        player.lives += -1
                        player.movement.y=-20
                elif player.movement.y < 0:
                    player.hitbox.top = sprite.rect.bottom
                    player.movement.y=0
                    player.onceiling=True
                    if sprite.endlevel ==True:
                        player.finish=True
                    if sprite.hazard == True:
                        player.lives += -1
                        player.movement.y=20
            if player.onground and player.movement.y <0 or player.movement.y >1:
                player.onground=False
            if player.onceiling and player.movement.y > 0.1:
                player.onceiling = False
        
    def run(self, paused):
        #Level Sprite
        for tile in self.tiles_collide:
            tile.blit(self.display_surface,self.camera)
        for tile in self.tiles_blit:
            tile.blit(self.display_surface, self.camera)

        #Player
        if not(paused):
            self.vertical_movement_collision()
            self.horizontal_movement_collision()
            
            #Camera
            self.camera.scroll()
        self.player_sprite.player_animation(self.camera)
         
class scene():
    def __init__(self):
        pass

    def render(self, screen):
        raise NotImplementedError

    def update(self):
        raise NotImplementedError
    
    def handle_events(self, events):
        raise NotImplementedError

class playing(scene):
    def __init__(self, level_layout, index, savedata, pos):
        #Level
        self.savedata=savedata
        self.index=index
        self.level_layout= level_layout
        self.pos=pos
        self.level= level(self.level_layout, screen)
        #Player Inputs
        self.pressed=pygame.key.get_pressed()
        #Background
        self.bg_locations=["CloudsBack.png","CloudsFront.png","BGBack.png","BGFront.png"]
        self.bgs_1 = [pygame.image.load(current_directory+"\\Sprite Collection 1\\Background\\"+bg).convert_alpha() for bg in self.bg_locations]
        self.bgs=[]
        for back in self.bgs_1:
            self.bgs.append(pygame.transform.scale(back, (screen_width,screen_height)))
        
        #Pause Menu
        #Mouse
        self.mouse=pygame.mouse.get_pos()
        #MainMenu Sprite Sheet
        self.mainmenu_ss=spritesheet(current_directory+"\mainmenu_ss.png")
        #Paused Title
        self.pausedtitle = pygame.transform.scale((self.mainmenu_ss.single_sprite((963,240,294,75), colourkey=(0, 0, 0))), (294,75))
        self.pausesdtitle_rect = self.pausedtitle.get_rect(center=(screen_width/2, (screen_height/2)-175))
        #Pause Box
        self.pausebox = pygame.transform.scale((self.mainmenu_ss.single_sprite((1300,5,559,275), colourkey=(0, 0, 0))), (559,275))
        self.pausesbox_rect = self.pausebox.get_rect(center=(screen_width/2, screen_height/2))
        #Back Button
        self.back = pygame.transform.scale((self.mainmenu_ss.single_sprite((663,164,294,75), colourkey=(0, 0, 0))), (294,75))
        self.back_hover = pygame.transform.scale((self.mainmenu_ss.single_sprite((663,240,294,75), colourkey=(0, 0, 0))), (294,75))
        self.back_rect = self.back.get_rect(center=(screen_width/2, (screen_height/2)+50))
        #Resume Button
        self.resume = pygame.transform.scale((self.mainmenu_ss.single_sprite((367,164,294,75), colourkey=(0, 0, 0))), (294,75))
        self.resume_hover = pygame.transform.scale((self.mainmenu_ss.single_sprite((367,240,294,75), colourkey=(0, 0, 0))), (294,75))
        self.resume_rect = self.resume.get_rect(center=(screen_width/2, (screen_height/2)-50))
        #Game State True=Paused False= Playing
        self.paused=False
        #Button State 0-Back 1-Resume
        self.buttons_state=[False,False]
        #Hearts
        self.heart = pygame.transform.scale((self.mainmenu_ss.single_sprite((0,240,56,56), colourkey=(0, 0, 0))), (56,56))
        self.heart_rect = self.heart.get_rect(topleft=(0, 0))
  
    def render(self, screen):
        #Background displaying
        screen.fill((0,0,0))
        [screen.blit(bg_b, (0,0)) for bg_b in self.bgs]

        self.level.run(self.paused)
        for ammount in range(0,self.level.player_sprite.lives):
            screen.blit(self.heart,(self.heart_rect.x+ammount*(self.heart_rect.w+10)+10, self.heart_rect.y+15))
        #Pause Box
        if self.paused:
            screen.blit(self.pausedtitle, self.pausesdtitle_rect)
            screen.blit(self.pausebox, self.pausesbox_rect)
            screen.blit(self.back, self.back_rect)
            screen.blit(self.resume, self.resume_rect)
            if self.buttons_state[0]:
                screen.blit(self.back_hover, self.back_rect)
            elif self.buttons_state[1]:
                screen.blit(self.resume_hover, self.resume_rect)

    def update(self):
        #Mouse:
        self.mouse=pygame.mouse.get_pos()
        if self.paused:
            pygame.mouse.set_visible(True)
        #Gather Player Inputs
        self.pressed=pygame.key.get_pressed()
        if not(self.paused):
            pygame.mouse.set_visible(False)
            left, right, jump, crouch = [self.pressed[key] for key in(pygame.K_LEFT, pygame.K_RIGHT, pygame.K_SPACE, pygame.K_c)]
            self.level.player_sprite.update(left, right, jump, crouch, dt)
        if self.level.player_sprite.finish:
            pygame.mouse.set_visible(True)
            self.manager.go_to(level_completed(self.index, self.savedata, self.pos))
    
    def handle_events(self, events):
        if self.pressed[pygame.K_ESCAPE]:
            self.paused=True
        if self.paused:
            #Back Button Events
            if self.back_rect.collidepoint(self.mouse):
                self.buttons_state[0]=True
                if pygame.mouse.get_pressed()[0]:
                    self.manager.go_to(mainmenu())
            #Resume Button Events
            elif self.resume_rect.collidepoint(self.mouse):
                self.buttons_state[1]=True
                if pygame.mouse.get_pressed()[0]:
                    self.paused=False
            else:
                self.buttons_state=[False,False]
        if self.level.player_sprite.lives <=0:
            pygame.mouse.set_visible(True)
            self.manager.go_to(level_failed(self.level_layout, self.index, self.savedata, self.pos))

class level_completed(scene):
    def __init__(self,index, savedata, pos):
        #Saving Progress
        savedata_list=list(savedata)
        savedata_list[index+1]="1"
        newsavedata="".join(savedata_list)
        self.update_data(current_directory+"\savedata.txt", pos, newsavedata )
        #Mouse
        self.mouse=pygame.mouse.get_pos()
        #BackGround
        self.bg_locations=["CloudsBack.png","CloudsFront.png","BGBack.png","BGFront.png"]
        self.bgs_1 = [pygame.image.load(current_directory+"\\Sprite Collection 1\\Background\\"+bg).convert_alpha() for bg in self.bg_locations]
        self.bgs=[]
        for back in self.bgs_1:
            self.bgs.append(pygame.transform.scale(back, (screen_width,screen_height)))
        #Level Completed
        self.ss=spritesheet(current_directory+"\mainmenu_ss.png")
        self.level_complete = pygame.transform.scale((self.ss.single_sprite((368,387,595,71), colourkey=(0, 0, 0))), (1190,142))
        self.level_complete_rect = self.level_complete.get_rect(center=(screen_width/2, 400))
        #Back Button
        self.back = pygame.transform.scale((self.ss.single_sprite((663,164,294,67), colourkey=(0, 0, 0))), (294,67))
        self.back_hover = pygame.transform.scale((self.ss.single_sprite((663,240,294,67), colourkey=(0, 0, 0))), (294,67))
        self.back_rect = self.back.get_rect(center=(2*screen_width/6, 800))
        #Quit Button
        self.quit = pygame.transform.scale((self.ss.single_sprite((1261,388,294,67), colourkey=(0, 0, 0))), (294,67))
        self.quit_hover = pygame.transform.scale((self.ss.single_sprite((1261,464,294,67), colourkey=(0, 0, 0))), (294,67))
        self.quit_rect = self.quit.get_rect(center=(4*screen_width/6, 800))
        #Button states
        self.buttons_state=[False,False]

    def render(self, screen):
        screen.fill((164,130,80))
        [screen.blit(bg_b, (0,0)) for bg_b in self.bgs]

        screen.blit(self.level_complete, self.level_complete_rect)
        screen.blit(self.back, self.back_rect)
        screen.blit(self.quit,self.quit_rect)
        if self.buttons_state[0]==True:
            screen.blit(self.back_hover, self.back_rect)
        if self.buttons_state[1]==True:
            screen.blit(self.quit_hover,self.quit_rect)

    def update(self):
        #Mouse
        self.mouse=pygame.mouse.get_pos()
    
    def handle_events(self, events):
        #Back Button Events
        if self.back_rect.collidepoint(self.mouse):
            self.buttons_state[0]=True
            if pygame.mouse.get_pressed()[0]:
                self.manager.go_to(mainmenu())
        elif self.quit_rect.collidepoint(self.mouse):
            self.buttons_state[1]=True
            if pygame.mouse.get_pressed()[0]:
                pygame.quit()
                exit()
        else:
            self.buttons_state=[False, False]
    
    def update_data(self, file_name, line_num, text):
        lines = open(file_name, 'r').readlines()
        lines[line_num] = text
        out = open(file_name, 'w')
        out.writelines(lines)
        out.close()

class level_failed(scene): 
    def __init__(self, level_layout, index, savedata, pos):
        self.level_layout=level_layout
        self.index=index
        self.savedata=savedata
        self.pos=pos
        #Mouse
        self.mouse=pygame.mouse.get_pos()
        #BackGround
        self.bg_locations=["CloudsBack.png","CloudsFront.png","BGBack.png","BGFront.png"]
        self.bgs_1 = [pygame.image.load(current_directory+"\\Sprite Collection 1\\Background\\"+bg).convert_alpha() for bg in self.bg_locations]
        self.bgs=[]
        for back in self.bgs_1:
            self.bgs.append(pygame.transform.scale(back, (screen_width,screen_height)))
        self.level_layout=level_layout
        #Level Completed
        self.ss=spritesheet(current_directory+"\mainmenu_ss.png")
        self.level_failed = pygame.transform.scale((self.ss.single_sprite((368,318,426,59), colourkey=(0, 0, 0))), (852,118))
        self.level_failed_rect = self.level_failed.get_rect(center=(screen_width/2, 400))
        #Back Button
        self.back = pygame.transform.scale((self.ss.single_sprite((663,164,294,67), colourkey=(0, 0, 0))), (294,67))
        self.back_hover = pygame.transform.scale((self.ss.single_sprite((663,240,294,67), colourkey=(0, 0, 0))), (294,67))
        self.back_rect = self.back.get_rect(center=(2*screen_width/6, 800))
        #Restart Button
        self.restart = pygame.transform.scale((self.ss.single_sprite((963,388,294,67), colourkey=(0, 0, 0))), (294,67))
        self.restart_hover = pygame.transform.scale((self.ss.single_sprite((963,464,294,67), colourkey=(0, 0, 0))), (294,67))
        self.restart_rect = self.restart.get_rect(center=(3*screen_width/6, 800))
        #Quit Button
        self.quit = pygame.transform.scale((self.ss.single_sprite((1261,388,294,67), colourkey=(0, 0, 0))), (294,67))
        self.quit_hover = pygame.transform.scale((self.ss.single_sprite((1261,464,294,67), colourkey=(0, 0, 0))), (294,67))
        self.quit_rect = self.restart.get_rect(center=(4*screen_width/6, 800))
        self.buttons_state=[False,False,False]

    def render(self, screen):
        screen.fill((164,130,80))
        [screen.blit(bg_b, (0,0)) for bg_b in self.bgs]

        screen.blit(self.level_failed, self.level_failed_rect)
        screen.blit(self.back, self.back_rect)
        screen.blit(self.restart,self.restart_rect)
        screen.blit(self.quit,self.quit_rect)
        if self.buttons_state[0]==True:
            screen.blit(self.back_hover, self.back_rect)
        if self.buttons_state[1]==True:
            screen.blit(self.restart_hover, self.restart_rect)
        if self.buttons_state[2]==True:
            screen.blit(self.quit_hover,self.quit_rect)

    def update(self):
        #Mouse
        self.mouse=pygame.mouse.get_pos()
    
    def handle_events(self, events):
        #Back Button Events
        if self.back_rect.collidepoint(self.mouse):
            self.buttons_state[0]=True
            if pygame.mouse.get_pressed()[0]:
                self.manager.go_to(mainmenu())
        elif self.restart_rect.collidepoint(self.mouse):
            self.buttons_state[1]=True
            if pygame.mouse.get_pressed()[0]:
                self.manager.go_to(playing(self.level_layout, self.index, self.savedata, self.pos))
        elif self.quit_rect.collidepoint(self.mouse):
            self.buttons_state[2]=True
            if pygame.mouse.get_pressed()[0]:
                pygame.quit()
                exit()
        else:
            self.buttons_state=[False, False, False]

class savefile(scene):
    def __init__(self):
        #Mouse
        self.mouse=pygame.mouse.get_pos()
        #BackGround
        self.bg_locations=["CloudsBack.png","CloudsFront.png","BGBack.png","BGFront.png"]
        self.bgs_1 = [pygame.image.load(current_directory+"\\Sprite Collection 1\\Background\\"+bg).convert_alpha() for bg in self.bg_locations]
        self.bgs=[]
        for back in self.bgs_1:
            self.bgs.append(pygame.transform.scale(back, (screen_width,screen_height)))
        #Save File
        self.ss=spritesheet(current_directory+"\mainmenu_ss.png")
        self.savefile = pygame.transform.scale((self.ss.single_sprite((963,316,294,66), colourkey=(0, 0, 0))), (588,134))
        self.savefile_rect = self.savefile.get_rect(center=(screen_width/2, 200))
        #Back Button
        self.back = pygame.transform.scale((self.ss.single_sprite((663,164,294,75), colourkey=(0, 0, 0))), (294,75))
        self.back_hover = pygame.transform.scale((self.ss.single_sprite((663,240,294,75), colourkey=(0, 0, 0))), (294,75))
        self.back_rect = self.back.get_rect(center=(screen_width/2, 1000))
        #Boxes
        self.optionsbox = pygame.transform.scale((self.ss.single_sprite((1300,5,559,275), colourkey=(0, 0, 0))), (450,550))
        self.optionsbox1_rect = self.optionsbox.get_rect(center=((screen_width/2)-600, 650))
        self.optionsbox2_rect = self.optionsbox.get_rect(center=(screen_width/2, 650))
        self.optionsbox3_rect = self.optionsbox.get_rect(center=((screen_width/2)+600, 650))
        #Marker
        self.sf1 = pygame.transform.scale((self.ss.single_sprite((1261,534,294,66), colourkey=(0, 0, 0))), (294,66))
        self.sf1_rect = self.sf1.get_rect(center=((screen_width/2)-600, 325))
        self.sf2 = pygame.transform.scale((self.ss.single_sprite((1261,604,294,66), colourkey=(0, 0, 0))), (294,66))
        self.sf2_rect = self.sf1.get_rect(center=(screen_width/2, 325))
        self.sf3 = pygame.transform.scale((self.ss.single_sprite((1261,677,294,66), colourkey=(0, 0, 0))), (294,66))
        self.sf3_rect = self.sf1.get_rect(center=((screen_width/2)+600, 325))
        #Select
        self.select = pygame.transform.scale((self.ss.single_sprite((963,534,294,66), colourkey=(0, 0, 0))), (294,66))
        self.select_hover = pygame.transform.scale((self.ss.single_sprite((963,610,294,66), colourkey=(0, 0, 0))), (294,66))
        self.select1_rect = self.select.get_rect(center=((screen_width/2)-600, 750))
        self.select2_rect = self.select.get_rect(center=(screen_width/2, 750))
        self.select3_rect = self.select.get_rect(center=((screen_width/2)+600, 750))
        #Clear Data
        self.cleardata = pygame.transform.scale((self.ss.single_sprite((1565,388,294,66), colourkey=(0, 0, 0))), (294,66))
        self.cleardata_hover = pygame.transform.scale((self.ss.single_sprite((1565,464,294,66), colourkey=(0, 0, 0))), (294,66))
        self.cleardata1_rect = self.cleardata.get_rect(center=((screen_width/2)-600, 650))
        self.cleardata2_rect = self.cleardata.get_rect(center=(screen_width/2, 650))
        self.cleardata3_rect = self.cleardata.get_rect(center=((screen_width/2)+600, 650))
        #Button States #0-Back 1,2,3-Select 4,5,6-clear data
        self.buttons_state=[False,False,False,False,False,False,False]
        #Save_Data
        self.savedata=current_directory+"\savedata.txt"

    def render(self, screen):
        #Displaying Background
        screen.fill((164,130,80))
        [screen.blit(bg_b, (0,0)) for bg_b in self.bgs]

        #Displaying Sprites
        #Title
        screen.blit(self.savefile, self.savefile_rect)
        #Back Button
        screen.blit(self.back, self.back_rect)
        #Save file options boxes
        screen.blit(self.optionsbox, self.optionsbox1_rect)
        screen.blit(self.optionsbox, self.optionsbox2_rect)
        screen.blit(self.optionsbox, self.optionsbox3_rect)
        #Select buttons
        screen.blit(self.select, self.select1_rect)
        screen.blit(self.select, self.select2_rect)
        screen.blit(self.select, self.select3_rect)
        #cleardata buttons
        screen.blit(self.cleardata, self.cleardata1_rect)
        screen.blit(self.cleardata, self.cleardata2_rect)
        screen.blit(self.cleardata, self.cleardata3_rect)
        #Box titles
        screen.blit(self.sf1, self.sf1_rect)
        screen.blit(self.sf2, self.sf2_rect)
        screen.blit(self.sf3, self.sf3_rect)

        #Displaying button hovered states
        if self.buttons_state[0]==True:
            screen.blit(self.back_hover, self.back_rect)
        if self.buttons_state[1]==True:
            screen.blit(self.select_hover, self.select1_rect)
        if self.buttons_state[2]==True:
            screen.blit(self.select_hover, self.select2_rect)
        if self.buttons_state[3]==True:
            screen.blit(self.select_hover, self.select3_rect)
        if self.buttons_state[4]==True:
            screen.blit(self.cleardata_hover, self.cleardata1_rect)
        if self.buttons_state[5]==True:
            screen.blit(self.cleardata_hover, self.cleardata2_rect)
        if self.buttons_state[6]==True:
            screen.blit(self.cleardata_hover, self.cleardata3_rect)

    def update(self):
        #Mouse
        self.mouse=pygame.mouse.get_pos()

    def handle_events(self, events):
        #Button Clicks
        #back Button
        if self.back_rect.collidepoint(self.mouse):
            self.buttons_state[0]=True
            if pygame.mouse.get_pressed()[0]:
                self.manager.go_to(mainmenu())
        #Select button
        elif self.select1_rect.collidepoint(self.mouse):
            self.buttons_state[1]=True
            if pygame.mouse.get_pressed()[0]:
                savedata=open(current_directory+"\savedata.txt")
                for pos, line in enumerate(savedata):
                    if pos ==0:
                        saveslot=pos
                        save=line
                self.manager.go_to(level_select(save, saveslot))
        elif self.select2_rect.collidepoint(self.mouse):
            self.buttons_state[2]=True
            if pygame.mouse.get_pressed()[0]:
                savedata=open(current_directory+"\savedata.txt")
                for pos, line in enumerate(savedata):
                    if pos ==1:
                        saveslot=pos
                        save=line
                self.manager.go_to(level_select(save, saveslot))
        elif self.select3_rect.collidepoint(self.mouse):
            self.buttons_state[3]=True
            if pygame.mouse.get_pressed()[0]:
                savedata=open(current_directory+"\savedata.txt")
                for pos, line in enumerate(savedata):
                    if pos ==2:
                        saveslot=pos
                        save=line
                self.manager.go_to(level_select(save, saveslot))
        #clear data button
        elif self.cleardata1_rect.collidepoint(self.mouse):
            self.buttons_state[4]=True
            if pygame.mouse.get_pressed()[0]:
                self.clear_data(self.savedata, 0, "1000000000\n")
        elif self.cleardata2_rect.collidepoint(self.mouse):
            self.buttons_state[5]=True
            if pygame.mouse.get_pressed()[0]:
                self.clear_data(self.savedata, 1, "1000000000\n")
        elif self.cleardata3_rect.collidepoint(self.mouse):
            self.buttons_state[6]=True
            if pygame.mouse.get_pressed()[0]:
                self.clear_data(self.savedata, 2, "1000000000\n")
        else:
            self.buttons_state=[False,False,False,False,False,False,False]
        
    def clear_data(self, file_name, line_num, text):
        lines = open(file_name, 'r').readlines()
        lines[line_num] = text
        out = open(file_name, 'w')
        out.writelines(lines)
        out.close()

class level_select(scene):    
    def __init__(self, savedata, pos):
        #Mouse
        self.mouse=pygame.mouse.get_pos()
        #savedata
        self.savedata=savedata
        self.pos=pos
        #BackGround
        self.bg_locations=["CloudsBack.png","CloudsFront.png","BGBack.png","BGFront.png"]
        self.bgs_1 = [pygame.image.load(current_directory+"\\Sprite Collection 1\\Background\\"+bg).convert_alpha() for bg in self.bg_locations]
        self.bgs=[]
        for back in self.bgs_1:
            self.bgs.append(pygame.transform.scale(back, (screen_width,screen_height)))
        #Import Sprite Sheet
        self.ss=spritesheet(current_directory+"\mainmenu_ss.png")
        #Level Select Title
        self.levelselect = pygame.transform.scale((self.ss.single_sprite((964,164,294,66), colourkey=(0, 0, 0))), (588,134))
        self.levelselect_rect = self.levelselect.get_rect(center=(screen_width/2, 200))
        #Back Button
        self.back = pygame.transform.scale((self.ss.single_sprite((663,164,294,75), colourkey=(0, 0, 0))), (294,75))
        self.back_hover = pygame.transform.scale((self.ss.single_sprite((663,240,294,75), colourkey=(0, 0, 0))), (294,75))
        self.back_rect = self.back.get_rect(center=(screen_width/2, 1000))
        #Level Block
        self.levelblock=pygame.transform.scale((self.ss.single_sprite((0,296,192,192), colourkey=(0, 0, 0))), (192,192))
        self.levelblock1_rect = self.levelblock.get_rect(center=(-800+screen_width/2, 400))
        self.levelblock2_rect = self.levelblock.get_rect(center=(-400+screen_width/2, 400))
        self.levelblock3_rect = self.levelblock.get_rect(center=(screen_width/2, 400))
        self.levelblock4_rect = self.levelblock.get_rect(center=(400+screen_width/2, 400))
        self.levelblock5_rect = self.levelblock.get_rect(center=(800+screen_width/2, 400))
        self.levelblock6_rect = self.levelblock.get_rect(center=(-800+screen_width/2, 800))
        self.levelblock7_rect = self.levelblock.get_rect(center=(-400+screen_width/2, 800))
        self.levelblock8_rect = self.levelblock.get_rect(center=(screen_width/2, 800))
        self.levelblock9_rect = self.levelblock.get_rect(center=(400+screen_width/2, 800))
        self.levelblock10_rect = self.levelblock.get_rect(center=(800+screen_width/2, 800))
        self.level_rects=[self.levelblock1_rect,self.levelblock2_rect,self.levelblock3_rect,self.levelblock4_rect,self.levelblock5_rect,self.levelblock6_rect,self.levelblock7_rect,self.levelblock8_rect,self.levelblock9_rect,self.levelblock10_rect]
        #Level Block Lock  
        self.levelblocklock=pygame.transform.scale((self.ss.single_sprite((56,240,48,56), colourkey=(0, 0, 0))), (72,84))
        #Levels
        self.levels=[level_map_1, level_map_2, level_map, level_map, level_map, level_map, level_map, level_map, level_map,
        level_map ]
        #Button states
        self.buttons_state=[False]
        

    def render(self, screen):
        #Displaying Background
        screen.fill((164,130,80))
        [screen.blit(bg_b, (0,0)) for bg_b in self.bgs]

        #Displaying Scene Sprites
        #Title
        screen.blit(self.levelselect, self.levelselect_rect)
        #Back Button
        screen.blit(self.back, self.back_rect)
        #level Icons
        for index,rect in enumerate(self.level_rects):
            screen.blit(self.levelblock, rect)
            if self.savedata[index] =="0":
                screen.blit(self.levelblocklock, (rect.x+62,rect.y+62))
        
        if self.buttons_state[0]==True:
            screen.blit(self.back_hover, self.back_rect)

        
    def update(self):
        #Mouse
        self.mouse=pygame.mouse.get_pos()
    
    def handle_events(self, events):
        #Button Clicks
        #back Button
        if self.back_rect.collidepoint(self.mouse):
            self.buttons_state[0]=True
            if pygame.mouse.get_pressed()[0]:
                self.manager.go_to(savefile())
        else:
            self.buttons_state=[False]
            
        for index,rect in enumerate(self.level_rects):
            if rect.collidepoint(self.mouse):
                if pygame.mouse.get_pressed()[0]:
                    if self.savedata[index] =="1":
                        level=(self.levels[index])
                        self.manager.go_to(playing(level, index, self.savedata, self.pos))
        
class options(scene):
    def __init__(self):
        #Mouse
        self.mouse=pygame.mouse.get_pos()
        #BackGround
        self.bg_locations=["CloudsBack.png","CloudsFront.png","BGBack.png","BGFront.png"]
        self.bgs_1 = [pygame.image.load(current_directory+"\\Sprite Collection 1\\Background\\"+bg).convert_alpha() for bg in self.bg_locations]
        self.bgs=[]
        for back in self.bgs_1:
            self.bgs.append(pygame.transform.scale(back, (screen_width,screen_height)))
        #Main Menu Sprite Sheet
        self.ss=spritesheet(current_directory+"\mainmenu_ss.png")
        #Options Title
        self.options = pygame.transform.scale((self.ss.single_sprite((665,0,294,75), colourkey=(0, 0, 0))), (588,150))
        self.options_rect = self.options.get_rect(center=(screen_width/2, 200))
        #Back Button
        self.back = pygame.transform.scale((self.ss.single_sprite((663,164,294,75), colourkey=(0, 0, 0))), (294,75))
        self.back_hover = pygame.transform.scale((self.ss.single_sprite((663,240,294,75), colourkey=(0, 0, 0))), (294,75))
        self.back_rect = self.back.get_rect(center=(screen_width/2, 1000))
        #Options Box
        self.optionsbox = pygame.transform.scale((self.ss.single_sprite((1300,5,559,275), colourkey=(0, 0, 0))), (1118,650))
        self.optionsbox_rect = self.optionsbox.get_rect(center=(screen_width/2, 625))
        #Difficulity
        self.difficulity = pygame.transform.scale((self.ss.single_sprite((0,714,294,75), colourkey=(0, 0, 0))), (588,150))
        self.difficulity_rect = self.difficulity.get_rect(center=(screen_width/2, 500))
        #Difficulty-Easy
        self.easy = pygame.transform.scale((self.ss.single_sprite((0,558,294,75), colourkey=(0, 0, 0))), (294,75))
        self.easy_hover = pygame.transform.scale((self.ss.single_sprite((0,634,294,75), colourkey=(0, 0, 0))), (294,75))
        self.easy_rect = self.easy .get_rect(center=((screen_width/2)-350, 650))
        #Difficulty-Medium
        self.medium = pygame.transform.scale((self.ss.single_sprite((298,558,294,75), colourkey=(0, 0, 0))), (294,75))
        self.medium_hover = pygame.transform.scale((self.ss.single_sprite((298,634,294,75), colourkey=(0, 0, 0))), (294,75))
        self.medium_rect = self.medium .get_rect(center=((screen_width/2), 650))
        #Difficulty-Hard
        self.hard = pygame.transform.scale((self.ss.single_sprite((597,558,294,75), colourkey=(0, 0, 0))), (294,75))
        self.hard_hover = pygame.transform.scale((self.ss.single_sprite((597,634,294,75), colourkey=(0, 0, 0))), (294,75))
        self.hard_rect = self.hard.get_rect(center=((screen_width/2)+350, 650))
        #Track Button State 0-Back
        self.buttons_state=[False,False,False,False]
    
    def render(self, screen):
        #Background
        screen.fill((164,130,80))
        [screen.blit(bg_b, (0,0)) for bg_b in self.bgs]
        #Options Box
        screen.blit(self.optionsbox, self.optionsbox_rect)
        #Options Title
        screen.blit(self.options, self.options_rect)
        #Back Button
        screen.blit(self.back, self.back_rect)
        #Difficulty
        screen.blit(self.difficulity, self.difficulity_rect)
        #Easy
        screen.blit(self.easy, self.easy_rect)
        #Medium
        screen.blit(self.medium, self.medium_rect)
        #Hard
        screen.blit(self.hard, self.hard_rect)
        #Displaying Hovered State
        if self.buttons_state[0]==True:
            screen.blit(self.back_hover, self.back_rect)
        if self.buttons_state[1]==True:
            screen.blit(self.easy_hover, self.easy_rect)
        if self.buttons_state[2]==True:
            screen.blit(self.medium_hover, self.medium_rect)
        if self.buttons_state[3]==True:
            screen.blit(self.hard_hover, self.hard_rect)

    def update(self):
        #Updating Posistion Of mouse cursor
        self.mouse=pygame.mouse.get_pos()
        

    def handle_events(self, events):
        #Back Button Events
        if self.back_rect.collidepoint(self.mouse):
            self.buttons_state[0]=True
            if pygame.mouse.get_pressed()[0]:
                self.manager.go_to(mainmenu())
        elif self.easy_rect.collidepoint(self.mouse):
            self.buttons_state[1]=True
            if pygame.mouse.get_pressed()[0]:
                self.update_data(current_directory+"\savedata.txt", 3, "easy")
        elif self.medium_rect.collidepoint(self.mouse):
            self.buttons_state[2]=True
            if pygame.mouse.get_pressed()[0]:
                self.update_data(current_directory+"\savedata.txt", 3, "medium")
        elif self.hard_rect.collidepoint(self.mouse):
            self.buttons_state[3]=True
            if pygame.mouse.get_pressed()[0]:
                self.update_data(current_directory+"\savedata.txt", 3, "hard")
        else:
            self.buttons_state=[False,False,False,False]

    def update_data(self, file_name, line_num, text):
        lines = open(file_name, 'r').readlines()
        lines[line_num] = text
        out = open(file_name, 'w')
        out.writelines(lines)
        out.close()

class mainmenu(scene):
    def __init__(self):
        #Mouse
        self.mouse=pygame.mouse.get_pos()
        #BackGround
        self.bg_locations=["CloudsBack.png","CloudsFront.png","BGBack.png","BGFront.png"]
        self.bgs_1 = [pygame.image.load(current_directory+"\\Sprite Collection 1\\Background\\"+bg).convert_alpha() for bg in self.bg_locations]
        self.bgs=[]
        for back in self.bgs_1:
            self.bgs.append(pygame.transform.scale(back, (screen_width,screen_height)))
        #Main Menu Sprite Sheet
        self.ss=spritesheet(current_directory+"\mainmenu_ss.png")
        #Title
        self.AGenericTale = pygame.transform.scale((self.ss.single_sprite((0,0,369,67), colourkey=(0, 0, 0))), (738,134))
        self.AGenericTale_rect=self.AGenericTale.get_rect(center=(screen_width/2, 250))
        #Buttons
        #Start Game
        self.startgame = pygame.transform.scale((self.ss.single_sprite((369,0,294,75), colourkey=(0, 0, 0))), (588,150))
        self.startgame_hover = pygame.transform.scale((self.ss.single_sprite((369,80,294,75), colourkey=(0, 0, 0))), (588,150))
        self.startgame_rect=self.startgame.get_rect(center=(screen_width/2, 450))
        #Options
        self.options = pygame.transform.scale((self.ss.single_sprite((665,0,294,75), colourkey=(0, 0, 0))), (588,150))
        self.options_hover = pygame.transform.scale((self.ss.single_sprite((665,81,294,75), colourkey=(0, 0, 0))), (588,150))
        self.options_rect = self.options.get_rect(center=(screen_width/2, 650))
        #Quit Game
        self.quitgame = pygame.transform.scale((self.ss.single_sprite((962,0,294,75), colourkey=(0, 0, 0))), (588,150))
        self.quitgame_hover = pygame.transform.scale((self.ss.single_sprite((962,80,294,75), colourkey=(0, 0, 0))), (588,150))
        self.quitgame_rect = self.quitgame.get_rect(center=(screen_width/2, 850))
        #Logo
        self.AGT = pygame.transform.scale((self.ss.single_sprite((44,74,58,39), colourkey=(0, 0, 0))), (58,39))
        self.AGT_rect = self.AGT.get_rect(center=(screen_width/2, 1000))
        #Tracking Button State 0-Start 1-Options 2-Quit
        self.buttons_state=[False,False,False]
        
    
    def render(self, screen):
        #Background
        screen.fill((164,130,80))
        [screen.blit(bg_b, (0,0)) for bg_b in self.bgs]
        #Title
        screen.blit(self.AGenericTale, self.AGenericTale_rect)
        screen.blit(self.AGT, self.AGT_rect)
        #Buttons
        screen.blit(self.startgame, self.startgame_rect)
        screen.blit(self.options, self.options_rect)
        screen.blit(self.quitgame, self.quitgame_rect)

        #Displaying Hovered state
        if self.buttons_state[0]==True:
            screen.blit(self.startgame_hover, self.startgame_rect)
        elif self.buttons_state[1]==True:
            screen.blit(self.options_hover, self.options_rect)
        elif self.buttons_state[2]==True:
            screen.blit(self.quitgame_hover, self.quitgame_rect)
         
    def update(self):
        #Updating posistion of mouse cursor
        self.mouse=pygame.mouse.get_pos()

    def handle_events(self, events):     
        #Start Game button events     
        if self.startgame_rect.collidepoint(self.mouse):
            self.buttons_state[0]=True
            if pygame.mouse.get_pressed()[0]:
                self.manager.go_to(savefile())
        #Options button events
        elif self.options_rect.collidepoint(self.mouse):
            self.buttons_state[1]=True
            if pygame.mouse.get_pressed()[0]:
                self.manager.go_to(options())
        #Quit Game Button events
        elif self.quitgame_rect.collidepoint(self.mouse):
            self.buttons_state[2]=True
            if pygame.mouse.get_pressed()[0]:
                pygame.quit()
                exit()
        else:
            self.buttons_state=[False,False,False]
                
class manager():
    def __init__(self):
        self.go_to(mainmenu())
        pass

    def go_to(self, scene):
        self.scene=scene
        self.scene.manager = self

#Main     
#Finding directory game is stored in
#Start Pygame
pygame.init()
#Create the screen
screen = pygame.display.set_mode(((screen_width, screen_height)), pygame.FULLSCREEN)
clock=pygame.time.Clock()
dt=clock.tick(60) / 1000.0

#Manager
manager=manager()
#Main Loop
running = True
while running:
    
    #Inputs and events
    for event in pygame.event.get():
        #Closing window
        if event.type == pygame.QUIT:
            running = False
            pygame.quit()
            exit()      
    manager.scene.update()
    manager.scene.render(screen)
    manager.scene.handle_events(pygame.event.get())
    pygame.display.update()