import pygame, random
from circleshape import CircleShape
from constants import LINE_WIDTH, ASTEROID_MIN_RADIUS
from logger import log_event

class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)

    def draw(self, screen):
        #print("Asteroid draw, pos =", self.position, "radius =", self.radius)
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)

    def update(self, dt):
        self.position += self.velocity * dt
        #print("Asteroid update, pos =", self.position)

    def split(self, screen):
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        else:
            log_event("asteroid_split")
            first_new_vector = self.velocity.rotate(random.uniform(20, 50))
            second_new_vector = self.velocity.rotate(random.uniform(-20, -50))
            new_radius = self.radius - ASTEROID_MIN_RADIUS

            first_new_asteroid = Asteroid(self.position.x, self.position.y, new_radius)
            second_new_asteroid = Asteroid(self.position.x, self.position.y, new_radius)

            first_new_asteroid.velocity = first_new_vector * 1.2
            second_new_asteroid.velocity = second_new_vector

            first_new_asteroid.draw(screen)
            second_new_asteroid.draw(screen)
