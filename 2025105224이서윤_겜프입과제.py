import pygame
from pygame.math import Vector2
import random

pygame.init()
screen = pygame.display.set_mode((800, 800))
pygame.display.set_caption("그리드 브로드페이즈 및 대량 충돌")
clock = pygame.time.Clock()
DT = 1 / 60
font = pygame.font.SysFont(None, 24)
r=4 #원 반지름
e=1 #탄성계수
m_min=1 #질량 랜덤 하한이랑 상한
m_max=5
count=100 #갯수
cell_size=2*r
mass_rand= [random.uniform(m_min,m_max) for i in range(count)]
grid_dict= {}
grid_on=True

br=150 #폭발 범위
j0=800 #폭발강도

class Dot:
    def __init__(self, x, y, m):
        self.pos = Vector2(x, y)
        self.vel = Vector2(random.uniform(-100, 100), random.uniform(-100, 100))
        self.mass = m
        self.color_gradiant=pygame.Color(0,0,0)
        self.color_gradiant.hsva=[(m-m_min)/(m_max-m_min)*270,100,100,100]#질량으로 색깔 정하기
        


    def update(self, dt):
        self.pos += self.vel * dt
        if self.pos.x < 0 or self.pos.x > 800:
            self.vel.x *= -1
        if self.pos.y < 0 or self.pos.y > 800:
            self.vel.y *= -1

    def draw(self, surf):
        pygame.draw.circle(surf, (self.color_gradiant), self.pos, r)

dots = [Dot(random.uniform(0, 800), random.uniform(0, 800), mass_rand[i]) for i in range(count)]


running = True
while running:
    clock.tick(60)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            click_pos = Vector2(event.pos)

            print("클릭 위치", click_pos)
            for i in range (len(dots)):
                d=dots[i].pos-click_pos
                rd=d.length()
                if rd>= br or rd==0:
                    continue
                else:
                    f=1-rd/br
                    b_unit=d/rd
                    dots[i].vel+=(j0*f/dots[i].mass*b_unit)
            

        if event.type == pygame.KEYDOWN and event.key == pygame.K_g:
            
            if grid_on==True:
                grid_on=False
                print("Grid off")
            else:
                grid_on=True
                print("Grid on")
            

    if grid_on==True:
        #그리드
        grid_dict.clear()
        for i in range (len(dots)):
            cx=int(dots[i].pos.x//cell_size)
            cy=int(dots[i].pos.y//cell_size)
            grid_dict.setdefault((cx,cy),[]).append(i)
        for i in range(len(dots)):
                cx=int(dots[i].pos.x//cell_size)
                cy=int(dots[i].pos.y//cell_size)

                close_dots=[]
                
                for dx in range(-1,2):
                    for dy in range(-1,2):
                        curr_grid=(cx+dx,cy+dy)
                        close_dots.extend(grid_dict.get(curr_grid,[]))
                        
                a= dots[i]
                for j in close_dots:
                    if j>i:
                        b= dots[j]
                        d = a.pos-b.pos
                                    
                        if d.length_squared() < (2*r)**2:
                            dist = d.length()
                            if dist != 0:
                                n = d/dist
                                rel_vel= (a.vel-b.vel)*n
                                if rel_vel>0:
                                    continue
                                else:
                                    j_impact=(-1-e)*rel_vel/(1/a.mass+1/b.mass)
                                    a.vel += (j_impact/a.mass)*n
                                    b.vel -= (j_impact/b.mass)*n
                            else:
                                continue
    else:
        #브루트포스
        for i in range (len(dots)):
            for j in range(i+1,len(dots)):
                a= dots[i]
                b= dots[j]
                d = a.pos-b.pos
                
                if d.length_squared() < (2*r)**2:
                    dist = d.length()
                    if dist != 0:
                        n = d/dist
                        rel_vel= (a.vel-b.vel)*n
                        if rel_vel>0:
                            continue
                        else:
                            j_impact=(-1-e)*rel_vel/(1/a.mass+1/b.mass)
                            a.vel += (j_impact/a.mass)*n
                            b.vel -= (j_impact/b.mass)*n
                    else:
                        continue


    screen.fill((30, 30, 30))

    for wja in dots:
        wja.update(DT)
    for wja in dots:
        wja.draw(screen)
    text = font.render(f"FPS: {clock.get_fps():.1f}  N: {len(dots)}", True, (255, 255, 255))
    screen.blit(text, (10, 10))

    pygame.display.flip()

pygame.quit()