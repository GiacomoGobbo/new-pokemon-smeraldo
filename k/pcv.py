# schermo del PC a Kanto, Settipelago e Hoenn: acceso, spento
import os
exec(open(os.environ['SMERALDO']+'/k/lib3.py').read().replace("ROM='k/uni.gba'","ROM=os.environ['ROM']"))
boot();ims=[]
for g,m,x,y in((39,4,11,2),(65+2,2,11,2),(66,0,12,2),(2,2,10,2)) if 0 else [eval(q) for q in os.environ['PP'].split(';')]:
    warp(g,m,x,y,330);e.run(4,64);e.run(20);ims.append(e.img());e.run(4,1);e.run(50)
    for i in range(3):ims.append(e.img());e.run(40 if i else 6)
    for i in range(4):e.run(4,1);e.run(70)
    ims.append(e.img())
    for i in range(9):e.run(4,2);e.run(80)
    ims.append(e.img());print((g,m),pos())
sheet(ims,os.environ['OUTP'],6)
