import pygame
from random import randint

pygame.init()
WIDTH, HEIGHT = 400, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Flappy Bird - Doomsday")

running = True
pausing = False

# --- BẢNG MÀU ---
TUBE_COLOR = (100, 60, 30) 
TUBE_HIGHLIGHT = (130, 90, 50)
TUBE_SHADOW = (60, 30, 10)
SCORCHED_EARTH = (40, 35, 30) 
Blue = (0, 0, 255)
Red = (255, 0, 0)
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)

clock = pygame.time.Clock()

TUBE_WIDTH = 50
TUBE_VELOCITY = 2
TUBE_GAP = 150 # Giữ nguyên 150 như code gốc của bạn

tube1_x = 600
tube2_x = 800
tube3_x = 1000

# Giữ nguyên random(100, 400) như code gốc
tube1_height = randint(100, 400)
tube2_height = randint(100, 400)
tube3_height = randint(100, 400)

BIRD_X = 50
bird_y = 400
BIRD_WIDTH = 35
BIRD_HEIGHT = 35
bird_drop_velocity = 0
GRAVITY = 0.5
score = 0
font = pygame.font.SysFont(None, 20)
big_font = pygame.font.SysFont(None, 30) 

tube1_passed = False
tube2_passed = False
tube3_passed = False

background_image = pygame.image.load("doomday.jpg").convert()
background_image = pygame.transform.scale(background_image, (WIDTH, HEIGHT))

bird_image = pygame.image.load('greenbird.png').convert_alpha()
bird_image = pygame.transform.scale(bird_image, (BIRD_WIDTH, BIRD_HEIGHT))

def draw_tube_3d(screen, x, y, width, height, is_top_tube):
    main_rect = pygame.draw.rect(screen, TUBE_COLOR, (x, y, width, height))
    pygame.draw.rect(screen, TUBE_HIGHLIGHT, (x, y, 5, height)) 
    pygame.draw.rect(screen, TUBE_SHADOW, (x + width - 5, y, 5, height))
    
    rim_height = 20 
    rim_extra = 4   
    
    if is_top_tube:
        rim_y = y + height - rim_height
        pygame.draw.rect(screen, TUBE_COLOR, (x - rim_extra, rim_y, width + rim_extra*2, rim_height))
        pygame.draw.rect(screen, TUBE_SHADOW, (x - rim_extra, rim_y + rim_height - 2, width + rim_extra*2, 2))
    else:
        rim_y = y
        pygame.draw.rect(screen, TUBE_COLOR, (x - rim_extra, rim_y, width + rim_extra*2, rim_height))
        pygame.draw.rect(screen, TUBE_HIGHLIGHT, (x - rim_extra, rim_y, width + rim_extra*2, 2)) 

    return main_rect

while running:
    clock.tick(60)
    screen.blit(background_image, (0, 0))

    tube1_rect_top = draw_tube_3d(screen, tube1_x, 0, TUBE_WIDTH, tube1_height, True)
    tube2_rect_top = draw_tube_3d(screen, tube2_x, 0, TUBE_WIDTH, tube2_height, True)
    tube3_rect_top = draw_tube_3d(screen, tube3_x, 0, TUBE_WIDTH, tube3_height, True)
    
    tube1_rect_bottom = draw_tube_3d(screen, tube1_x, tube1_height + TUBE_GAP, TUBE_WIDTH, HEIGHT - (tube1_height + TUBE_GAP), False)
    tube2_rect_bottom = draw_tube_3d(screen, tube2_x, tube2_height + TUBE_GAP, TUBE_WIDTH, HEIGHT - (tube2_height + TUBE_GAP), False)
    tube3_rect_bottom = draw_tube_3d(screen, tube3_x, tube3_height + TUBE_GAP, TUBE_WIDTH, HEIGHT - (tube3_height + TUBE_GAP), False)
    
    tube1_x -= TUBE_VELOCITY
    tube2_x -= TUBE_VELOCITY
    tube3_x -= TUBE_VELOCITY

    # --- CHỈNH SỬA DUY NHẤT Ở ĐÂY ---
    # Sàn cũ: vẽ ở y=550 (dày 50px)
    # Sàn mới: vẽ ở y=580 (dày 20px) -> Mỏng đi, nhìn thoáng hơn
    sand_rect = pygame.draw.rect(screen, SCORCHED_EARTH, (0, 580, 400, 20))
    pygame.draw.rect(screen, (20, 20, 20), (0, 580, 400, 5)) # Viền của sàn

    bird_rect = screen.blit(bird_image, (BIRD_X, bird_y))

    bird_y += bird_drop_velocity
    bird_drop_velocity += GRAVITY
    
    if tube1_x < -TUBE_WIDTH:
        tube1_x = 550
        tube1_height = randint(100, 400)
        tube1_passed = False
    if tube2_x < -TUBE_WIDTH:
        tube2_x = 550
        tube2_height = randint(100, 400)
        tube2_passed = False
    if tube3_x < -TUBE_WIDTH:
        tube3_x = 550
        tube3_height = randint(100, 400)
        tube3_passed = False

    score_text = font.render("Score: " + str(score), True, WHITE)
    screen.blit(score_text, (5, 5))

    if tube1_x + TUBE_WIDTH < BIRD_X and tube1_passed == False:
        score += 1
        tube1_passed = True
    if tube2_x + TUBE_WIDTH < BIRD_X and tube2_passed == False:
        score += 1
        tube2_passed = True
    if tube3_x + TUBE_WIDTH < BIRD_X and tube3_passed == False:
        score += 1
        tube3_passed = True
        
    for tube_rect in [tube1_rect_top, tube1_rect_bottom, tube2_rect_top, tube2_rect_bottom, tube3_rect_top, tube3_rect_bottom, sand_rect]:
        if bird_rect.colliderect(tube_rect):
            pausing = True
            TUBE_VELOCITY = 0
            bird_drop_velocity = 0
            
            gameover_text = big_font.render("Game Over! Score: " + str(score), True, WHITE)
            text_rect = gameover_text.get_rect(center=(WIDTH/2, HEIGHT/2 - 20))
            screen.blit(gameover_text, text_rect)
            
            press_space_text = font.render("Press Space to Restart", True, WHITE)
            text_rect2 = press_space_text.get_rect(center=(WIDTH/2, HEIGHT/2 + 20))
            screen.blit(press_space_text, text_rect2)
      
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                if pausing :
                    bird_y = 400
                    tube1_x = 600
                    tube2_x = 800
                    tube3_x = 1000
                    score = 0
                    pausing = False
                    TUBE_VELOCITY = 2
                    tube1_passed = False
                    tube2_passed = False
                    tube3_passed = False
                bird_drop_velocity = 0
                bird_drop_velocity -= 10
    
    pygame.display.flip()

pygame.quit()