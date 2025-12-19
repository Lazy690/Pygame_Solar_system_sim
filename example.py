import pygame

pygame.init()
screen = pygame.display.set_mode((800, 600))
clock = pygame.time.Clock()

class Camera2D:
    def __init__(self, width, height):
        self.width, self.height = width, height
        self.x, self.y = 0, 0
        self.zoom = 1.0

    def world_to_screen(self, world_pos):
        wx, wy = world_pos
        sx = (wx - self.x) * self.zoom + self.width // 2
        sy = (wy - self.y) * self.zoom + self.height // 2
        return sx, sy

class GameObject:
    def __init__(self, x, y, color, size):
        self.x, self.y = x, y
        self.color = color
        self.size = size

    def draw(self, screen, camera):
        pos = camera.world_to_screen((self.x, self.y))
        pygame.draw.circle(screen, self.color, (int(pos[0]), int(pos[1])), int(self.size * camera.zoom))

camera = Camera2D(800, 600)
objects = [GameObject(x*100, y*100, (255,0,0), 20) for x in range(-5, 6) for y in range(-5, 6)]

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.MOUSEWHEEL:
            camera.zoom *= 1.1 if event.y > 0 else 0.9
            camera.zoom = max(0.1, min(camera.zoom, 5))

    keys = pygame.key.get_pressed()
    speed = 5 / camera.zoom
    if keys[pygame.K_w]: camera.y -= speed
    if keys[pygame.K_s]: camera.y += speed
    if keys[pygame.K_a]: camera.x -= speed
    if keys[pygame.K_d]: camera.x += speed

    screen.fill((30, 30, 30))
    for obj in objects:
        obj.draw(screen, camera)

    pygame.display.flip()
    clock.tick(60)
