import pygame
from pathlib import Path
import random

WIDTH, HEIGHT = 700, 800
FPS = 60

ROOT = Path(__file__).resolve().parent.parent
IMAGE_DIR = ROOT/"assets"/"images"

def load_image(filename, size):
    path = IMAGE_DIR / filename

    image = pygame.image.load(str(path)).convert_alpha()

    bounds = image.get_bounding_rect()
    image = image.subsurface(bounds).copy()

    image = pygame.transform.smoothscale(image, size)

    return image


def main ():
    pygame.init()
    pygame.display.set_caption("Whack A Mole")
    screen = pygame.display.set_mode((700,800))

    running = True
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