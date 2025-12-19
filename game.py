import pygame
import math
from classes import Body, Star, Planet
                
pygame.init()

screen = pygame.display.set_mode((1024, 768))

pygame.display.set_caption("Practice game")

clock = pygame.time.Clock()

#stars
sun = Star(screen, (255, 255, 0), (512, 384), 30, 0, 0)
sun_position = sun.get_position()

#planets
mercury = Planet(screen, (169, 169, 169), (512, 384), 2, 0.0415, 40)
venus = Planet(screen, (218, 165, 32), (512, 384), 5, 0.0163, 60)
earth = Planet(screen, (0, 0, 255), (512, 384), 5, 0.01, 80)
mars = Planet(screen, (255,0,0), (512, 384), 3, 0.00532, 100)
jupiter = Planet(screen, (204, 153, 102), (512, 384), 55, 0.005, 180)
saturn = Planet(screen, (210, 180, 140), (512, 384), 46, 0.003, 240)
uranus = Planet(screen, (173, 216, 230), (512, 384), 20, 0.002, 290)
neptune = Planet(screen, (72, 61, 139), (512, 384), 19, 0.0015, 340)



planets = [mercury, venus, earth, mars, jupiter, saturn, uranus, neptune]

def render_planets(planets):

    for planet in planets:
        planet_orbit = planet.orbit_positions(sun_position)
        planet.trail_line(planet_orbit) 
        planet.set_angle()
        planet.check_rotations()
        planet.draw_planet(planet_orbit)

#misilanious
font = pygame.font.SysFont("Arial", 20)

running = True
while running:

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESC:
                running = False
            

    screen.fill((0,0,0))

    sun.draw_star()
    
    
    render_planets(planets)
    
    
    #text
    text_surface = font.render(f"Year: {earth.year}", True, (255,255,255))
    earth_text_position = (50, 50)
    screen.blit(text_surface, earth_text_position)

    pygame.display.flip()

    clock.tick(60)

pygame.quit()
