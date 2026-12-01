from circleshape import CircleShape
from constants import LINE_WIDTH,ASTEROID_MAX_RADIUS,ASTEROID_MIN_RADIUS
import pygame
from logger import log_event
import random

class Asteroid(CircleShape):
    def __init__(self, x: float, y: float, radius: float) -> None:
        super().__init__(x, y, radius)

    def draw(self,screen):
        pygame.draw.circle(screen,"white",self.position,self.radius,LINE_WIDTH)

    def update(self,dt):
           self.position += self.velocity * dt

    def split(self):
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        else:
            log_event("asteroid_split")
            rm = random.uniform(20,50)
            v1 = self.velocity.rotate(rm)
            v2 = self.velocity.rotate(-rm)
            newr = self.radius - ASTEROID_MIN_RADIUS
            a1 = Asteroid(self.position.x,self.position.y,newr)    
            a2 = Asteroid(self.position.x,self.position.y,newr)    
            a1.velocity = v1 * 1.2
            a2.velocity = v2
