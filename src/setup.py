from typing import Literal

from .config import (CORNER, WALL_H, WALL_V, WIDTH, HEIGHT, ENEMY_ROWS,
                     ENEMY_COLS, ENEMY, ENEMY_STEP_EVERY)


class Arena:
    def __init__(self):
        self.width = WIDTH
        self.height = HEIGHT

    @property
    def min_x(self): return 1

    @property
    def max_x(self): return self.width-2

    def make_border(self, dir_: Literal['v', 'h']):
        if dir_ == 'h':
            return CORNER + WALL_H * (self.width - 1) + CORNER
        elif dir_ == 'v':
            return WALL_H * self.height-1

    def draw_border(self, stdscr):
        # Top
        stdscr.addstr(0, 0, CORNER + WALL_H * (self.width - 2) + CORNER)

        # Bottom
        stdscr.addstr(self.height - 1, 0,
                      CORNER + WALL_H * (self.width - 2) + CORNER)

        # Sides
        for y in range(1, self.height - 1):
            stdscr.addstr(y, 0, WALL_V)
            stdscr.addstr(y, self.width - 1, WALL_V)


class Sprite:
    def __init__(self, x: int, y: int, sprite: str, alive: bool = True):
        self.sprite = sprite
        self.x = x
        self.y = y

    def move(self, axis: Literal["x", "y"], delta: int):
        value = getattr(self, axis)
        setattr(self, axis, value + delta)

    def draw(self, stdscr):
        h, w = stdscr.getmaxyx()
        if 0 <= self.y < h and 0 <= self.x < w:
            stdscr.addstr(self.y, self.x, self.sprite)


class EnemyGrid:
    def __init__(self, y: int = (HEIGHT-2)):
        self.y = y
        self.delay = ENEMY_STEP_EVERY
        self.delta = 1
        self.grid = self.make_grid()
        return

    def make_grid(self):
        """
        you only need to make the grid once!

        just update its positions every redraw

        and change sprites for whatever reason
        """
        grid = []
        for r in range(1, (ENEMY_ROWS+1)):
            row = []
            for c in range(ENEMY_COLS):
                if (c+1) % 2 == 0:
                    row.append(Sprite(1 + c, r, ENEMY))
                else:
                    row.append(Sprite(1 + c, r, " "))
            grid.append(row)
        return grid

    def check_dir(self, arena: Arena):
        """
        switches direction one frame early!
        """
        leftmost = self.grid[0][0].x
        rightmost = self.grid[0][-1].x

        next_left = leftmost + self.delta
        next_right = rightmost + self.delta

        if next_left < arena.min_x or next_right > arena.max_x:
            self.delta *= -1

    def move(self, axis: Literal["x", "y"] = 'x'):
        for r in self.grid:
            for e in r:
                e.move(axis, self.delta)

    def draw_grid(self, stdscr):
        for row in self.grid:
            for e in row:
                e.draw(stdscr)
