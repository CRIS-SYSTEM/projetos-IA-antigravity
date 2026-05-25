# ── Screen ──────────────────────────────────────────────────────────────────
WIDTH  = 800
HEIGHT = 600
FPS    = 60
TITLE  = "Asteroid Blaster"

# ── Colors (Atari palette) ───────────────────────────────────────────────────
BLACK      = (0,   0,   0)
WHITE      = (255, 255, 255)
CYAN       = (0,   255, 255)
YELLOW     = (255, 255, 0)
RED        = (255, 50,  50)
GREEN      = (0,   255, 100)
DARK_GREY  = (20,  20,  30)
STAR_COLOR = (180, 180, 200)

# ── Player ───────────────────────────────────────────────────────────────────
PLAYER_SPEED      = 5
PLAYER_WIDTH      = 40
PLAYER_HEIGHT     = 30
PLAYER_START_X    = WIDTH  // 2
PLAYER_START_Y    = HEIGHT - 60
BULLET_COOLDOWN   = 300   # milliseconds

# ── Bullet ───────────────────────────────────────────────────────────────────
BULLET_SPEED  = 9
BULLET_WIDTH  = 4
BULLET_HEIGHT = 12

# ── Asteroid ─────────────────────────────────────────────────────────────────
ASTEROID_SPEED_MIN  = 1.0    # starting min speed
ASTEROID_SPEED_MAX  = 2.5    # starting max speed
ASTEROID_SPEED_CAP  = 7.0    # absolute max speed any asteroid can reach
ASTEROID_SIZE_MIN   = 20
ASTEROID_SIZE_MAX   = 45
ASTEROID_POINTS     = 7      # polygon vertices

# ── Spawner (difficulty scales with score) ───────────────────────────────────
SPAWN_INTERVAL_MS    = 2200   # initial spawn gap (ms)
SPAWN_INTERVAL_MIN   = 600    # fastest spawn rate (ms)
# Every SCORE_PER_TIER points the interval drops by INTERVAL_STEP
SCORE_PER_TIER       = 5      # points needed to increase difficulty
INTERVAL_STEP        = 120    # ms to reduce from interval each tier
SPEED_STEP           = 0.25   # added to asteroid speed range per tier
