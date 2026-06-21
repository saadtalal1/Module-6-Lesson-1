import pygame
pygame.init()
screen=pygame.display.set_mode((500,500))
background_image=pygame.transformation.scale(
    pygame.image.load("backg_image.jpg").convert(),
    (500,500)

done=True
while done:
    for event in pygame.event.get():
        if event.type==pygame.QUIT:
            pygame.quit()




    pygame.display.flip()
