from constants import *
import pygame
import sys
from logger import log_state
from logger import log_event
from player import Player
from asteroid import Asteroid
from asteroidfield import AsteroidField
from shot import Shot


def main():
    # init the game
    pygame.init()

    # create groups for game objects
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()

    Player.containers = (updatable, drawable)
    Asteroid.containers = (asteroids, updatable, drawable)
    AsteroidField.containers = updatable
    Shot.containers = (updatable, drawable, shots)

    # init game objects
    player = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)
    asteroid_field = AsteroidField()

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

        # check collisons
        for asteroid in asteroids:
            if asteroid.collides_with(player) is True:
                log_event("player_hit")
                print("Game over!")
                sys.exit()

        for asteroid in asteroids:
            for shot in shots:
                if shot.collides_with(asteroid) is True:
                    log_event("asteroid_shot")
                    shot.kill()
                    asteroid.split()

        # get detatime and flip screen
        dt = clock.tick(60.0) / 1000
        pygame.display.flip()  # must be called last


if __name__ == "__main__":
    main()
