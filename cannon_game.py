import pygame 

pygame.init()
pygame.mixer.init()
screen = pygame.display.set_mode((1700, 900))
pygame.display.set_caption("The_cannon_game")

background = pygame.image.load("background.png")

fort_image = pygame.image.load("fort.png").convert_alpha()
fort = pygame.transform.scale(fort_image, (200, 200))

cannon_image = pygame.image.load("cannon.png").convert_alpha()
cannon = pygame.transform.scale(cannon_image, (100, 100))

cannon_2_image = pygame.image.load("cannon_2.png").convert_alpha()
cannon_2 = pygame.transform.scale(cannon_2_image, (100, 100))

enemy_1 = pygame.image.load("cannon_enemy.png").convert_alpha()
enemy_1 = pygame.transform.scale(enemy_1, (100, 50))

enemy_2 = pygame.image.load("cannon_enemy.png").convert_alpha()
enemy_2 = pygame.transform.scale(enemy_2, (100, 50))

enemy_3 = pygame.image.load("enemy.png").convert_alpha()
enemy_3 = pygame.transform.scale(enemy_3, (150, 80))

enemy_4 = pygame.image.load("enemy_4.png").convert_alpha()
enemy_4 = pygame.transform.scale(enemy_4, (125, 190))

enemy_5 = pygame.image.load("enemy_5.png").convert_alpha()
enemy_5 = pygame.transform.scale(enemy_5, (250, 350))

explosion_image = pygame.image.load("explosion.png").convert_alpha()
explosion = pygame.transform.scale(explosion_image, (200, 200))

explosion_fort = pygame.image.load("explosion_fort.png").convert_alpha()
explosion_fort = pygame.transform.scale(explosion_fort, (100, 100))

explosion_baloon = pygame.image.load("explosion_fort.png").convert_alpha()
explosion_baloon = pygame.transform.scale(explosion_fort, (300, 300))

# R
R = pygame.image.load("R.png").convert_alpha()
R = pygame.transform.scale(R, (100, 50))
R_visible = False
R_x = 0
R_y = 0
R_start_time = 0

# E
E = pygame.image.load("E.png").convert_alpha()
E = pygame.transform.scale(E, (100, 50))
E_visible = False
E_x = 0
E_y = 0
E_start_time = 0

# A
A = pygame.image.load("A.png").convert_alpha()
A = pygame.transform.scale(A, (100, 50))
A_visible = False
A_x = 0
A_y = 0
A_start_time = 0

# G
G = pygame.image.load("G.png").convert_alpha()
G = pygame.transform.scale(G, (100, 50))
G_visible = False
G_x = 0
G_y = 0
G_start_time = 0

# I
I = pygame.image.load("I.png").convert_alpha()
I = pygame.transform.scale(I, (100, 50))
I_visible = False
I_x = 0
I_y = 0
I_start_time = 0


R = pygame.image.load("R.png").convert_alpha()
R = pygame.transform.scale(R, (100, 50))
R_visible = False
R_x = 0
R_y = 0
R_start_time = 0

logo = pygame.image.load("logo.png").convert_alpha()
logo = pygame.transform.scale(logo, (175, 75))

cannon_sound = pygame.mixer.Sound("cannon.mp3")
explosion_on_enemy = pygame.mixer.Sound("explosion_on_enemy.mp3")

enemy_cannon = pygame.mixer.Sound("enemy_cannon.wav")

pygame.mixer.music.load("background.mp3")
pygame.mixer.music.play(-1)
pygame.mixer.music.set_volume(0.5)




explosion_on_enemy.set_volume(0.1)

explosion_start_time = 0 

explosion_fort_y = 800
explosion_fort_x = 100


enemy_1_x = 1800
enemy_2_x = 2100
enemy_3_x = 2300
enemy_4_x = 2600
enemy_5_x = 1800

enemy_1_x_change = 3
enemy_2_x_change = 3
enemy_3_x_change = 3
enemy_4_x_change = 3
enemy_5_x_change = 3

enemy_1_bullet_x = 0
enemy_1_bullet_y = 0
enemy_1_bullet_x_change = 5
enemy_1_bullet_y_change = 0.2
enemy_1_bullet_not_fired = True

