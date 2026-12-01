import pygame
from constants import SCREEN_HEIGHT, SCREEN_WIDTH
from logger import log_state,log_event
from player import Player
from asteroid import Asteroid
from asteroidfield import AsteroidField
import sys
from shot import Shot

def main():
    

    pygame.init()

    
    updatable =pygame.sprite.Group()
    drawable =pygame.sprite.Group()
    shots =pygame.sprite.Group()
    
    Player.containers = (updatable,drawable)
    player = Player(x=SCREEN_WIDTH / 2,y = SCREEN_HEIGHT / 2)
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    clock = pygame.time.Clock()
    dt = 0.0
    asteroids = pygame.sprite.Group()
    Asteroid.containers = (asteroids,updatable,drawable)
    AsteroidField.containers = (updatable,)
    Shot.containers = (shots,drawable,updatable)
    af = AsteroidField()
    
    while True:
        
        log_state()
        log_event("asteroid_shot")

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        updatable.update(dt)
        
        print(f"Asteroids: {len(asteroids)}")
        for z in asteroids:
            if player.collides_with(z):
                log_event("player_hit")
                print("Game over!")
                sys.exit()
            for s in shots:
                if s.collides_with(z):
                    s.kill()
                    z.split()
                    break

        screen.fill("black")
        for q in drawable:
            q.draw(screen)        
        
        
        player.draw(screen)
        
        pygame.display.flip()
        dt = clock.tick(60)/1000
        
        # print(dt)
    print(f"Starting Asteroids,Screen width: {SCREEN_WIDTH},Screen height: {SCREEN_HEIGHT}")
    

    

if __name__ == "__main__":
    main()


    