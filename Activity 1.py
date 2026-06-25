import pygame
pygame.init()
window=pygame.display.set_mode((800,600))
blue=(0,125,225)
done=True
while done:
    for event in pygame.event.get():
        if event.type==pygame.QUIT:
            done=False
    pygame.draw.rect(window,blue,pygame.Rect(30,30,60,60))
    pygame.draw.circle(window,blue,(300,300),50,3)
    pygame.draw.circle(window,blue,(400,500),50)
    pygame.display.flip()





