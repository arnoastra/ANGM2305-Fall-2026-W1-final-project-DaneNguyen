import pygame
import random



def main ():
    pygame.init()
    pygame.display.set_caption("Whack A Mole")
    screen = pygame.display.set_mode((700,800))

    running = True
    while running:
        for event in pygame.event.get():
            if event.type ==pygame.QUIT:
                running = False
    pygame.quit()



if __name__ == "__main__":
    main()