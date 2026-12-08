import pygame
from pathlib import Path
import random

# Game window dimensions and frame rate
WIDTH, HEIGHT = 700, 800
FPS = 60

# Locate my assets for images and sound 
ROOT = Path(__file__).resolve().parent.parent
IMAGE_DIR = ROOT/"assets"/"images"
SOUND_DIR = ROOT/"assets"/"sounds"

#Load, crop, and resize my image assets.
def load_image(filename, size):
    path = IMAGE_DIR / filename

    # Preserve PNG transparency so sprites can blend into the background
    image = pygame.image.load(str(path)).convert_alpha()

    # Remove extra transparent space before resizing the sprite
    bounds = image.get_bounding_rect()
    image = image.subsurface(bounds).copy()

    image = pygame.transform.smoothscale(image, size)

    return image


# Load the hole, mallet, and my mole, good mole, bad mole, and the versions of the moles getting hit.
def load_images():
    images = {
        "hole": load_image("hole.png", (150, 48)),

        "mole": load_image("mole.png", (90, 90)),
        "mole_hit": load_image("mole_hit.png", (90, 90)),

        "goodmole": load_image("goodmole.png", (90, 90)),
        "goodmole_hit": load_image("goodmole_hit.png", (90, 90)),

        "badmole": load_image("badmole.png", (90, 90)),
        "badmole_hit": load_image("badmole_hit.png", (90, 90)),

        "mallet": load_image("mallet.png", (75, 90)),}

    return images

# Match my sound effects for each mole getting hit.
def load_sounds():
    sounds = {"mole": pygame.mixer.Sound(str(SOUND_DIR / "mole_sound.mp3")),
              "goodmole": pygame.mixer.Sound(str(SOUND_DIR / "goodmole_sound.mp3")),
              "badmole": pygame.mixer.Sound(str(SOUND_DIR / "badmole_sound.mp3"))}

    return sounds

# Create a 3x3 grid of holes for the game window.
def create_holes(images):
    holes = []

    columns = [130, 350, 570]
    rows = [200, 400, 600]

    for row in rows:
        for column in columns:
            hole_image = images["hole"]
            hole_rect = hole_image.get_rect(center=(column, row + 25))

            # Store the position and current state of each mole.
            holes.append({"rect": hole_rect, "mole_type": None, "hit": False, "hit_timer": 0, "spawn_time": 0,})

    return holes

# Spawn a random mole in one of the empty holes.
def spawn_mole(holes):
    available_holes = [hole for hole in holes if hole["mole_type"] is None]

    # Skip spawning if every hole is occupied with a mole.
    if not available_holes:
        return

    hole = random.choice(available_holes)

    # Regular, good, and bad mole has a 45%, 20%, and 35% chance of spawning.
    mole_type = random.choices(
        ["mole", "goodmole", "badmole"], weights=[45, 20, 35])[0]

    hole["mole_type"] = mole_type
    hole["hit"] = False
    hole["hit_timer"] = 0
    hole["spawn_time"] = pygame.time.get_ticks()
    hole["lifetime"] = random.randint(1200,2500)

