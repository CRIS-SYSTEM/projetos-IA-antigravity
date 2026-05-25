import pygame
import random
import math
from settings import (
    WIDTH,
    ASTEROID_SPEED_MIN, ASTEROID_SPEED_MAX,
    ASTEROID_SIZE_MIN,  ASTEROID_SIZE_MAX,
    ASTEROID_POINTS,
    WHITE, DARK_GREY,
)


class Asteroid:
    def __init__(
        self,
        speed_min: float = ASTEROID_SPEED_MIN,
        speed_max: float = ASTEROID_SPEED_MAX,
    ) -> None:
        self.radius = random.randint(ASTEROID_SIZE_MIN, ASTEROID_SIZE_MAX)
        self.x      = random.randint(self.radius, WIDTH - self.radius)
        self.y      = -self.radius
        self.speed  = random.uniform(speed_min, speed_max)
        self.alive  = True
        self.angle  = 0
        self.spin   = random.uniform(-1.5, 1.5)

        # Pre-compute a random irregular polygon (unit circle, scaled later)
        self._shape = self._make_shape()

    # ── Private ──────────────────────────────────────────────────────────────

    def _make_shape(self) -> list[tuple[float, float]]:
        pts = []
        for i in range(ASTEROID_POINTS):
            a   = (2 * math.pi / ASTEROID_POINTS) * i
            jag = random.uniform(0.65, 1.0)          # jagged radius factor
            pts.append((math.cos(a) * jag, math.sin(a) * jag))
        return pts

    def _rotated_points(self) -> list[tuple[float, float]]:
        rad = math.radians(self.angle)
        cos_a, sin_a = math.cos(rad), math.sin(rad)
        result = []
        for px, py in self._shape:
            rx = px * cos_a - py * sin_a
            ry = px * sin_a + py * cos_a
            result.append((self.x + rx * self.radius,
                           self.y + ry * self.radius))
        return result

    # ── Public ───────────────────────────────────────────────────────────────

    @property
    def rect(self) -> pygame.Rect:
        """Bounding box used for collision detection."""
        r = int(self.radius * 0.8)
        return pygame.Rect(self.x - r, self.y - r, r * 2, r * 2)

    def update(self) -> None:
        self.y     += self.speed
        self.angle  = (self.angle + self.spin) % 360

    def draw(self, surface: pygame.Surface) -> None:
        pts = self._rotated_points()
        # Dark fill
        pygame.draw.polygon(surface, DARK_GREY, pts)
        # Bright outline — Atari wireframe look
        pygame.draw.polygon(surface, WHITE, pts, 2)
