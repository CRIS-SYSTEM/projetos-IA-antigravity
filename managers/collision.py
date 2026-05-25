import pygame
from settings import HEIGHT


def check_collisions(
    player,
    bullets:    list,
    asteroids:  list,
    score:      int,
) -> tuple[int, bool]:
    """
    Evaluate all collision pairs.

    Returns:
        (new_score, game_over)
    """
    game_over = False

    # 1. Bullet × Asteroid
    for bullet in bullets[:]:
        for asteroid in asteroids[:]:
            if bullet.rect.colliderect(asteroid.rect):
                bullet.alive    = False
                asteroid.alive  = False
                score          += 1

    # 2. Asteroid × bottom of screen
    for asteroid in asteroids:
        if asteroid.alive and asteroid.y - asteroid.radius > HEIGHT:
            game_over = True

    # 3. Asteroid × Player
    for asteroid in asteroids:
        if asteroid.alive and asteroid.rect.colliderect(player.rect):
            game_over = True

    return score, game_over
