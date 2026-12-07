import pygame
import random



def main ():
    pygame.init()
    pygame.display.set_caption("Whack A Mole")
    screen = pygame.display.set_mode((700,800))

    def __init__(self):
        self.FPS = 60
        self.clock = pygame.time.Clock()
        self.run = True
    
    def game_display(self):
        self.clock.tick(self.FPS)
    running = True
    while running:
        for event in pygame.event.get():
            if event.type ==pygame.QUIT:
                running = False
    pygame.quit()



if __name__ == "__main__":
    main()