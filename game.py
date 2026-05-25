# pyrefly: ignore [missing-import]
import pygame
import random
from settings import (
    WIDTH, HEIGHT, FPS, TITLE,
    BLACK, DARK_GREY, STAR_COLOR,
)
from entities.player    import Player
from managers.collision import check_collisions
from managers.spawner   import Spawner
from ui.hud             import draw_score, draw_game_over


class Game:
    def __init__(self) -> None:
        pygame.init()
        self.screen     = pygame.display.set_mode((WIDTH, HEIGHT))
        pygame.display.set_caption(TITLE)
        self.clock      = pygame.time.Clock()
        self._stars     = self._make_stars(80)
        self.high_score = 0          # persists across restarts
        self._reset()

    # ── Setup ─────────────────────────────────────────────────────────────────

    def _make_stars(self, count: int) -> list[tuple[int, int, int]]:
        """Return (x, y, brightness) for static background stars."""
        return [
            (random.randint(0, WIDTH),
             random.randint(0, HEIGHT),
             random.randint(100, 220))
            for _ in range(count)
        ]

    def _reset(self) -> None:
        self.player    = Player()
        self.bullets   = []
        self.asteroids = []
        self.score     = 0
        self.game_over = False
        self.spawner   = Spawner()
        # high_score is NOT reset here — intentional

    # ── Main loop ─────────────────────────────────────────────────────────────

    def run(self) -> None:
        running = True
        while running:
            now = pygame.time.get_ticks()
            running = self._handle_events(now)

            if not self.game_over:
                self._update(now)

            self._draw(now)
            self.clock.tick(FPS)

        pygame.quit()

    # ── Events ────────────────────────────────────────────────────────────────

    def _handle_events(self, now: int) -> bool:
        keys = pygame.key.get_pressed()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return False
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    return False
                if event.key == pygame.K_r and self.game_over:
                    self._reset()

        if not self.game_over:
            self.player.handle_input(keys)
            if keys[pygame.K_SPACE]:
                bullet = self.player.try_shoot(now)
                if bullet:
                    self.bullets.append(bullet)

        return True

    # ── Update ────────────────────────────────────────────────────────────────

    def _update(self, now: int) -> None:
        # Spawn new asteroids
        self.spawner.update(now, self.score, self.asteroids)

        # Update entities
        for b in self.bullets:
            b.update()
        for a in self.asteroids:
            a.update()

        # Collision detection
        self.score, self.game_over = check_collisions(
            self.player, self.bullets, self.asteroids, self.score
        )

        # Update record as soon as score changes
        if self.score > self.high_score:
            self.high_score = self.score

        # Prune dead objects
        self.bullets   = [b for b in self.bullets   if b.alive]
        self.asteroids = [a for a in self.asteroids if a.alive]

    # ── Draw ──────────────────────────────────────────────────────────────────

    def _draw(self, now: int) -> None:
        self.screen.fill(DARK_GREY)

        # Starfield
        for sx, sy, bright in self._stars:
            c = (bright, bright, bright)
            pygame.draw.circle(self.screen, c, (sx, sy), 1)

        # Entities
        for a in self.asteroids:
            a.draw(self.screen)
        for b in self.bullets:
            b.draw(self.screen)
        self.player.draw(self.screen)

        # HUD
        draw_score(self.screen, self.score)

        if self.game_over:
            draw_game_over(self.screen, self.score, self.high_score, now)

        pygame.display.flip()
