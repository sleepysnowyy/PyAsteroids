from pygame.time import Clock
from constants import *
import pygame
from logger import log_state
from player import Player


def main():
    # init the game
    pygame.init()

    # create groups for game objects
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    Player.containers = (updatable, drawable)

    # init game objects
    player = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)

    # init envriment variables like screen, clock, detatime
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    clock = pygame.time.Clock()
    dt = 0

    # introduction text
    print(
        "Starting Asteroids!\n"
        + f"Screen width: {SCREEN_WIDTH}\n"
        + f"Screen height: {SCREEN_HEIGHT}"
    )

    # game loop starts
    while True:
        log_state()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return

        # set up screen
        screen.fill("black")

        # update game objects
        updatable.update(dt)
        for member in drawable:
            member.draw(screen)

        # get detatime and flip screen
        dt = clock.tick(60.0) / 1000
        pygame.display.flip()  # must be called last


if __name__ == "__main__":
    main()
