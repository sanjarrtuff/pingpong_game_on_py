###у меня в голове не было идей как сделать так, чтобы вторая платформа двигалась
##за мячом, поэтому будем играть с так называемой стенкой в так называемый полупонг
import random
import pygame as pg 
#пишу так, чтобы не писать каждый раз pygame(да, я ленивый)
#дальше создаем экран и чтобы название сверху было
pg.init()
pg.font.init()
#тут у меня все константы
title = 'Понг' #тут все про экран
screen_width = 1000
screen_height = 600

score = 0

arial_font_path = pg.font.match_font('arial')
arial_font_48 = pg.font.Font(arial_font_path, 48)
arial_font_36 = pg.font.Font(arial_font_path, 36)
fps = 60
clock = pg.time.Clock()# создаем "ограничитель фпса"

white = (255, 255, 255)
black = (0, 0, 0)
#тут у меня параметры ракетки
platform_width = 100
platform_height = 15
platform_rect = pg.rect.Rect(screen_width/2 - platform_width/2, screen_height - platform_height*2, platform_width, platform_height)
#крч выше переменная это позиция нашей ракетки, я понятия не имею как оно работает, делал по гайду из инета и так ничего и не понял
platform_speed = 10

screen = pg.display.set_mode([screen_width, screen_height])#собственно сам экран
pg.display.set_caption(title)#название сверху

circle_radius = 10 #создание мячика
circle_rect = pg.rect.Rect(screen_width/2 - circle_radius, screen_height/2 - circle_radius, circle_radius*2, circle_radius*2)

circle_first_collide = False

circle_speed = 10
circle_speedx = 0
circle_speedy = circle_speed
#дальше будет цикл в котором будет игровая логика
running = True #это нужно для вечного цикла, хотя можно было бы обойтись и без этой переменной, но мне чота лень
game_over = False 
#вся вот эта бредятина внизу до команды continue нужна для закрытия игры через "esc" или через кнопку на экране
while running:
    for event in pg.event.get():
        if event.type == pg.QUIT:
            running = False
            continue
        elif event.type == pg.KEYDOWN:
            if event.key == pg.K_ESCAPE:
                running = False
                continue
            
            elif event.key == pg.K_r:#тут в условии все отвечает за перезапуск
                game_over = False
            
                platform_rect.centerx = screen_width / 2
                platform_rect.bottom = screen_height - platform_height
            
                circle_rect.center = [screen_width/2, screen_height / 2]
                circle_speedx = 0
                circle_speedy = circle_speed
                score = 0
                circle_first_collide = False
                
    screen.fill(black) #это нужно чтобы не оставался след от ракетки при ее движении
    
    if not game_over:
        keys = pg.key.get_pressed()
        
        if keys[pg.K_a]: #проверка на движение влево
            platform_rect.x -= platform_speed
        elif keys[pg.K_d]:# проверка на право
            platform_rect.x += platform_speed
        
        if platform_rect.colliderect(circle_rect):#это у нас первый отскок, чтобы мяч отскачил в случайную сторону
            if not circle_first_collide:
                if random.randint(0, 1) == 0:
                    circle_speedx = circle_speed
                else:
                    circle_speedx = -circle_speed
                    
                circle_first_collide = True 
                
            circle_speedy = -circle_speed
        
            score += 1
        
        pg.draw.rect(screen, white, platform_rect)
    
    circle_rect.x += circle_speedx
    circle_rect.y += circle_speedy
    
    if circle_rect.bottom >= screen_height:
        game_over = True
        circle_speedy = -circle_speed
    elif circle_rect.top <= 0:
        circle_speedy = circle_speed
    elif circle_rect.left <= 0:
        circle_speedx = circle_speed
    elif circle_rect.right >= screen_width:
        circle_speedx = -circle_speed
        
    pg.draw.circle(screen, white, circle_rect.center, circle_radius)
    
    score_surface = arial_font_48.render(str(score), True, white)
    if not game_over:
            screen.blit(score_surface, [screen_width/2 - score_surface.get_width()/2, 15])
    else:
        retry_surface = arial_font_36.render('Нажмите R для перезапуска', True, white)
        screen.blit(score_surface, [screen_width/2 - score_surface.get_width()/2, screen_height/3])
        screen.blit(retry_surface, [screen_width/2 - retry_surface.get_width()/2, screen_height/3 + score_surface.get_height()])
    
    clock.tick(fps)#это надо чтобы ракетка не двигалась очень быстро
    
    pg.display.flip()

pg.quit()