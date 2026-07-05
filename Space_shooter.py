import pygame
import random
pygame.init()

w = 600
h = 800

clock = pygame.time.Clock()
sc = pygame.display.set_mode((w, h))
pygame.display.set_caption("Space Shooter")

bg_image = pygame.image.load("space_images/Background/starBackground.png")
bg_image = pygame.transform.scale(bg_image, (w, h))

class Player:

    def __init__(self):
        self.player_image = pygame.image.load("space_images/player.png")
        self.player_rect = self.player_image.get_rect(center = (w/2, h - 50))

    def draw(self, surface):
        surface.blit(self.player_image, self.player_rect)

    def handle_keys(self):
        key = pygame.key.get_pressed()

        if key[pygame.K_a] and self.player_rect.left > 0:
            self.player_rect.move_ip(-3, 0)

        if key[pygame.K_d] and self.player_rect.right < w:
            self.player_rect.move_ip(3, 0)
        
bullets = []            
class Bullet:

    def __init__(self, x, y):
        self.bullet_img = pygame.image.load("space_images\laserRed.png")
        self.bullet_rect = self.bullet_img.get_rect(center = (x, y - 20))
        self.x = x
        self.y = y

    def draw(self, surface):
        surface.blit(self.bullet_img, (self.x, self.y))

enemies = []    
class Enemy:

    def __init__(self):
        self.meteor_img = pygame.image.load("space_images\meteorBig.png")
        self.meteor_rect = self.meteor_img.get_rect(center = (random.randint(20, 580), random.randint(-800, -20)))

    def draw(self, surface):
        surface.blit(self.meteor_img, self.meteor_rect)

player = Player()

run = True
while run:

    sc.blit(bg_image, (0, 0))
    player.draw(sc)
    player.handle_keys()

    for bullet in bullets:
        bullet.draw(sc)
        bullet.y -= 8

        if bullet.y < 0:
            bullets.remove(bullet)

    if len(enemies) < 3:
        enemies.append(Enemy())
    
    for enemy in enemies:
        enemy.draw(sc)
        enemy.meteor_rect.y += random.randint(1, 4)

        if enemy.meteor_rect.y > h:
            enemies.remove(enemy)

    for bullet in bullets[:]:
        for enemy in enemies[:]:
            if bullet.bullet_rect.colliderect(enemy.meteor_rect):
                print("Destroy")
                bullets.remove(bullet)
                enemies.remove(enemy)
                break
                

    clock.tick(60)
    pygame.display.update()

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            run = False
        if event.type == pygame.MOUSEBUTTONDOWN:
            bullets.append(Bullet(player.player_rect.left, player.player_rect.top))
            bullets.append(Bullet(player.player_rect.left + 90, player.player_rect.top))
         
