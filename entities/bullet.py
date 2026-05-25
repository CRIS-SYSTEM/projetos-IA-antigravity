import pygame
from settings import BULLET_SPEED, BULLET_WIDTH, BULLET_HEIGHT, CYAN


class Bullet:
    def __init__(self, x: int, y: int) -> None:
        self.rect = pygame.Rect(
            x - BULLET_WIDTH // 2,
            y - BULLET_HEIGHT,
            BULLET_WIDTH,
            BULLET_HEIGHT,
        )
        self.alive = True

    def update(self) -> None:
        self.rect.y -= BULLET_SPEED
        if self.rect.bottom < 0:
            self.alive = False

    def draw(self, surface: pygame.Surface) -> None:
        # Glowing core
        pygame.draw.rect(surface, CYAN, self.rect, border_radius=2)
        # Bright tip highlight
        tip = pygame.Rect(self.rect.x, self.rect.y, BULLET_WIDTH, 3)
        pygame.draw.rect(surface, (255, 255, 255), tip, border_radius=1)
