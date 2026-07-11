import pgzrun
from pygame import Rect
import random

WIDTH = 1200
HEIGHT = 900

game_state = "MENU"
voice_on = True
score = 0

buton_start = Rect((450, 350), (300, 60))
buton_quit = Rect((450, 450), (300, 60))
buton_voice = Rect((450, 550), (300, 60))

background = Actor('background')
menubc = Actor('menubc')
cat = Actor('cat')

cat.pos = (random.randint(50, 1150), random.randint(50, 850))
background.pos = (600, 450)
menubc.pos = (600, 450)


class Character:
    def __init__(self, x, y, speed):
        self.actor = Actor('char_wait1')
        self.actor.pos = (x, y)
        self.speed = speed
        self.health = 3
        self.is_shield_active = False
        self.shield_timer = 0
        self.cooldown_counter = 0
        self.shield_actor = Actor('shield')

        self.walk_images = ['walk1', 'walk2', 'walk2']
        self.idle_frames = ['char_wait1', 'char_wait2']
        self.frame_index = 0
        self.animation_counter = 0

    def sub_draw(self):
        self.actor.draw()

        if self.is_shield_active:
            self.shield_actor.pos = self.actor.pos
            self.shield_actor.draw()

    def move(self):
        is_moving = False

        if self.shield_timer > 0:
            self.shield_timer -= 1
            if self.shield_timer == 0:
                self.is_shield_active = False

        if self.cooldown_counter > 0:
            self.cooldown_counter -= 1

        if keyboard.space and not self.is_shield_active and self.cooldown_counter == 0:
            self.is_shield_active = True
            self.shield_timer = 120
            self.cooldown_counter = 300

        if keyboard.D and self.actor.right < WIDTH:
            self.actor.x += self.speed
            is_moving = True
        elif keyboard.A and self.actor.left > 0:
            self.actor.x -= self.speed
            is_moving = True

        if keyboard.W and self.actor.top > 0:
            self.actor.y -= self.speed
            is_moving = True
        elif keyboard.S and self.actor.bottom < HEIGHT:
            self.actor.y += self.speed
            is_moving = True

        if is_moving:
            self.play_animation(self.walk_images)
        else:
            self.play_animation(self.idle_frames)

    def play_animation(self, frame_list):
        self.animation_counter += 1
        if self.animation_counter > 5:
            self.frame_index += 1
            if self.frame_index >= len(frame_list):
                self.frame_index = 0
            self.actor.image = frame_list[self.frame_index]
            self.animation_counter = 0


class Enemy1:
    def __init__(self, x, y):
        self.actor = Actor('bat')
        self.actor.pos = (x, y)
        self.fly_images = ['bat', 'bat_fly1', 'bat_fly2']
        self.frame_index = 0
        self.animation_counter = 0

        self.speed_x = random.choice([-4, -3, 3, 4])
        self.speed_y = random.choice([-4, -3, 3, 4])

    def sub_draw(self):
        self.actor.draw()

    def patrol(self):
        self.actor.x += self.speed_x
        self.actor.y += self.speed_y

        if self.actor.right > WIDTH or self.actor.left < 0:
            self.speed_x = -self.speed_x
        if self.actor.bottom > HEIGHT or self.actor.top < 0:
            self.speed_y = -self.speed_y
        
        self.play_animation(self.fly_images)

    def play_animation(self, frame_list):
        self.animation_counter += 1
        if self.animation_counter > 5:
            self.frame_index += 1
            if self.frame_index >= len(frame_list):
                self.frame_index = 0
            self.actor.image = frame_list[self.frame_index]
            self.animation_counter = 0


class Enemy2:
    def __init__(self, x, y):
        self.actor = Actor('bat')
        self.actor.pos = (x, y)
        self.fly_images = ['bat', 'bat_fly1', 'bat_fly2']
        self.frame_index = 0
        self.animation_counter = 0
        self.speed_x = 0
        self.speed_y = 0

    def sub_draw(self):
        self.actor.draw()

    def patrol(self):
        if self.actor.x - player.actor.x < 0:
            self.speed_x = 2
        elif self.actor.x - player.actor.x > 0:
            self.speed_x = -2
        
        if self.actor.y - player.actor.y < 0:
            self.speed_y = 2
        elif self.actor.y - player.actor.y > 0:
            self.speed_y = -2
            
        self.play_animation(self.fly_images)

        self.actor.x += self.speed_x
        self.actor.y += self.speed_y

    def play_animation(self, frame_list):
        self.animation_counter += 1
        if self.animation_counter > 5:
            self.frame_index += 1
            if self.frame_index >= len(frame_list):
                self.frame_index = 0
            self.actor.image = frame_list[self.frame_index]
            self.animation_counter = 0


player = Character(400, 300, 5)
bat_1 = Enemy1(100, 100)
bat_2 = Enemy2(700, 500)


def draw():
    screen.clear()

    if game_state == "MENU":
        menubc.draw()
        screen.draw.filled_rect(buton_start, "green")
        screen.draw.filled_rect(buton_quit, "red")
        screen.draw.filled_rect(buton_voice, "blue")

        screen.draw.text("Oyuna Basla", center=buton_start.center, color="white")
        screen.draw.text("Cikis", center=buton_quit.center, color="white")
        screen.draw.text(f"Ses: {'ACIK' if voice_on else 'KAPALI'}", center=buton_voice.center, color="white")

    elif game_state == "OYUN":
        background.draw()
        player.sub_draw()
        bat_1.sub_draw()
        bat_2.sub_draw()
        cat.draw()

        screen.draw.text(f"Can: {player.health}", (10, 10), color="red", fontsize=30)
        screen.draw.text(f"Skor: {score}", (10, 40), color="yellow", fontsize=30)
        screen.draw.text(f"Kalkan Bekleme: {player.cooldown_counter // 60}", (10, 70), color="cyan", fontsize=30)

    elif game_state == "KAYBETTIN":
        screen.draw.text("OYUN BITTI - Hasar Aldin!", (450, 350), color="red", fontsize=40)
        screen.draw.text(f"Toplam Skorun: {score}", (450, 550), color="yellow", fontsize=30)


def update():
    global game_state, score

    if game_state == "OYUN":
        player.move()
        bat_1.patrol()
        bat_2.patrol()

        if player.actor.colliderect(cat):
            score += 10
            cat.pos = (random.randint(50, 750), random.randint(50, 550))
            if voice_on:
                sounds.cat_voice.play()

        if player.actor.colliderect(bat_1.actor) or player.actor.colliderect(bat_2.actor):
            if not player.is_shield_active:
                if voice_on:
                    sounds.damage_sound.play()
                    
                player.health -= 1
                player.actor.pos = (600, 450)
                    
            if player.health <= 0:
                game_state = "KAYBETTIN"


def on_mouse_down(pos):
    global game_state, voice_on

    if game_state == "MENU":
        if buton_start.collidepoint(pos):
            game_state = "OYUN"
            if voice_on:
                music.play('background_music')
        elif buton_quit.collidepoint(pos):
            quit()
        elif buton_voice.collidepoint(pos):
            voice_on = not voice_on
            if not voice_on:
                music.stop()
pgzrun.go()
