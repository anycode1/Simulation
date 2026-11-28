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

    def run(self):
        running = True
        while running:
            for event in pg.event.get():
                if event.type == pg.QUIT:
                    running = False
                elif event.type == pg.MOUSEBUTTONDOWN:
                    self.addPoint(event.pos)

            self.accPoints()
            self.movePoints()
            canvas.draw()
            self.clock.tick(60)

        pg.quit()

    def bounce(self, point, wall):
        wallVect = wall.end - wall.start
        nWallVect = wallVect.normalize()


canvas = Canvas()
simulation = Physics()
simulation.addWall((MARGIN, MARGIN), (MARGIN, HEIGHT-MARGIN))
simulation.addWall((MARGIN, MARGIN), (WIDTH-MARGIN, MARGIN))
simulation.addWall((MARGIN, HEIGHT-MARGIN), (WIDTH-MARGIN, HEIGHT-MARGIN))
simulation.addWall((WIDTH-MARGIN, MARGIN), (WIDTH-MARGIN, HEIGHT-MARGIN))
simulation.run()
