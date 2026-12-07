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


def load_images():
    images = {
        "hole": load_image("hole.png", (150, 48)),

        "mole": load_image("mole.png", (90, 90)),
        "mole_hit": load_image("mole_hit.png", (90, 90)),

        "goodmole": load_image("goodmole.png", (90, 90)),
        "goodmole_hit": load_image("goodmole_hit.png", (90, 90)),

        "badmole": load_image("badmole.png", (90, 90)),
        "badmole_hit": load_image("badmole_hit.png", (90, 90)),

        "mallet": load_image("mallet.png", (75, 90)),
    }

    return images

def create_holes(images):
    holes = []

    columns = [130, 350, 570]
    rows = [200, 400, 600]

    for row in rows:
        for column in columns:
            hole_image = images["hole"]
            hole_rect = hole_image.get_rect(
                center=(column, row + 25)
            )

            holes.append({
                "rect": hole_rect,
                "mole_type": None,
                "hit": False,
                "hit_timer": 0,
            })

    return holes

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