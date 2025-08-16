import pgzrun, random
WIDTH, HEIGHT=400,400
TITLE="GRADIENT"

def draw():
    r=10
    g=255
    b=random.randint(0,255)
    w=390
    h=133
    for i in range(25):
        box=Rect((0,0),(w,h))
        box.center=WIDTH/2, HEIGHT/2
        screen.draw.rect(box,(r,g,b))
        w=w-10
        h=h+10
        r=r+10
        g=g-10



pgzrun.go()
