import pygame
import random
from circleshape import CircleShape
from constants import ASTEROID_MIN_RADIUS


class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)

    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position, self.radius, 2)

    def update(self, dt):
        self.position += self.velocity * dt

    def split(self):
        """Split large/medium asteroids into two smaller ones."""
        # Always destroy the current asteroid
        self.kill()

        # Smallest asteroids just disappear
        if self.radius <= ASTEROID_MIN_RADIUS:
            return

        # Random split angle between 20–50 degrees
        random_angle = random.uniform(20, 50)

        # Create two new velocity directions
        vel1 = self.velocity.rotate(random_angle) * 1.2
        vel2 = self.velocity.rotate(-random_angle) * 1.2

        # New radius is smaller
        new_radius = self.radius - ASTEROID_MIN_RADIUS

        # Spawn two new asteroids at the same position
        from asteroid import Asteroid  # local import to avoid circular dependency
        a1 = Asteroid(self.position.x, self.position.y, new_radius)
        a2 = Asteroid(self.position.x, self.position.y, new_radius)

        a1.velocity = vel1
        a2.velocity = vel2
