from config import BIRD_IMG, GRAVITY, BIRD_JUMP, SCREEN_HEIGHT

class Bird:
    def __init__(self):
        self.x = 50
        self.y = SCREEN_HEIGHT // 2
        self.vel = 0
        self.img = BIRD_IMG
        self.rect = self.img.get_rect(center=(self.x, self.y))

    def update(self):
        self.vel += GRAVITY
        self.y += self.vel
        self.rect.centery = self.y

    def jump(self):
        self.vel = BIRD_JUMP

    def draw(self, screen):
        screen.blit(self.img, self.rect)