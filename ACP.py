import pygame

pygame.init()
screen_width = 500
screen_height = 500
screen = pygame.display.set_mode((screen_width, screen_height))

pygame.display.set_caption("My first game screen")

grey = (58, 58, 58)

img = pygame.image.load('cat_img.jpg')
img = pygame.transform.scale(img, (300, 300))

img_x = (screen_width - 300) // 2
img_y = (screen_height - 300) // 2

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    screen.fill(grey)

    screen.blit(img, (img_x, img_y))

    pygame.display.flip()

pygame.quit()