from constants import *
import pygame


def main():
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    while True:
        pygame.init()
        screen.fill("black")
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return

        pygame.display.flip()  # must be called last
    print("Starting Asteroids!")
    print(f"Screen width: {SCREEN_WIDTH}\n" + f"Screen height: {SCREEN_HEIGHT}")


if __name__ == "__main__":
    main()
