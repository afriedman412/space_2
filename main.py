import curses
import time
from src.setup import Arena, EnemyGrid, Sprite
from src.config import HEIGHT, WIDTH, FRAME_DELAY, PLAYER


def main(stdscr):
    curses.curs_set(0)
    stdscr.nodelay(True)      # non-blocking input
    stdscr.keypad(True)       # enable arrow keys
    stdscr.timeout(0)
    frame = 0

    term_h, term_w = stdscr.getmaxyx()

    if term_h < HEIGHT or term_w < WIDTH:
        stdscr.erase()
        stdscr.addstr(
            0, 0, f"Terminal too small. Need {WIDTH}x{HEIGHT}, have {term_w}x{term_h}")
        stdscr.refresh()
        time.sleep(2)
        return

    arena = Arena()
    enemy_grid = EnemyGrid()
    player = Sprite(WIDTH // 2, HEIGHT - 2, PLAYER)

    while True:
        key = stdscr.getch()
        if key in (ord('q'), ord('Q')):
            break

        if key in (curses.KEY_LEFT, ord('a'), ord('A')):
            if player.x > 1:
                player.move('x', -1)
        elif key in (curses.KEY_RIGHT, ord('d'), ord('D')):
            if player.x < arena.max_x:
                player.move('x', 1)

        if frame % enemy_grid.delay == 0:
            enemy_grid.check_dir(arena)
            enemy_grid.move()

        stdscr.erase()
        arena.draw_border(stdscr)
        enemy_grid.draw_grid(stdscr)
        player.draw(stdscr)

        # Small HUD
        stdscr.addstr(arena.height, 0, "←/→ or a/d to move | q to quit")

        # ---- Timing ----
        frame += 1
        time.sleep(FRAME_DELAY)


if __name__ == "__main__":
    curses.wrapper(main)
