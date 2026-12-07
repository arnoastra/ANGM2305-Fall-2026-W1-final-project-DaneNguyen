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

    self.HOLE_1 = pygame.transform.scale(pygame.image.load('assets/images/hole.png'), (150, 150))
    self.HOLE_1.set_colorkey((255, 255, 255))
    self.HOLE_2 = self.HOLE_1.copy()
    self.HOLE_3 = self.HOLE_1.copy()
    self.HOLE_4 = self.HOLE_1.copy()
    self.HOLE_5 = self.HOLE_1.copy()
    self.HOLE_6 = self.HOLE_1.copy()
    self.HOLE_7 = self.HOLE_1.copy()
    self.HOLE_8 = self.HOLE_1.copy()
    self.HOLE_9 = self.HOLE_1.copy()
    self.ALIVE_MOLE = pygame.transform.scale(pygame.image.load('assets/images/mole.png'), (100, 100))
    self.ALIVE_MOLE.set_colorkey((255, 255, 255))
    self.BEATEN_MOLE = pygame.transform.scale(pygame.image.load('assets/images/mole_hit.png'), (100, 100))
    self.BEATEN_MOLE.set_colorkey((0,0,0))
    self.ALIVE_GOODMOLE = pygame.transform.scale(pygame.image.load('assets/images/goodmole.png'), (100, 100))
    self.ALIVE_GOODMOLE.set_colorkey((0, 0, 255))
    self.BEATEN_GOODMOLE = pygame.transform.scale(pygame.image.load('assets/images/goodmole_hit.png'), (100, 100))
    self.BEATEN_GOODMOLE.set_colorkey((0,0,0))
    self.ALIVE_BADMOLE = pygame.transform.scale(pygame.image.load('assets/images/badmole.png'), (100, 100))
    self.ALIVE_BADMOLE.set_colorkey((255, 255, 255))
    self.BEATEN_BADMOLE = pygame.transform.scale(pygame.image.load('assets/images/badmole_hit.png'), (100, 100))
    self.BEATEN_BADMOLE.set_colorkey((0,0,0))
    self.MALLET_IMAGE = pygame.transform.scale(pygame.image.load('assets/images/mallet.png'), (100, 150))
    self.MALLET_IMAGE.set_colorkey((255, 255, 255))
    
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