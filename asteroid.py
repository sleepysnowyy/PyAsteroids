from circleshape import CircleShape
from constants import *
import pygame
from logger import log_event
import random


class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)

    def draw(self, surface):
        pygame.draw.circle(surface, "white", self.position, self.radius, LINE_WIDTH)

    def update(self, dt):
        self.position += self.velocity * dt

    def split(self):
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return

        # calculate args for new asteroid objects for split
        log_event("asteroid_split")
        split_angle = random.uniform(20, 50)
        new_vector_1 = self.velocity.rotate(split_angle)
        new_vector_2 = self.velocity.rotate(-(split_angle))
        new_radius = self.radius - ASTEROID_MIN_RADIUS

        # create new asteroids for split with new values
        new_asteroid_1 = Asteroid(self.position.x, self.position.y, new_radius)
        new_asteroid_2 = Asteroid(self.position.x, self.position.y, new_radius)

        # set movemnt direction for new asteroids
        new_asteroid_1.velocity += new_vector_1 * 1.2
        new_asteroid_2.velocity += new_vector_2 * 1.2
