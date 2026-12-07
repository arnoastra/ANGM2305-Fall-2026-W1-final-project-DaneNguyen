import pygame
import random



def main ():
    pygame.init()
    pygame.display.set_caption("Whack A Mole")
    screen = pygame.display.set_mode((700,800))

    running = True
    FPS = 60
    clock = pygame.time.Clock()

    def redraw_window():
        pygame.display.update()
        
    while running:
        clock.tick(FPS)

        for event in pygame.event.get():
            if event.type ==pygame.QUIT:
                running = False
    pygame.quit()



if __name__ == "__main__":
    main()