import random
import pygame

pygame.init()

screen_width = 1024
screen_height = 576
screen = pygame.display.set_mode((screen_width, screen_height))
pygame.display.set_caption("Freaky Bird")

done = False
clock = pygame.time.Clock()

background = pygame.image.load('images/background_and_road.png')
sprite = pygame.image.load('images/sprite.png')
dol1 = pygame.image.load('images/dol1.png')
dol2 = pygame.image.load('images/dol2.png')
dol3 = pygame.image.load('images/dol3.png')
gora1 = pygame.image.load('images/gora1.png')
gora2 = pygame.image.load('images/gora2.png')
gora3 = pygame.image.load('images/gora3.png')

dol = [dol1, dol2, dol3]
gora = [gora1, gora2, gora3]

bird_x = 150
bird_y = 250
bird_velocity_y = 0
gravity = 0.4
jump_strength = -6.5

pipe_speed = 3.5
pipe_distance = 320
ground_level = 483

pipes = []


def create_pipe_pair(x_pos):
    while True:
        top_idx = random.randint(0, 2)
        bottom_idx = random.randint(0, 2)

        if top_idx == 0:
            top_size = "duzy"
        elif top_idx == 2:
            top_size = "sredni"
        else:
            top_size = "maly"

        if bottom_idx == 0:
            bottom_size = "duzy"
        elif bottom_idx == 2:
            bottom_size = "sredni"
        else:
            bottom_size = "maly"

        if not ((top_size == "duzy" and bottom_size == "sredni") or
                (top_size == "sredni" and bottom_size == "duzy") or
                (top_size == "duzy" and bottom_size == "duzy")):
            break

    top_img = gora[top_idx]
    bottom_img = dol[bottom_idx]

    top_rect = top_img.get_rect(topleft=(x_pos, 0))
    bottom_rect = bottom_img.get_rect(topleft=(x_pos, screen_height - bottom_img.get_height() - 93))

    return {
        "x": x_pos,
        "top_img": top_img,
        "bottom_img": bottom_img,
        "top_rect": top_rect,
        "bottom_rect": bottom_rect,
        "scored": False
    }


for i in range(4):
    pipes.append(create_pipe_pair(600 + i * pipe_distance))

counter = 0
font = pygame.font.SysFont("Arial", 32)

while not done:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            done = True
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_UP:
                bird_velocity_y = jump_strength

    bird_velocity_y += gravity
    bird_y += bird_velocity_y

    bird_rect = pygame.Rect(bird_x + 5, bird_y + 5, sprite.get_width() - 10, sprite.get_height() - 10)

    if bird_y > ground_level or bird_y < 0:
        bird_y = 250
        bird_velocity_y = 0
        counter = 0
        pipes = []
        for i in range(4):
            pipes.append(create_pipe_pair(600 + i * pipe_distance))

    for pipe in pipes:
        pipe["x"] -= pipe_speed
        pipe["top_rect"].x = pipe["x"]
        pipe["bottom_rect"].x = pipe["x"]

        if bird_rect.colliderect(pipe["top_rect"]) or bird_rect.colliderect(pipe["bottom_rect"]):
            bird_y = 250
            bird_velocity_y = 0
            counter = 0
            pipes = []
            for i in range(4):
                pipes.append(create_pipe_pair(600 + i * pipe_distance))
            break

        if not pipe["scored"] and pipe["x"] + pipe["top_img"].get_width() < bird_x:
            counter += 1
            pipe["scored"] = True

    if len(pipes) > 0 and pipes[0]["x"] < -100:
        pipes.pop(0)
        new_x = pipes[-1]["x"] + pipe_distance
        pipes.append(create_pipe_pair(new_x))

    screen.blit(background, (0, 0))

    for pipe in pipes:
        screen.blit(pipe["top_img"], pipe["top_rect"])
        screen.blit(pipe["bottom_img"], pipe["bottom_rect"])

    screen.blit(sprite, (bird_x, bird_y))

    text = font.render(str(counter), True, (255, 255, 255))
    text_rect = text.get_rect(center=(screen_width // 2, 40))
    screen.blit(text, text_rect)

    clock.tick(60)
    pygame.display.update()

pygame.quit()