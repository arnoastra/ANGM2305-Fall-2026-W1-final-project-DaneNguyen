import pygame
import random



def main ():
    pygame.init()

    screen = pygame.display.set_mode((960,540))

    running = True
    while running:
        for event in pygame.event.get():
            if event.type ==pygame.QUIT:
                running = False
    pygame.quit()



if __name__ == "__main__":
    main()