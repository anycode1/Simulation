import pygame as pg
import random
pg.init()

WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
GRAY = (128, 128, 128)

HEIGHT = 600
WIDTH = 900
MARGIN = 20
GRAVITY = (0, 0.1)

class Point:
    def __init__(self, coordinates, size=1, color=WHITE, speed=(0, 0)):
        self.x, self.y = coordinates
        self.vx, self.vy = speed
        self.size = size
        self.color = color

    def draw(self, screen):
        pg.draw.circle(screen, self.color, (self.x, self.y), self.size)

    def acc(self, a):
        ax, ay = a
        self.vx += ax
        self.vy += ay
    
    def move(self, v):
        vx, vy = v
        self.x += vx
        self.y += vy

class Wall:
    def __init__(self, start, end, thickness = 2, color=GRAY):
        self.start = start
        self.end = end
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
            point.move((point.vx, point.vy))
    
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
        wallvect = [wall.end[0]-wall.start[0], wall.end[1]-wall.start[1]]


canvas = Canvas()
simulation = Physics()
simulation.addWall((MARGIN, MARGIN), (MARGIN, HEIGHT-MARGIN))
simulation.addWall((MARGIN, MARGIN), (WIDTH-MARGIN, MARGIN))
simulation.addWall((MARGIN, HEIGHT-MARGIN), (WIDTH-MARGIN, HEIGHT-MARGIN))
simulation.addWall((WIDTH-MARGIN, MARGIN), (WIDTH-MARGIN, HEIGHT-MARGIN))
simulation.run()