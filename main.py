import pygame
import random

pygame.init()

cat_dancer_image_one = pygame.image.load("Assets/dance-cat-1.png")
cat_dancer_image_two = pygame.image.load("Assets/dance-cat-2.png")

pygame.mixer.music.load("Assets/cat dance sound.mp3")

root = pygame.display.set_mode((800, 600))
pygame.display.set_caption("Cat Dancer by Zheki")
clock = pygame.time.Clock()
pygame.display.set_caption("Cat Dancer by Zheki")
pygame.display.set_icon(cat_dancer_image_one)
root.fill((255, 255, 255))

close_game = False
pygame.mixer.music.play(loops = -1)

class Player:
    def __init__(self, x, y, width, height, images):
        self.images = [pygame.transform.scale(img, (width, height)) for img in images]
        self.frame_index = 0
        self.images_speed = 0.05
        self.rect = self.images[0].get_rect(topleft = (x, y))
        self.current_image = self.images[0]
    def reset(self):
        root.blit(self.current_image, (self.rect.x, self.rect.y))
    def animate(self):
        self.frame_index += self.images_speed
        if self.frame_index >= len(self.images):
            self.frame_index = 0
        self.current_image = self.images[int(self.frame_index)]

player_animation = [cat_dancer_image_one, cat_dancer_image_two]
player = Player(400, 150, 180, 200, player_animation)
button_rect = pygame.Rect(500-350//2, 350, 350, 100)
font = pygame.font.Font(None, 40)
play_text = font.render("Play", True, (200, 200, 220))
wait = 0

while not close_game:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            close_game = True
    root.fill((220, 230, 230))
    player.animate()
    player.reset()
    if wait == 0:
        r = random.randint(0, 255)
        g = random.randint(0, 255)
        b = random.randint(0, 255)
        wait = 20
    else:
        wait -= 1
    pygame.draw.rect(root, (r, g, b), button_rect, border_radius = 15)
    pygame.draw.rect(root, (200, 200, 200), [button_rect.x, button_rect.y, button_rect.w, button_rect.h], 6, border_radius = 15)
    root.blit(play_text, (button_rect.x + 140, button_rect.y + 40))
    pygame.display.update()
    clock.tick(60)