enemy_2_bullet_x = 0
enemy_2_bullet_y = 0
enemy_2_bullet_x_change = 5
enemy_2_bullet_y_change = 0.5
enemy_2_bullet_not_fired = True

enemy_3_bullet_x = 0
enemy_3_bullet_y = 0
enemy_3_bullet_x_change = 5
enemy_3_bullet_y_change = 0.5
enemy_3_bullet_not_fired = True

enemy_4_bullet_x = 0
enemy_4_bullet_y = 0
enemy_4_bullet_x_change = 5
enemy_4_bullet_y_change = 0.1
enemy_4_bullet_not_fired = True

enemy_5_bullet_x = 0
enemy_5_bullet_y = 0
enemy_5_bullet_x_change = 5
enemy_5_bullet_y_change = 0.5
enemy_5_bullet_not_fired = True


fort_hit = False 

x = 50
y = 630
angle_cannon = 0

red = (255, 0, 0)
black = (0, 0, 0)
white = (255, 255, 255)

bullet_x = 80
bullet_y = 700 
bullet_x_change = 0
bullet_y_change = 0
x_intensity = 5
gravity = 0

font = pygame.font.SysFont(None, 60)

clock = pygame.time.Clock() 
fired = False 
pressed = True 
running = True 

while running: 
    for event in pygame.event.get():
        if event.type == pygame.QUIT: 
            running = False 
        
        if pressed and event.type == pygame.KEYDOWN: 
            if event.key == pygame.K_SPACE:
                bullet_x_change = x_intensity 
                bullet_y_change = -8
                gravity = 0.09
                fired = True 
                pressed = False 
                cannon_sound.play()
            if event.key == pygame.K_LEFT:
                x_intensity -= 0.5 
                angle_cannon += 5
            if event.key == pygame.K_RIGHT:
                x_intensity += 0.5 
                angle_cannon -= 5

    if bullet_x >= 1650 or bullet_y >= 850:
       
        bullet_x = 80
        bullet_y = 700
        bullet_x_change = 0
        bullet_y_change = 0
        gravity = 0
        pressed = True 
        

    if bullet_x >= 1000 or bullet_y >= 700:
        fired = False 
    
    if bullet_y >= 840:
        explosion_on_enemy.play()
        

    # Enemy 1 bullet
    if enemy_1_bullet_not_fired:
        enemy_1_bullet_x = enemy_1_x
        enemy_1_bullet_y = 825
        enemy_1_bullet_not_fired = False
        enemy_cannon.play()
    else:
        enemy_1_bullet_x -= enemy_1_bullet_x_change
        enemy_1_bullet_y -= enemy_1_bullet_y_change
        if enemy_1_bullet_x <= 100 and enemy_1_bullet_y >= 500:
            enemy_1_bullet_not_fired = True
            fort_hit = True 
            explosion_fort_y = 800
            explosion_fort_x = 75

    # Enemy 2 bullet
    if enemy_2_bullet_not_fired:
        enemy_2_bullet_x = enemy_2_x
        enemy_2_bullet_y = 825
        enemy_2_bullet_not_fired = False
        enemy_cannon.play()
    else:
        enemy_2_bullet_x -= enemy_2_bullet_x_change
        enemy_2_bullet_y -= enemy_2_bullet_y_change
        if enemy_2_bullet_x <= 100 and enemy_2_bullet_y >= 500:
            enemy_2_bullet_not_fired = True
            fort_hit = True 
            explosion_fort_y = 700
            explosion_fort_x = 50

    # Enemy 3 bullet
    if enemy_3_bullet_not_fired:
        enemy_3_bullet_x = enemy_3_x
        enemy_3_bullet_y = 825
        enemy_3_bullet_not_fired = False
        enemy_cannon.play()
    else:
        enemy_3_bullet_x -= enemy_3_bullet_x_change
        enemy_3_bullet_y -= enemy_3_bullet_y_change
        if enemy_3_bullet_x <= 100 and enemy_3_bullet_y >= 500:
            enemy_3_bullet_not_fired = True
            fort_hit = True 
            explosion_fort_y = 750
            explosion_fort_x = 25

    # Enemy 4 bullet
    if enemy_4_bullet_not_fired:
        enemy_4_bullet_x = enemy_4_x
        enemy_4_bullet_y = 750
        enemy_4_bullet_not_fired = False
        enemy_cannon.play()
    else:
        enemy_4_bullet_x -= enemy_4_bullet_x_change
        enemy_4_bullet_y -= enemy_4_bullet_y_change
        if enemy_4_bullet_x <= 100 and enemy_4_bullet_y >= 500:
            enemy_4_bullet_not_fired = True
            fort_hit = True 
            explosion_fort_y = 650
            explosion_fort_x = 50

    # Enemy 5 bullet
    if enemy_5_bullet_not_fired:
        enemy_5_bullet_x = enemy_5_x
        enemy_5_bullet_y = 200
        enemy_5_bullet_not_fired = False
        enemy_cannon.play()
    else:
        enemy_5_bullet_x -= enemy_5_bullet_x_change
        enemy_5_bullet_y += enemy_5_bullet_y_change
        if enemy_5_bullet_x <= 100 and enemy_5_bullet_y >= 500:
            enemy_5_bullet_not_fired = True
            fort_hit = True 
            explosion_fort_y = 750
            explosion_fort_x = 25
            
    if enemy_1_x <= 600:
        enemy_1_bullet_x = 1800
        enemy_1_bullet_x_change = 0
       
       

    if enemy_2_x <= 600:
        enemy_2_bullet_x = 1800
        enemy_2_bullet_x_change = 0
       

    if enemy_3_x <= 600:
        enemy_3_bullet_x = 1800
        enemy_3_bullet_x_change = 0

    if enemy_4_x <= 600:
        enemy_4_bullet_x = 1800
        enemy_4_bullet_x_change = 0

    if enemy_5_x <= 600:
        enemy_5_bullet_x = 1800
        enemy_5_bullet_x_change = 0


    bullet_rect = pygame.Rect(bullet_x, bullet_y, 10, 10)
    enemy_1_rect_1 = pygame.Rect(enemy_1_x, 825, 100, 50)
    enemy_2_rect_1 = pygame.Rect(enemy_2_x, 825, 100, 50)
    enemy_3_rect_1 = pygame.Rect(enemy_3_x, 825, 100, 50)
    enemy_4_rect_1 = pygame.Rect(enemy_4_x, 690, 100, 200)
    enemy_5_rect_1 = pygame.Rect(enemy_5_x, 200, 200, 200 )

    cannon_rotated = pygame.transform.rotate(cannon, angle_cannon)
    rotated_rect = cannon_rotated.get_rect(center=(x + 50, y + 50))
    
    cannon_2_rotated = pygame.transform.rotate(cannon_2, angle_cannon)
    rotated_rect_2 = cannon_2_rotated.get_rect(center=(x + 50, y + 50))

    text = font.render(f"intensity: {x_intensity:.1f}", True, black)  

    bullet_x += bullet_x_change
    bullet_y += bullet_y_change
    bullet_y_change += gravity  

    enemy_1_x -= enemy_1_x_change
    enemy_2_x -= enemy_2_x_change
    enemy_3_x -= enemy_3_x_change
    enemy_4_x -= enemy_4_x_change
    enemy_5_x -= enemy_5_x_change

    screen.fill((0, 0, 0))	
    screen.blit(background, (0,0))	

    if fired:
        screen.blit(cannon_2_rotated, rotated_rect_2.topleft)
    else:
        screen.blit(cannon_rotated, rotated_rect.topleft)

    pygame.draw.rect(screen, red, (bullet_x, bullet_y, 10, 10))
    pygame.draw.rect(screen, red, (enemy_1_bullet_x, enemy_1_bullet_y, 10, 10))
    pygame.draw.rect(screen, red, (enemy_2_bullet_x, enemy_2_bullet_y, 10, 10))
    pygame.draw.rect(screen, red, (enemy_3_bullet_x, enemy_3_bullet_y, 10, 10))
    pygame.draw.rect(screen, red, (enemy_4_bullet_x, enemy_4_bullet_y, 10, 10))
    pygame.draw.rect(screen, red, (enemy_5_bullet_x, enemy_5_bullet_y, 10, 10))

    screen.blit(fort, (0, 680))
    screen.blit(text, (50, 50))
    screen.blit(enemy_1, (enemy_1_x, 825))
    screen.blit(enemy_2, (enemy_2_x, 825))
    screen.blit(enemy_3, (enemy_3_x, 825))
    screen.blit(enemy_4, (enemy_4_x, 690))
    screen.blit(enemy_5, (enemy_5_x, 200))
    screen.blit(logo, (1500, 50)) 
    
    if bullet_y >= 850:
        screen.blit(explosion, (bullet_x, 680))
        pygame.display.flip()
        pygame.time.delay(650)  # Delay after explosion

        # Reset bullet
        bullet_x = 80
        bullet_y = 700
        bullet_x_change = 0
        bullet_y_change = 0
        gravity = 0
        pressed = True
        fired = False
    
    if (enemy_1_x <= 50 or enemy_2_x <= 50 or enemy_3_x <= 50 or
        enemy_4_x <= 50 or enemy_5_x <= 50):
    
        game_over_text = font.render("GAME OVER", True, red)
        screen.blit(game_over_text, (screen.get_width() // 2 - 150, screen.get_height() // 2 - 50))
        pygame.display.flip()
        pygame.time.delay(2000)  # Show message for 2 seconds

    # Reset all positions and variables
        bullet_x = 80
        bullet_y = 700 
        bullet_x_change = 0
        bullet_y_change = 0
        x_intensity = 5
        gravity = 0
        fired = False
        pressed = True

        enemy_1_x = 1800
        enemy_2_x = 2100
        enemy_3_x = 2300
        enemy_4_x = 2600
        enemy_5_x = 1800

        enemy_1_x_change = 2
        enemy_2_x_change = 2
        enemy_3_x_change = 2
        enemy_4_x_change = 2
        enemy_5_x_change = 2

        enemy_1_bullet_not_fired = True
        enemy_2_bullet_not_fired = True
        enemy_3_bullet_not_fired = True
        enemy_4_bullet_not_fired = True
        enemy_5_bullet_not_fired = True

        explosion_start_time = 0 
        fort_hit = False 
        
        
    if bullet_rect.colliderect(enemy_1_rect_1):
        screen.blit(explosion, (enemy_1_x - 50, 680))
        pygame.display.flip()
        pygame.time.delay(650)  # Delay after explosion
        # Show hit marker at enemy location
        R_x = enemy_1_x + 25  
        R_y = 775           
        R_visible = True
        R_start_time = pygame.time.get_ticks()


        # Reset bullet
        explosion_on_enemy.play()
        enemy_1_bullet_x = 1800
        enemy_1_bullet_x_change = 0
        enemy_1_bullet_y = 1800
        enemy_1_bullet_y_change = 0
        enemy_1_x = 1800
        enemy_1_x_change = 0  
        bullet_x = 80
        bullet_y = 700
        bullet_x_change = 0
        bullet_y_change = 0
        gravity = 0
        pressed = True
        fired = False
        
    if bullet_rect.colliderect(enemy_2_rect_1):
        screen.blit(explosion, (enemy_2_x - 50, 680))
        pygame.display.flip()
        pygame.time.delay(650)  # Delay after explosion
        E_x = enemy_2_x + 25  
        E_y = 775           
        E_visible = True
        E_start_time = pygame.time.get_ticks()

        # Reset bullet
        explosion_on_enemy.play()
        enemy_2_bullet_x = 1800
        enemy_2_bullet_x_change = 0
        enemy_2_bullet_y = 1800
        enemy_2_bullet_y_change = 0
        enemy_2_x = 1800
        enemy_2_x_change = 0  
        bullet_x = 80
        bullet_y = 700
        bullet_x_change = 0
        bullet_y_change = 0
        gravity = 0
        pressed = True
        fired = False
        
    if bullet_rect.colliderect(enemy_3_rect_1):
        screen.blit(explosion, (enemy_3_x - 50, 680))
        pygame.display.flip()
        pygame.time.delay(650)  # Delay after explosion
        A_x = enemy_3_x + 25  
        A_y = 775           
        A_visible = True
        A_start_time = pygame.time.get_ticks()

        # Reset bullet
        explosion_on_enemy.play()
        enemy_3_bullet_x = 1800
        enemy_3_bullet_x_change = 0
        enemy_3_bullet_y = 1800
        enemy_3_bullet_y_change = 0
        enemy_3_x = 1800
        enemy_3_x_change = 0  
        bullet_x = 80
        bullet_y = 700
        bullet_x_change = 0
        bullet_y_change = 0
        gravity = 0
        pressed = True
        fired = False
        
    if bullet_rect.colliderect(enemy_4_rect_1):
        screen.blit(explosion, (enemy_4_x - 50, 680))
        pygame.display.flip()
        pygame.time.delay(650)  # Delay after explosion
        G_x = enemy_4_x + 25  
        G_y = 775           
        G_visible = True
        G_start_time = pygame.time.get_ticks()

        # Reset bullet
        explosion_on_enemy.play()
        enemy_4_bullet_x = 1800
        enemy_4_bullet_x_change = 0
        enemy_4_bullet_y = 1800
        enemy_4_bullet_y_change = 0
        enemy_4_x = 1800
        enemy_4_x_change = 0  
        bullet_x = 80
        bullet_y = 700
        bullet_x_change = 0
        bullet_y_change = 0
        gravity = 0
        pressed = True
        fired = False
        
     # Check if any enemy reached the fort

        
    if bullet_rect.colliderect(enemy_5_rect_1):
        screen.blit(explosion_baloon, (enemy_5_x , 200))
        pygame.display.flip()
        pygame.time.delay(650)  # Delay after explosion
        I_x = enemy_5_x + 25  
        I_y = 200           
        I_visible = True
        I_start_time = pygame.time.get_ticks()

        # Reset bullet 
        explosion_on_enemy.play()
        enemy_5_bullet_x = 1800
        enemy_5_bullet_x_change = 0
        enemy_5_bullet_y = 1800
        enemy_5_bullet_y_change = 0
        enemy_5_x = 1800
        enemy_5_x_change = 0  
        bullet_x = 80
        bullet_y = 700
        bullet_x_change = 0
        bullet_y_change = 0
        gravity = 0
        pressed = True
        fired = False
        
     
    current_time = pygame.time.get_ticks()

    if fort_hit and explosion_start_time == 0:
        explosion_start_time = current_time  # Mark explosion time

    if explosion_start_time > 0:
        screen.blit(explosion_fort, (explosion_fort_x, explosion_fort_y))
        if current_time - explosion_start_time > 650:  # Show for 650ms
            explosion_start_time = 0
            fort_hit = False
            
    if R_visible:
       current_time = pygame.time.get_ticks()
    if current_time - R_start_time < 500:  # show for 0.5 seconds
        screen.blit(R, (R_x, R_y))
    else:
        R_visible = False
       
	# For R
    if R_visible:
        current_time = pygame.time.get_ticks()
    if current_time - R_start_time < 500:  # show for 0.5 seconds
        screen.blit(R, (R_x, R_y))
    else:
        R_visible = False

# For E
    if E_visible:
        current_time = pygame.time.get_ticks()
    if current_time - E_start_time < 500:
        screen.blit(E, (E_x, E_y))
    else:
        E_visible = False

# For A
    if A_visible:
        current_time = pygame.time.get_ticks()
    if current_time - A_start_time < 500:
        screen.blit(A, (A_x, A_y))
    else:
        A_visible = False

# For G
    if G_visible:
        current_time = pygame.time.get_ticks()
    if current_time - G_start_time < 500:
        screen.blit(G, (G_x, G_y))
    else:
        G_visible = False

# For I
    if I_visible:
        current_time = pygame.time.get_ticks()
    if current_time - I_start_time < 500:
        screen.blit(I, (I_x, I_y))
    else:
        I_visible = False
    
    

    pygame.display.update()
    clock.tick(60)
