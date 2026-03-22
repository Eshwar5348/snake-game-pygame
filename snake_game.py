import pygame
import random

pygame.init()

#screen
width, height = 600, 600
game_screen = pygame.display.set_mode((width, height))
pygame.display.set_caption("SNAKE GAME 1")

#snake
snake_x, snake_y = width/2, height/2
change_x, change_y = 0, 0

#food
food_x, food_y = random.randrange(0, width)//10*10, random.randrange(0, height)//10*10

clock = pygame.time.Clock()


snake_body = [(snake_x, snake_y)]
score = 0
font = pygame.font.SysFont("arial", 20, bold=True)

def display_snake_and_food():
    global snake_x, snake_y, food_x, food_y
    snake_x = (snake_x + change_x)%width
    snake_y = (snake_y + change_y)%height

    if((snake_x, snake_y) in snake_body[1:]):
        game_over()

    snake_body.append((snake_x, snake_y))

    if(food_x == snake_x and food_y == snake_y):
        global score
        score += 1
        food_x, food_y = random.randrange(0, width)//10*10, random.randrange(0, height)//10*10
    else: 
        del snake_body[0]

    game_screen.fill((0,0,0))

    pygame.draw.rect(game_screen,(0,255,0),[food_x, food_y, 10,10])

    for (x,y) in snake_body:
        pygame.draw.rect(game_screen,(255,255,255),[x, y, 10,10])

    #Score display
    score_text = font.render(f"Score: {score}", True, (255, 255, 0))
    game_screen.blit(score_text, (10, 10))

    pygame.display.update()

def game_over():
    game_screen.fill((0, 0, 0))

    text = pygame.font.SysFont("arial", 60, bold=True).render("GAME OVER !!!!", True, (255, 0, 0))
    score_text = pygame.font.SysFont("arial", 30).render(f"Score: {score}", True, (255, 255, 255))

    game_screen.blit(text, (150, 250))
    game_screen.blit(score_text, (230, 320))

    pygame.display.update()
    pygame.time.delay(3000)  # show for 3 seconds

    pygame.quit()
    quit()

#game loop
while True: 
    events = pygame.event.get()
    for event in events:
        if(event.type == pygame.QUIT):
            pygame.QUIT
            quit()
        if(event.type == pygame.KEYDOWN):
            if(event.key ==pygame.K_LEFT):
                change_x = -10
                change_y = 0
            elif(event.key ==pygame.K_RIGHT):
                change_x = 10
                change_y = 0
            elif(event.key ==pygame.K_UP):
                change_x = 0
                change_y = -10
            elif(event.key ==pygame.K_DOWN):
                change_x = 0
                change_y = 10
    display_snake_and_food()
    clock.tick(10)
