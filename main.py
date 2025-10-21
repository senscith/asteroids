import pygame
from constants import *

def main():
    pygame.init()
    print("Starting Asteroids!")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    clock = pygame.time.Clock()
    dt = 0
    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return

        # Drawing operations here (e.g., screen.fill(), blitting images)
        screen.fill("black")

        pygame.display.flip() # Updates the entire screen
        dt = clock.tick(60)/1000

#def screen_start():


if __name__ == "__main__":
    main()
