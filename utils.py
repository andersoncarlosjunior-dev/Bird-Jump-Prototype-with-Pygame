import pygame
from config import BG_IMG, BASE_IMG, FONT, WHITE

def draw_window(screen, bird, pipes, score, SCREEN_HEIGHT):
    screen.blit(BG_IMG, (0,0))
    for pipe in pipes:
        pipe.draw(screen)
    bird.draw(screen)
    screen.blit(BASE_IMG, (0, SCREEN_HEIGHT - BASE_IMG.get_height()))
    score_text = FONT.render(f"Score: {score}", 1, WHITE)
    screen.blit(score_text, (10, 10))
    pygame.display.update()
