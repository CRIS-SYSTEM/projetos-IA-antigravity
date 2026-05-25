import pygame
from settings import (
    WIDTH, HEIGHT,
    PLAYER_SPEED, PLAYER_WIDTH, PLAYER_HEIGHT,
    PLAYER_START_X, PLAYER_START_Y,
    BULLET_COOLDOWN,
    GREEN, WHITE, CYAN,
)
from entities.bullet import Bullet


class Player:
    def __init__(self) -> None:
        self.x     = PLAYER_START_X
        self.y     = PLAYER_START_Y
        self.w     = PLAYER_WIDTH
        self.h     = PLAYER_HEIGHT
        self.alive = True

        self._last_shot = 0       # timestamp of last bullet fired

    # ── Properties ───────────────────────────────────────────────────────────

    @property
    def rect(self) -> pygame.Rect:
        return pygame.Rect(
            self.x - self.w // 2,
            self.y - self.h,
            self.w,
            self.h,
        )

    # ── Public ───────────────────────────────────────────────────────────────

    def handle_input(self, keys: pygame.key.ScancodeWrapper) -> None:
        if keys[pygame.K_LEFT]:
            self.x = max(self.w // 2, self.x - PLAYER_SPEED)
        if keys[pygame.K_RIGHT]:
            self.x = min(WIDTH - self.w // 2, self.x + PLAYER_SPEED)

    def try_shoot(self, now: int) -> Bullet | None:
        """Return a Bullet if cooldown has elapsed, else None."""
        if now - self._last_shot >= BULLET_COOLDOWN:
            self._last_shot = now
            return Bullet(self.x, self.y - self.h)
        return None

    def draw(self, surface: pygame.Surface) -> None:
        cx, top = self.x, self.y - self.h

        # Ship body — triangle
        body = [
            (cx,               top),
            (cx - self.w // 2, self.y),
            (cx + self.w // 2, self.y),
        ]
        pygame.draw.polygon(surface, GREEN, body)
        pygame.draw.polygon(surface, WHITE, body, 2)

        # Cockpit window
        cockpit_center = (cx, top + self.h // 3)
        pygame.draw.circle(surface, CYAN, cockpit_center, 5)

        # Engine nozzle
        nozzle = [
            (cx - 8, self.y),
            (cx + 8, self.y),
            (cx,     self.y + 8),
        ]
        pygame.draw.polygon(surface, WHITE, nozzle, 2)

        # Engine glow (simple rect)
        glow = pygame.Rect(cx - 3, self.y, 6, 5)
        pygame.draw.rect(surface, CYAN, glow)
