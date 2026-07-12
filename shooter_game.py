from pygame import *
from random import *
from time import time as timer

mixer.init()
mixer.music.load('space.ogg')
mixer.music.play()
fire_sound = mixer.Sound('fire.ogg')

img_back = "galaxy.jpg"
img_hero = "rocket.png"
img_enemy = "ufo.png"
img_bullet = "bullet.png"
img_aster = "asteroid.png"

font.init()
font2 = font.Font(None, 30)

font1 = font.Font(None, 80)
win = font1.render('YOU WIN!', True, (250, 155, 189))
lose = font1.render('YOU LOSE!', True, (225, 180, 90))
lost = 0
score = 0
goal = 5
max_lost = 10

class GameSprite(sprite.Sprite):
    def __init__(self, player_image, player_x, player_y, size_x, size_y, player_speed):
        super().__init__()
        self.image = transform.scale(image.load(player_image), (size_x, size_y))
        self.speed = player_speed
        self.rect = self.image.get_rect()
        self.rect.x = player_x
        self.rect.y = player_y
    
    def reset(self):
        window.blit(self.image, (self.rect.x, self.rect.y))

class Player(GameSprite):
    def update(self):
        keys = key.get_pressed()
        if keys[K_a] and self.rect.x > 5:
            self.rect.x -= self.speed
        if keys[K_d] and self.rect.x < win_width - 80:
            self.rect.x += self.speed
    def fire(self):
        bullet = Bullet(img_bullet, self.rect.centerx, self.rect.top, 15, 20, -15)
        bullets.add(bullet)

class Enemy(GameSprite):
    def update(self):
        self.rect.y += self.speed
        global lost
        if self.rect.y > win_height:
            self.rect.x = randint(80, win_width - 80)
            self.rect.y = 0
            lost = lost + 1

class Bullet(GameSprite):
    def update(self):
        self.rect.y += self.speed
        if self.rect.y < 0:
            self.kill()
win_width = 700
win_height = 500
display.set_caption("Space shooter")
window = display.set_mode((win_width, win_height))
background = transform.scale(image.load(img_back), (win_width, win_height))

ship = Player(img_hero, 5, win_height - 100, 80, 100, 10)

monsters = sprite.Group()
for i in range(1, 6):
    monster = Enemy(img_enemy, randint(80, win_width - 80), -40, 80, 50, randint(2,7))
    monsters.add(monster)

asteroids = sprite.Group()
for i in range(1, 6):
    asteroid = Enemy(img_aster, randint(30, win_width - 30), -40, 80, 50, randint(2,7))
    asteroids.add(asteroid)

bullets = sprite.Group()
run = True
finish = False

num_fire = True
real_time = False

while run:
    for e in event.get():
        if e.type == QUIT:
            run = False
        elif e.type == KEYDOWN:
            if e.key == K_SPACE:
                if num_fire < 5 and real_time == False:
                    num_fire += 1
                    fire_sound.play()
                    ship.fire()

                    if num_fire >= 5 and real_time == False:
                        last_time = timer()
                        real_time = True

    if not finish:
        window.blit(background, (0,0))
        ship.update()
        ship.reset()
        
        bullets.update()
        bullets.draw(window)

        monsters.update()
        monsters.draw(window)

        asteroids.update()
        asteroids.draw(window)

        if real_time == True:
            now_time = timer()

            if now_time - last_time < 3:
                reload = font2.render("wait, reload...", 1, (255, 0, 0))
                window.blit(reload, (250, 450))
            else:
                num_fire = 0
                real_time = False    

        collides = sprite.groupcollide(monsters, bullets, True, True)
        for c in collides:
            score += 1
            monster = Enemy(img_enemy, randint(80, win_width - 80), -40, 80, 50, randint(2,7))
            monsters.add(monster)
        
        if sprite.spritecollide(ship, monsters, False) or lost >= max_lost:
            finish = True
            window.blit(lose,(200,200))
        
        if score >= goal:
            finish = True
            window.blit(win,(200,200))
        text_score = font2.render("Score : " + str(score), 1, (255, 255, 255))
        window.blit(text_score, (10, 20))
        text_lose = font2.render("Missed : " + str(lost), 1, (255, 255, 255))
        window.blit(text_lose, (10, 60))
        display.update()
    
    time.delay(50)
