# Characters
WALL_H = "-"
WALL_V = "|"
CORNER = "+"
ENEMY = "W"
PLAYER = "A"
EMPTY = " "
SHOT = "*"

# Game dimensions (including walls)
HEIGHT = 20
WIDTH = 50

# Enemy formation
ENEMY_ROWS = 3
ENEMY_COLS = 10
ENEMY_TOP = 2           # y position of first enemy row
ENEMY_LEFT = 5          # x position of first enemy col
ENEMY_X_SPACING = 2     # horizontal spacing between enemies
ENEMY_Y_SPACING = 1     # vertical spacing between enemies
ENEMY_VALUE = 100

# Movement timing
FRAME_DELAY = 0.03      # seconds per frame (controls smoothness)
ENEMY_STEP_EVERY = 10    # move enemies every N frames (slower than player)
PLAYER_SPEED = 3

SHOT_MAX = 5
SHOT_DELAY = 2
SHOT_SPEED = 1
