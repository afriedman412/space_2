import curses
import time
from src.setup import Arena, EnemyGrid, Sprite, Player, Shots
from src.config import HEIGHT, WIDTH, FRAME_DELAY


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
    player = Player(WIDTH // 2, HEIGHT - 2, arena)

    score = 0

    shots = Shots()

    while True:
        key = stdscr.getch()
        if key in (ord('q'), ord('Q')):
            break

        if key in (curses.KEY_LEFT, ord('a'), ord('A')):
            player.move("left")
        elif key in (curses.KEY_RIGHT, ord('d'), ord('D')):
            player.move("right")

        elif key is ord(" "):
            shots.fire(player)

        if frame % enemy_grid.delay == 0:
            enemy_grid.check_dir(arena)
            enemy_grid.move()

        if frame % shots.delay == 0:
            shots.move()

        shots, score = enemy_grid.check_contact(shots, score)

        stdscr.erase()
        arena.draw_border(stdscr)
        enemy_grid.draw_grid(stdscr)
        player.draw(stdscr)
        shots.draw(stdscr)
        stdscr.addstr(arena.height, 0,
                      f"←/→ or a/d to move | q to quit | SCORE: {score}")

        # ---- Timing ----
        frame += 1
        time.sleep(FRAME_DELAY)


if __name__ == "__main__":
    curses.wrapper(main)
