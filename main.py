import pygame, sys
from config import SCREEN_WIDTH, SCREEN_HEIGHT, BASE_IMG, BIRD_IMG, FPS
from entities.bird import Bird
from entities.pipe import Pipe
from utils import draw_window

pygame.init()
SCREEN = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Flappy Bird")

def main():
    clock = pygame.time.Clock()
    bird = Bird()
    pipes = [Pipe(SCREEN_WIDTH)]
    score = 0
    run = True

    while run:
        clock.tick(FPS)
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                run = False
                pygame.quit()
                sys.exit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE:
                    bird.jump()

        bird.update()
        add_pipe = False
        rem = []

        for pipe in pipes:
            pipe.move()
            if pipe.collide(bird):
                main()  # Reinicia o jogo

            if pipe.x + pipe.x < 0:
                rem.append(pipe)

            if not pipe.passed and pipe.x < bird.x:
                pipe.passed = True
                add_pipe = True

        if add_pipe:
            score += 1
            pipes.append(Pipe(SCREEN_WIDTH))

        for r in rem:
            pipes.remove(r)

        if bird.y + BIRD_IMG.get_height() >= SCREEN_HEIGHT - BASE_IMG.get_height() or bird.y < 0:
            main()

        draw_window(SCREEN, bird, pipes, score, SCREEN_HEIGHT)

if __name__ == "__main__":
    main()