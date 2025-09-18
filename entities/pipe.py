import random
import pygame
from config import SCREEN_HEIGHT, PIPE_IMG, PIPE_GAP, PIPE_VEL

class Pipe:
    def __init__(self, x):
        self.x = x
        self.height = random.randint(150, SCREEN_HEIGHT - 150)
        self.top = self.height - PIPE_IMG.get_height()
        self.bottom = self.height + PIPE_GAP
        self.passed = False

    def move(self):
        self.x -= PIPE_VEL

    def draw(self, screen):
        screen.blit(PIPE_IMG, (self.x, self.top))
        flipped_pipe = pygame.transform.flip(PIPE_IMG, False, True)
        screen.blit(flipped_pipe, (self.x, self.bottom))

    def collide(self, bird):
        bird_mask = pygame.mask.from_surface(bird.img)
        top_mask = pygame.mask.from_surface(PIPE_IMG)
        bottom_mask = pygame.mask.from_surface(pygame.transform.flip(PIPE_IMG, False, True))

        top_offset = (int(self.x - bird.rect.left), int(self.top - bird.rect.top))
        bottom_offset = (int(self.x - bird.rect.left), int(self.bottom - bird.rect.top))

        b_point = bird_mask.overlap(bottom_mask, bottom_offset)
        t_point = bird_mask.overlap(top_mask, top_offset)

        return t_point or b_point