from pygame.time import Clock
from constants import *
import pygame
from logger import log_state


def main():
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    clock = pygame.time.Clock()
    dt = 0

    print(
        "Starting Asteroids!\n"
        + f"Screen width: {SCREEN_WIDTH}\n"
        + f"Screen height: {SCREEN_HEIGHT}"
    )
    while True:
        log_state()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return

        screen.fill("black")

        dt = clock.tick(60.0) / 1000
        pygame.display.flip()  # must be called last


if __name__ == "__main__":
    main()
