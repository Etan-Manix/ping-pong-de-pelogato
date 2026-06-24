from pygame import * 
from time import time as timer

# =========================
# CONFIGURACIÓN GENERAL
# =========================
clock = time.Clock()
game = True 
finish = False
score = 0
max_lost = 3 
goalleft = 0
goalright = 0 

win_width = 700
win_height = 500

window = display.set_mode((win_width, win_height))
display.set_caption('Jorgespinpong:)')

background = transform.scale(image.load('pingpong_field.png'), (win_width, win_height))

FPS = 60  

# =========================
# RECURSOS (IMÁGENES)
# ========================= 

img_sableleft = 'luzleft.png'
img_sableright = 'luzright.png'
img_pelota = 'pelota_game.png' 
font.init()
font1 = font.Font(None, 35) 
lose1 = font1.render('PLAYER 1 LOSES!', True, (180, 0, 0))
lose2 = font1.render('PLAYER 2 LOSES!', True, (180, 0, 0))
# =========================
# OBJETOS DEL JUEGO
# ========================= 




#-------clases-------- 
class GameSprite(sprite.Sprite):
    def __init__(self, player_image, player_x, player_y, size_x, size_y, player_speed):
        sprite.Sprite.__init__(self) 
        self.player_image = player_image 
        self.size_x = size_x 
        self.size_y = size_y 
        self.image = transform.scale(image.load (player_image),(size_x, size_y) )
        self.speed = player_speed
        self.rect = self.image.get_rect()
        self.rect.x = player_x
        self.rect.y = player_y 
    def reset(self):
        window.blit(self.image, (self.rect.x, self.rect.y))


# clase del jugador principal
class Player(GameSprite):

    def update_left(self):
        keys_pressed = key.get_pressed()
        if keys_pressed[K_UP] and self.rect.y > 0:
            self.rect.y -= 10

        if keys_pressed[K_DOWN] and self.rect.y < 450:
            self.rect.y += 10

    def update_right(self):
        keys_pressed = key.get_pressed()
        if keys_pressed[K_w] and self.rect.y > 0:
            self.rect.y -= 10

        if keys_pressed[K_s] and self.rect.y < 450:
            self.rect.y += 10 

pala_L = Player(img_sableleft, 10,50 ,167,180, 10) 
pala_R = Player(img_sableright, 500,50 ,167,180, 10)  

pelota = GameSprite(img_pelota, 200,200, 70,70, 15)

speed_x = 3 
speed_y = 3 


while game: 
    for e in event.get(): 
        if e.type == QUIT: 
            game = False 
    if finish != True:
        window.blit(background, (0, 0)) 

        pala_L.reset() 
        pala_L.update_left() 

        pala_R.reset() 
        pala_R.update_right() 

        pelota.reset() 
        pelota.rect.x += speed_x 
        pelota.rect.y += speed_y  

        if pelota.rect.y > win_height-50 or pelota.rect.y < 0: 
            speed_y *= -1  

        if sprite.collide_rect(pala_L, pelota) : 
            pelota.rect.left = pala_L.rect.right
            speed_x *= -1
        if sprite.collide_rect(pala_R, pelota): 
            pelota.rect.right = pala_R.rect.left
            speed_x *= -1 

        if pelota.rect.x < 0: 
            finish = True 
            window.blit(lose1, (200,200)) 

        if pelota.rect.x > win_width: 
            finish = True 
            window.blit(lose2, (200,200)) 
        
    display.update() 
    clock.tick(FPS)


