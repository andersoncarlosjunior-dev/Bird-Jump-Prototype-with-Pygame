import pygame

pygame.init()
SCREEN_WIDTH = 400
SCREEN_HEIGHT = 600
SCREEN = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Flappy Bird")

WHITE = (255, 255, 255)
GRAVITY = 0.25
BIRD_JUMP = -6
PIPE_GAP = 150
PIPE_VEL = 3
FPS = 60
FONT = pygame.font.SysFont("comicsans", 30)

BIRD_IMG = pygame.Surface((34,24))
BIRD_IMG.fill((255,255,0))
BG_IMG = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT))
BG_IMG.fill((135,206,250))
PIPE_IMG = pygame.Surface((52,320))
PIPE_IMG.fill((34,139,34))
BASE_IMG = pygame.Surface((SCREEN_WIDTH,100))
BASE_IMG.fill((222,184,135))