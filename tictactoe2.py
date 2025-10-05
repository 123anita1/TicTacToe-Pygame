import pygame
pygame.init()
screen = pygame.display.set_mode((600, 600))
pygame.display.set_caption('tic tac toe')
def show_text(msg,x,y,color):
    fontobj=pygame.font.SysFont('Freesans',32)
    msgobj=fontobj.render(msg,False,color)
    screen.blit(msgobj,(x,y))
def draw_x(x, y):
    green=(0,255,0)
    pygame.draw.line(screen, green, (x, y), (x + 200, y + 200), 5)
    pygame.draw.line(screen, green, (x + 200, y), (x, y + 200), 5)
def draw_o(x1,y1):
    blue=(0,0,255)
    pygame.draw.circle(screen,blue,(x1,y1),100,10)
def tictactoe():
    red=(255,0,0)
    green = (0, 255, 0)
    white = (255, 255, 255)
    blue = (0, 0, 255)
    count=0
    clicked_positions = []
    clicked_positions1=[]
    grid={1:' ',2:' ',3:' ',4:' ',5:' ',6:' ',7:' ',8:' ',9:' '}
    grid1={1:' ',2:' ',3:' ',4:' ',5:' ',6:' ',7:' ',8:' ',9:' '}
    while True:
        screen.fill((0, 0, 0))
        pygame.draw.line(screen, white, (200, 0), (200, 600))
        pygame.draw.line(screen, white, (400, 0), (400, 600))
        pygame.draw.line(screen, white, (0, 200), (600, 200))
        pygame.draw.line(screen, white, (0, 400), (600, 400))
        for pos in clicked_positions:
            draw_x(*pos)
        for pos in clicked_positions1:
            draw_o(*pos)
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                exit()
            if event.type == pygame.MOUSEBUTTONDOWN:
                count=count+1
                if count%2==1:
                    if event.pos[0] in range(0, 200):
                        if event.pos[1] in range(0, 200):
                            clicked_positions.append((0, 0))
                            grid[1]='x'
                    if event.pos[0] in range(200, 400):
                        if event.pos[1] in range(0, 200):
                            clicked_positions.append((200, 0))
                            grid[2]='x'
                    if event.pos[0] in range(400, 600):
                        if event.pos[1] in range(0, 200):
                            clicked_positions.append((400, 0))
                            grid[3]='x'
                    if event.pos[0] in range(0, 200):
                        if event.pos[1] in range(200, 400):
                            clicked_positions.append((0, 200))
                            grid[4]='x'
                    if event.pos[0] in range(200, 400):
                        if event.pos[1] in range(200, 400):
                            clicked_positions.append((200, 200))
                            grid[5]='x'
                    if event.pos[0] in range(400, 600):
                        if event.pos[1] in range(200, 400):
                            clicked_positions.append((400, 200))
                            grid[6]='x'
                    if event.pos[0] in range(0, 200):
                        if event.pos[1] in range(400, 600):
                            clicked_positions.append((0, 400))
                            grid[7]='x'
                    if event.pos[0] in range(200, 400):
                        if event.pos[1] in range(400, 600):
                            clicked_positions.append((200, 400))
                            grid[8]='x'
                    if event.pos[0] in range(400, 600):
                        if event.pos[1] in range(400, 600):
                            clicked_positions.append((400, 400))
                            grid[9]='x'

                else:               
                    if event.pos[0] in range(0, 200):
                        if event.pos[1] in range(0, 200):
                            clicked_positions1.append((100, 100))
                            grid1[1]='o'
                    if event.pos[0] in range(200, 400):
                        if event.pos[1] in range(0, 200):
                            clicked_positions1.append((300, 100))
                            grid1[2]='o'
                    if event.pos[0] in range(400, 600):
                        if event.pos[1] in range(0, 200):
                            clicked_positions1.append((500, 100))
                            grid1[3]='o'
                    if event.pos[0] in range(0, 200):
                        if event.pos[1] in range(200, 400):
                            clicked_positions1.append((100, 300))
                            grid1[4]='o'
                    if event.pos[0] in range(200, 400):
                        if event.pos[1] in range(200, 400):
                            clicked_positions1.append((300, 300))
                            grid1[5]='o'
                    if event.pos[0] in range(400, 600):
                        if event.pos[1] in range(200, 400):
                            clicked_positions1.append((500, 300))
                            grid1[6]='o'
                    if event.pos[0] in range(0, 200):
                        if event.pos[1] in range(400, 600):
                            clicked_positions1.append((100, 500))
                            grid1[7]='o'
                    if event.pos[0] in range(200, 400):
                        if event.pos[1] in range(400, 600):
                            clicked_positions1.append((300, 500))
                            grid1[8]='o'
                    if event.pos[0] in range(400, 600):
                        if event.pos[1] in range(400, 600):
                            clicked_positions1.append((500, 500))
                            grid1[9]='o'
                            
        if grid[1]==grid[2]==grid[3]=='x':
            screen.fill((0,0,0))
            show_text('Game Over: X Wins',150,300,blue)
        if grid[4]==grid[5]==grid[6]=='x':
            screen.fill((0,0,0))
            show_text('Game Over: X Wins',150,300,blue)
        if grid[7]==grid[8]==grid[9]=='x':
            screen.fill((0,0,0))
            show_text('Game Over: X Wins',150,300,blue)
        if grid[1]==grid[4]==grid[7]=='x':
            screen.fill((0,0,0))
            show_text('Game Over: X Wins',150,300,blue)
        if grid[2]==grid[5]==grid[8]=='x':
            screen.fill((0,0,0))
            show_text('Game Over: X Wins',150,300,blue)
        if grid[3]==grid[6]==grid[9]=='x':
            screen.fill((0,0,0))
            show_text('Game Over: X Wins',150,300,blue)
        if grid[1]==grid[5]==grid[9]=='x':
            screen.fill((0,0,0))
            show_text('Game Over: X Wins',150,300,blue)
        if grid[3]==grid[5]==grid[7]=='x':
            screen.fill((0,0,0))
            show_text('Game Over: X Wins',150,300,blue)

        if grid1[1]==grid1[2]==grid1[3]=='o':
            screen.fill((0,0,0))
            show_text('Game Over: O Wins',150,300,blue)
        if grid1[4]==grid1[5]==grid1[6]=='o':
            screen.fill((0,0,0))
            show_text('Game Over: O Wins',150,300,blue)
        if grid1[7]==grid1[8]==grid1[9]=='o':
            screen.fill((0,0,0))
            show_text('Game Over: O Wins',150,300,blue)
        if grid1[1]==grid1[4]==grid1[7]=='o':
            screen.fill((0,0,0))
            show_text('Game Over: O Wins',150,300,blue)
        if grid1[2]==grid1[5]==grid1[8]=='o':
            screen.fill((0,0,0))
            show_text('Game Over: O Wins',150,300,blue)
        if grid1[3]==grid1[6]==grid1[9]=='o':
            screen.fill((0,0,0))
            show_text('Game Over: O Wins',150,300,blue)
        if grid1[1]==grid1[5]==grid1[9]=='o':
            screen.fill((0,0,0))
            show_text('Game Over: O Wins',150,300,blue)
        if grid1[3]==grid1[5]==grid1[7]=='o':
            screen.fill((0,0,0))
            show_text('Game Over: O Wins',150,300,blue)
        pygame.display.update()
while True:
    red=(255,0,0)
    blue=(0,0,255)
    screen.fill((0,0,0))
    pygame.draw.rect(screen, red, (50,250,200,100))
    pygame.draw.rect(screen, red, (350,250,200,100))
    show_text('Play', 120,285,blue)
    show_text('Quit', 420,285,blue)
    for event in pygame.event.get():
        if event.type==pygame.MOUSEBUTTONDOWN:
            if 50<event.pos[0]<250 and 250<event.pos[1]<350:
                print('play')
                screen.fill((0,0,0))
                tictactoe()
            if 350<event.pos[0]<550 and 250<event.pos[1]<350:
                pygame.quit()
        if event.type==pygame.QUIT:
            pygame.quit()
            exit()
    pygame.display.update()
