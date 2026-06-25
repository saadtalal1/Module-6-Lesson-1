import pygame
pygame.init()
window=pygame.display.set_mode((500,500))
white=(225,225,225)
cat_image=pygame.transform.scale(pygame.image.load("cat_img.jpg").convert_alpha(),(200,200))
running=True
while running:
    for event in pygame.event.get():
        if event.type==pygame.QUIT:
            running=False
            pygame.quit()
    window.fill(white)
    pygame.display.flip()
pygame.quit()


