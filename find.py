import pgzrun
import random
from time import time
WIDTH=800
HEIGHT=600
satelites=[]
lines=[]
next_satelite=0
star_time=0
total_time=0
end_time=0
for i in range(8):
   satelite=Actor("satelite")
   satelite.pos=random.randint(10,770),random.randint(10,550)
   satelites.append(satelite)
start_time=time()
    
def draw():   
    global total_time 

    screen.blit ("galaxy",(0,0))
    number=1
    for sat in satelites:
        sat.draw()
        screen.draw.text(str(number),(sat.pos[0],sat.pos[1]+20))
        number=number+1
    for line in lines:
        screen.draw.line(line[0],line[1],(255,255,255))
    if next_satelite<8:
        total_time=time()-start_time
        screen.draw.text(str(total_time),(10,10),fontsize=30)
    else:
        screen.draw.text(str(total_time),(10,10),fontsize=30)
def update():
    pass
def on_mouse_down(pos):
    global next_satelite,lines
    if next_satelite < 8: 
        if satelites[next_satelite].collidepoint(pos):
          if next_satelite:
              lines.append((satelites[next_satelite-1].pos,satelites[next_satelite].pos))
          next_satelite=next_satelite+1
        else:
            lines=[]
            next_satelite=0


pgzrun.go()