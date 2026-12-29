# lanci di Ball: dopo ogni lancio, al menu, non deve restare nessuna animazione in sospeso
import os
exec(open(__import__('os').environ.get('SMERALDO','.')+'/k/bf.py').read().split("if __name__")[0])
import random
FOTO=os.environ.get('FOTO');rg=random.Random(P+9);BALL=[4,3,2,11,6,7,8,12][P]
def al_menu(mx=4000):
    for n in range(400):
        if L.r32(MF)!=SCEL:break
        e.run(1,0)
    else:return 'no'
    for n in range(mx):
        if L.r32(MF)==SCEL and L.r32(0x2024068)&1 and L.r8(0x20383fd)==0 and n>5:e.run(40);return True
        if L.r32(0x30022c4)&~1 not in INB and n>400 and L.r32(0x30022c4)&~1==OW:return False
        e.run(1,B if n%24<3 else 0)
    return None
L.e_load(base_);runscript(e,b''.join(b'\x44'+pack('<HH',b,99) for b in(1,2,3,4))+b'\x02');e.run(20)
def inizio(sp,lv):
    runscript(e,b'\xb6'+pack('<HBH',sp,lv,0)+b'\xb7\x02')
    for k in range(3000):
        if L.r32(MF)==SCEL:break
        e.run(1,A if k%30<3 else 0)
    e.run(150)
inizio(150,70);S=b'k/pb_%d.st'%os.getpid();L.e_save(S);ims=[]
# apre lo zaino e cerca la tasca delle Ball
def f():
    if FOTO and P==0 and len(ims)<30:ims.append(e.img())
    return
no=0;lanci=appesi=blocchi=presi=0;t0=time.time();j=0
while time.time()-t0<float(os.environ.get("MAX","80")):
    L.e_load(S);j+=1;e.run(rg.randrange(1,60));prese=j%4==0
    for giro in range(4):
        L.w16(BM+0x58+0x28,1 if prese else 300);
        if prese:L.w32(BM+0x58+0x4c,3)
        for i in range(4):L.w16(BM+0x58+12+2*i,rg.choice([33,45]));L.w8(BM+0x58+0x24+i,20)
        L.w16(BM+0x28,L.r16(BM+0x2c));L.w8(BM+0x58+0x24,20)
        e.run(3,R);e.run(12);e.run(3,A);e.run(90);f()
        tasca=L.r8(0x203ce5d) if 0 else 0
        if giro==0:
            e.run(3,R);e.run(40)
            for _ in range([1,2,5,6][P%4]):e.run(3,D);e.run(8)
            f()
        e.run(3,A);e.run(25);f();e.run(3,A);e.run(rg.randrange(1,20))
        r=al_menu();f()
        if r=='no':no+=1;break
        lanci+=1
        if r is None:blocchi+=1;print('BLOCCO',hex(L.r32(0x20383f0)),L.r8(0x20383fe));break
        if r is False:presi+=1;break
        if L.r8(0x20383fe) or L.r8(0x20383ff):appesi+=1;break
if ims:sheet(ims[:24],'k/pb.png',6)
print('parte',P,'lanci',lanci,'animazioni appese',appesi,'blocchi',blocchi,'usciti',presi,'non lanciate',no)
