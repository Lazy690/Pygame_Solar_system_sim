import math
import pygame

class Body:
    def __init__(self, screen, color, position, radius, acceleration, orbit_radious, width=0):
        self.screen = screen
        self.color = color
        self.x = position[0]
        self.y = position[1]
        self.positions = []
        self.radius = radius
        self.width = width
        self.angle = 0
        self.orbit_radious = orbit_radious
        self.rotations = 0
        self.year = 0
        self.acceleration = acceleration

class Star(Body):

    def draw_star(self):
        return pygame.draw.circle(self.screen, self.color, (self.x, self.y), self.radius, self.width)

    def get_position(self):
        return (self.x, self.y)
    
class Planet(Body):

    full_rotation = 2 * math.pi

    def draw_planet(self, position):
        return pygame.draw.circle(self.screen, self.color, position, self.radius, self.width)
    
    def orbit_positions(self, center):
        r = self.orbit_radious
        cx = center[0]
        cy = center[1]

        x = cx + r * math.cos(self.angle)
        y = cy + r * math.sin(self.angle)

        return(x, y)

    def trail_line(self, orbit):
        if not len(self.positions) < 2:
        
            for i in range(len(self.positions) - 1):
                start = self.positions[i]
                end = self.positions[i + 1]
                self.draw_trail_line(start, end)
        self.positions.append(orbit)
        if len(self.positions) > 500:
            n = 3
            for i in range(n):
                self.positions.pop(i)

    def draw_trail_line(self, start, end):
        return pygame.draw.line(self.screen, (255,255,255), start, end, 1)
    
    def get_position(self):
        return (self.x, self.y)
    
    def set_angle(self):
        self.angle += self.acceleration

    def check_rotations(self):
        full_rotation =self.__class__.full_rotation 

        while self.angle >= full_rotation:
            self.angle -= full_rotation
            self.rotations += 1
            self.year += 1

    def get_angle(self):
        return self.angle
    def get_year(self):
        return self.year