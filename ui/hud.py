# pyrefly: ignore [missing-import]
import pygame
from settings import WIDTH, HEIGHT, WHITE, CYAN, RED, YELLOW, GREEN

# ── Blink period for the restart prompt ──────────────────────────────────────
BLINK_MS = 600


def _get_font(size: int) -> pygame.font.Font:
    return pygame.font.SysFont("Courier New", size, bold=True)


def _draw_text_centered(
    surface: pygame.Surface,
    text: str,
    font: pygame.font.Font,
    color: tuple,
    cy: int,
) -> None:
    rendered = font.render(text, True, color)
    surface.blit(rendered, rendered.get_rect(center=(WIDTH // 2, cy)))


def draw_score(surface: pygame.Surface, score: int) -> None:
    font  = _get_font(22)
    label = font.render(f"SCORE  {score:05d}", True, CYAN)
    surface.blit(label, (16, 14))


def draw_game_over(
    surface:    pygame.Surface,
    score:      int,
    high_score: int,
    now:        int,          # pygame.time.get_ticks() for blink
) -> None:
    # ── Dark overlay ─────────────────────────────────────────────────────────
    overlay = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
    overlay.fill((0, 0, 0, 175))
    surface.blit(overlay, (0, 0))

    # ── Decorative horizontal lines ───────────────────────────────────────────
    cx = WIDTH // 2
    line_y_top    = HEIGHT // 2 - 110
    line_y_bottom = HEIGHT // 2 + 100
    pygame.draw.line(surface, RED,    (cx - 200, line_y_top),    (cx + 200, line_y_top),    2)
    pygame.draw.line(surface, RED,    (cx - 200, line_y_bottom), (cx + 200, line_y_bottom), 2)

    # ── Title ─────────────────────────────────────────────────────────────────
    title_font = _get_font(62)
    _draw_text_centered(surface, "GAME  OVER", title_font, RED, HEIGHT // 2 - 68)

    # ── Final score ───────────────────────────────────────────────────────────
    score_font = _get_font(26)
    _draw_text_centered(surface, f"PONTUACAO FINAL:  {score:05d}", score_font, YELLOW, HEIGHT // 2 - 4)

    # ── High score comparison ─────────────────────────────────────────────────
    hs_font  = _get_font(20)
    is_new_record = score >= high_score and score > 0

    if is_new_record:
        _draw_text_centered(surface, "** NOVO RECORDE! **", hs_font, GREEN, HEIGHT // 2 + 36)
    else:
        _draw_text_centered(
            surface,
            f"RECORDE:  {high_score:05d}",
            hs_font,
            (160, 160, 160),
            HEIGHT // 2 + 36,
        )

    # ── Blinking restart prompt ───────────────────────────────────────────────
    if (now // BLINK_MS) % 2 == 0:
        tip_font = _get_font(18)
        _draw_text_centered(
            surface,
            "[ R ]  REINICIAR     [ ESC ]  SAIR",
            tip_font,
            WHITE,
            HEIGHT // 2 + 76,
        )
