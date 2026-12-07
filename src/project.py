import pygame
import random

WIDTH, HEIGHT = 700, 800
WIN = pygame.display.set_mode((WIDTH, HEIGHT))

def main ():
    pygame.init()
    pygame.display.set_caption("Whack A Mole")
    screen = pygame.display.set_mode((700,800))

    running = True
    FPS = 60
    clock = pygame.time.Clock()

    def redraw_window():
        screen.fill((0,50,0))
        pygame.display.update()

    while running:
        clock.tick(FPS)
        redraw_window()
        for event in pygame.event.get():
            if event.type ==pygame.QUIT:
                running = False
    pygame.quit()



if __name__ == "__main__":
    main()