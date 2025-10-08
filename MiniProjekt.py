import pygame
import math
from datetime import datetime
import time

# Initialiser pygame 
pygame.init()

# Indstillinger til pygame vinduet
WIDTH, HEIGHT = 400, 400
CENTER = (WIDTH // 2, HEIGHT // 2)
RADIUS = 150
SCREEN = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Analogt Ur")

# Definerer farver der bliver brugt 
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
RED = (255, 0, 0)
BLUE = (0, 0, 255)
PINK = (252, 3, 202)
ORANGE = (242, 140, 40)

# Tegner en enkelt viser fra center ud til punkt (x,y) som er baseret på angle og length
def draw_hand(angle, length, color, thickness):
    x = CENTER[0] + length * math.sin(math.radians(angle))
    y = CENTER[1] - length * math.cos(math.radians(angle))
    pygame.draw.line(SCREEN, color, CENTER, (x, y), thickness)  
# math.radians(angle) laver grader til radianer da cos/sin bruger radianer 

# Tegner urskiven
def draw_clock():
    SCREEN.fill(WHITE)
    pygame.draw.circle(SCREEN, PINK, CENTER, RADIUS, 3)
    
    # Talmarkeringer 1-12
    for i in range(12):
    # regner 360/12 =30 så der skal være 30 grader mellem hver markering
        angle = math.radians(i * 30) 
        x = CENTER[0] + (RADIUS - 20) * math.sin(angle)
        y = CENTER[1] - (RADIUS - 20) * math.cos(angle)
        font = pygame.font.SysFont(None, 24)
        num_surface = font.render(str(i if i != 0 else 12), True, BLACK)
        # Gør at der bliver vist 12 istedet for 0, da python tæller fra 0 af
        SCREEN.blit(num_surface, (x - 8, y - 8))
    
    # Hent tid
    now = datetime.now()
    sec = now.second
    minute = now.minute
    hour = now.hour % 12 #sikrer at det er et 12 timers format 

    # Beregn vinkler
    sec_angle = sec * 6 
    min_angle = minute * 6 + sec * 0.1
    hour_angle = hour * 30 + minute * 0.5 
    

    # Tegn visere - Tegner sekund,minut og time viseren i forskellige længder og farver
    draw_hand(hour_angle, 70, BLACK, 6)
    draw_hand(min_angle, 100, BLUE, 4)
    draw_hand(sec_angle, 120, RED, 2)

    pygame.draw.circle(SCREEN, ORANGE, CENTER, 5)
    # Laver en lille cirkel i midten som viserne sidder" på
    pygame.display.update() 


def main():
    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        draw_clock()

    pygame.quit()

if __name__ == "__main__":
    main()