# Draw the title, instructions, mole sprites, and their point values.
def draw_start_menu(screen, images, font):
    screen.fill((0, 120, 20))
    title_font = pygame.font.Font(None, 85)
    title_text = title_font.render("Whack A Mole!", True, (255, 255, 255))
    screen.blit(title_text, title_text.get_rect(center=(WIDTH // 2, 120)))

    instructions = font.render("Let's get whacky! Get as many points as you can!", True, (255, 255, 255))
    screen.blit(instructions, instructions.get_rect(center=(WIDTH // 2, 200)))
    mole_types = [("mole", "Mole: +1 Point"), ("goodmole", "Good Mole: +5 Points"), ("badmole", "Bad Mole: -3 Points")] 
    y = 320

    for mole_name, description in mole_types:
        screen.blit(images[mole_name], images[mole_name].get_rect(center=(150, y)))
        mole_text = font.render(description, True, (255, 255, 255))
        screen.blit(mole_text,mole_text.get_rect(midleft=(230, y))) 
        y += 120

    start_text = font.render("Press SPACE to Start", True, (255, 255, 255))
    screen.blit(start_text, start_text.get_rect(center=(WIDTH // 2, 720)))
    pygame.display.flip()

# Draw the gameplay screen, HUD, mallets, and Game Over screen.
def redraw_window(screen, images, holes, mouse_pos, score, font, time_left, game_over):
    screen.fill((0, 120, 20))
    score_text = font.render(f"Score: {score}",True,(255, 255, 255))
    timer_text = font.render(f"Time: {time_left}", True,(255, 255, 255))

    screen.blit(timer_text, (550,20))

    screen.blit(score_text, (20, 20))
    for hole in holes:
        x, y = hole["rect"].center

        screen.blit(images["hole"], hole["rect"])

        if hole["mole_type"] is not None:
            if hole["hit"]:
                mole_name = hole["mole_type"] + "_hit"
            else:
                mole_name = hole["mole_type"]

            mole_image = images[mole_name]
            mole_rect = mole_image.get_rect(center=(x, y - 55))
            screen.blit(mole_image, mole_rect)
       

    mallet_rect = images["mallet"].get_rect(center=mouse_pos)
    screen.blit(images["mallet"], mallet_rect)

    if game_over:
        overlay = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 180))
        screen.blit(overlay, (0, 0))
        game_over_font = pygame.font.Font(None, 80)
        game_over_text = game_over_font.render("GAME OVER!", True, (255, 255, 255))
        final_score_text = font.render(f"Final Score:{score}", True, (255, 255, 255))
        screen.blit(game_over_text, game_over_text.get_rect(center=(WIDTH // 2, HEIGHT // 2 - 50)))
        screen.blit(final_score_text, final_score_text.get_rect(center=(WIDTH // 2, HEIGHT // 2 + 30)))

        restart_text = font.render("Press SPACE to Play Again", True, (255, 255, 255))
        screen.blit(restart_text, restart_text.get_rect(center=(WIDTH // 2, HEIGHT // 2 + 100)))

    pygame.display.flip()

# Check for mole hits, play audio feedback, and return the points earned.
def handle_click(holes, mouse_pos, sounds):
    for hole in holes:
        if hole["mole_type"] is None:
            continue

        if hole["hit"]:
            continue

        x, y = hole["rect"].center
        mole_rect = pygame.Rect(x - 45, y - 100, 90, 90)

        if mole_rect.collidepoint(mouse_pos):
            hole["hit"] = True
            hole["hit_timer"] = pygame.time.get_ticks()

            sounds[hole["mole_type"]].play()

            if hole["mole_type"] == "mole":
                return 1
            elif hole["mole_type"] == "goodmole":
                return 5
            elif hole["mole_type"] == "badmole":
                return -3
                
    return 0

# Initialize the game and manage the main gameplay loop.
def main ():
    pygame.init()
    pygame.mixer.init()
    pygame.display.set_caption("Whack A Mole")
    screen = pygame.display.set_mode((WIDTH,HEIGHT))

    clock = pygame.time.Clock()
    images = load_images()

    sounds = load_sounds()
    pygame.mixer.music.load(str(SOUND_DIR / "music.mp3"))
    pygame.mixer.music.set_volume(0.3)
    pygame.mixer.music.play(-1)

    holes = create_holes(images)
    score = 0
    font = pygame.font.Font(None,40)

    GAME_DURATION = 30
    start_time = pygame.time.get_ticks()
    time_left = GAME_DURATION
    game_over = False
    start_menu = True

    pygame.mouse.set_visible(False)

    running = True
    last_spawn = pygame.time.get_ticks()

    SPAWN_DELAY = 1000
    HIT_DISPLAY_TIME = 400
    MIN_SPAWN_DELAY = 500
    MAX_SPAWN_DELAY = 1500
    
    next_spawn_time = pygame.time.get_ticks() + random.randint(MIN_SPAWN_DELAY, MAX_SPAWN_DELAY)

    # Main gameplay loop: update input, timin, game logic, and rendering.
    while running:
        clock.tick(FPS)

        current_time = pygame.time.get_ticks()
        mouse_pos = pygame.mouse.get_pos()

        if not start_menu and not game_over:
            elasped_time = (current_time - start_time) // 1000
            time_left = max(0, GAME_DURATION - elasped_time)

        if time_left ==0: 
            game_over = True

        for event in pygame.event.get():
            if event.type ==pygame.QUIT:
                running = False
            if event.type ==pygame.MOUSEBUTTONDOWN:
                if event.button == 1 and not game_over:
                    points = handle_click(holes, mouse_pos, sounds)
                    score += points
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE:
                    if start_menu or game_over:
                        start_menu = False
                        game_over = False
                    score = 0
                    start_time = current_time
                    time_left = GAME_DURATION
                    game_over = False
                    holes = create_holes(images)
                    next_spawn_time = current_time + random.randint(MIN_SPAWN_DELAY, MAX_SPAWN_DELAY)

        if not start_menu and not game_over and current_time >= next_spawn_time:
            spawn_mole(holes)
            next_spawn_time = current_time + random.randint(MIN_SPAWN_DELAY,MAX_SPAWN_DELAY)


        for hole in holes:
            if hole["mole_type"] is None:
                continue
            if hole["hit"]:
                if current_time - hole["hit_timer"] >= HIT_DISPLAY_TIME:
                    hole["mole_type"] = None
                    hole["hit"] = False
            elif current_time - hole["spawn_time"] >= hole["lifetime"]:
                hole["mole_type"] = None

        if start_menu:
            draw_start_menu(screen, images, font)
        else:
            redraw_window(screen, images, holes, mouse_pos, score, font, time_left, game_over)

    pygame.mouse.set_visible(True)
    pygame.quit()



if __name__ == "__main__":
    main()