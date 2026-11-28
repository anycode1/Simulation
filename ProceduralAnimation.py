# Basic Physics Sim!
# Left click to create new point
# Move mouse to a point and click 'w', and at another point to create a new wall between them

# Problem - Points sometimes move through walls

import pygame as pg
import random
pg.init()

WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
GRAY = (128, 128, 128)

HEIGHT = 600
WIDTH = 900
MARGIN = 20
GRAVITY = pg.Vector2(0, 0.1)

class Point:
    def __init__(self, coordinates, size=1, color=WHITE, speed=(0, 0)):
        self.pos = pg.Vector2(coordinates)
        self.velocity = pg.Vector2(speed)
        self.size = size
        self.color = color

    def draw(self, screen):
        pg.draw.circle(screen, self.color, self.pos, self.size)

    def acc(self, a):
        self.velocity += a

    def move(self, v):
        self.pos += v

class Wall:
    def __init__(self, start, end, thickness=2, color=GRAY):
        self.start = pg.Vector2(start)
        self.end = pg.Vector2(end)
        self.color = color
        self.thickness = thickness
        self.wall = self.end - self.start

    def draw(self, screen):
        pg.draw.line(screen, self.color, self.start, self.end, self.thickness)

class Canvas:
    def __init__(self, width=WIDTH, height=HEIGHT):
        self.screen = pg.display.set_mode((width, height))

    def draw(self):
        self.screen.fill(BLACK)

        for point in simulation.points:
            point.draw(self.screen)
        for wall in simulation.walls:
            wall.draw(self.screen)

        pg.display.flip()

class Physics(Canvas):
    def __init__(self):
        self.points = []
        self.walls = []
        self.clock = pg.time.Clock()

    def addPoint(self, coordinates):
        self.points.append(Point(coordinates))

    def addWall(self, start, end):
        self.walls.append(Wall(start, end))

    def accPoints(self):
        for point in self.points:
            point.acc(GRAVITY)

    def movePoints(self):
        for point in self.points:
            point.move(point.velocity)
            for wall in self.walls:
                point.velocity = self.bounce(point, wall)

    def run(self):
        running = True
        new_wall = []
        while running:
            for event in pg.event.get():
                if event.type == pg.QUIT:
                    running = False
                elif event.type == pg.MOUSEBUTTONDOWN:
                    self.addPoint(event.pos)
                elif event.type == pg.KEYDOWN:
                    if event.key == pg.K_w:
                        new_wall.append(pg.mouse.get_pos())
                        if len(new_wall) == 2:
                            self.walls.append(Wall(new_wall[0], new_wall[1]))
                            new_wall = []

            self.accPoints()
            self.movePoints()
            canvas.draw()
            self.clock.tick(60)

        pg.quit()

    def bounce(self, point, wall):
        normal = wall.wall.rotate(90).normalize()
        offset = point.pos - wall.start
        if offset.dot(normal) < 0:
            normal = -normal
        t = offset.dot(wall.wall) / wall.wall.length_squared()
        if abs(offset.dot(normal)) < point.size + wall.thickness and 0 <= t and t <= 1:
            new_velocity = point.velocity - 2*point.velocity.dot(normal) * normal
            return new_velocity
        else:
            return point.velocity

canvas = Canvas()
simulation = Physics()
simulation.addWall((MARGIN, MARGIN), (MARGIN, HEIGHT-MARGIN))
simulation.addWall((MARGIN, MARGIN), (WIDTH-MARGIN, MARGIN))
simulation.addWall((MARGIN, HEIGHT-MARGIN), (WIDTH-MARGIN, HEIGHT-MARGIN))
simulation.addWall((WIDTH-MARGIN, MARGIN), (WIDTH-MARGIN, HEIGHT-MARGIN))
simulation.run()
