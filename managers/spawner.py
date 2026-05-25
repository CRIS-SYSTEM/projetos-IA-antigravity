import random
from settings import (
    SPAWN_INTERVAL_MS, SPAWN_INTERVAL_MIN,
    SCORE_PER_TIER, INTERVAL_STEP, SPEED_STEP,
    ASTEROID_SPEED_MIN, ASTEROID_SPEED_MAX, ASTEROID_SPEED_CAP,
)
from entities.asteroid import Asteroid


class Spawner:
    """Generates asteroids; difficulty scales with the player's score."""

    def __init__(self) -> None:
        self._last_spawn  = 0
        self._last_tier   = 0   # last score tier applied

    def _current_interval(self, score: int) -> int:
        tier = score // SCORE_PER_TIER
        interval = SPAWN_INTERVAL_MS - tier * INTERVAL_STEP
        return max(SPAWN_INTERVAL_MIN, interval)

    def _current_speed_range(self, score: int) -> tuple[float, float]:
        tier  = score // SCORE_PER_TIER
        s_min = min(ASTEROID_SPEED_MIN + tier * SPEED_STEP, ASTEROID_SPEED_CAP - 0.5)
        s_max = min(ASTEROID_SPEED_MAX + tier * SPEED_STEP, ASTEROID_SPEED_CAP)
        return s_min, s_max

    def update(self, now: int, score: int, asteroids: list) -> None:
        interval = self._current_interval(score)

        if now - self._last_spawn >= interval:
            self._last_spawn = now
            speed_min, speed_max = self._current_speed_range(score)
            asteroids.append(Asteroid(speed_min, speed_max))

