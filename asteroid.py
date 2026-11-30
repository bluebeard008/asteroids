from tkinter.constants import CENTER
from logger import log_state, log_event
from circleshape import CircleShape
from constants import ASTEROID_MIN_RADIUS, LINE_WIDTH

import pygame
import random

class Asteroid(CircleShape):
    def __init__(self, x: float, y: float, radius: float) -> None:
        super().__init__(x, y, radius)
        self.asteroid_split = pygame.mixer.Sound("split.mp3")

    def draw(self, screen: pygame.Surface) -> None:
        pygame.draw.circle(screen,"white",self.position,self.radius,LINE_WIDTH)

    def update(self, dt):
        self.position += self.velocity * dt

    def split(self):
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        else:
            log_event("asteroid_split")
            random_angle = random.uniform(20,50)
            asteroid_1_angle = self.velocity.rotate(random_angle)
            asteroid_2_angle = self.velocity.rotate(-random_angle)
            new_radius = self.radius - ASTEROID_MIN_RADIUS
            asteroid_1 = Asteroid(self.position.x,self.position.y,new_radius)
            asteroid_2 = Asteroid(self.position.x,self.position.y,new_radius)
            asteroid_1.velocity = asteroid_1_angle * 1.2
            asteroid_2.velocity = asteroid_2_angle * 1.2
            self.asteroid_split.play()
