# il vaso del mercato: caramelle una volta sola, zaino pieno, salvataggio
import os
exec(open(os.environ['SMERALDO']+'/k/lib3.py').read().replace("ROM='k/uni.gba'","ROM=os.environ.get('ROM','k/uni.gba')"))
C=os.environ.get('C','normale');boot();ims=[]
key=lambda:L.r32(L.r32(0x3005d90)+0xac)&0xffff
fl=lambda f:L.r8(L.r32(0x3005d8c)+0x1270+(f>>3))>>(f&7)&1
B_=lambda:L.r32(0x3005d8c)+0x560                       # tasca Strumenti: 30 posti
n=lambda:sum(L.r16(B_()+4*i+2)^key() for i in range(30) if L.r16(B_()+4*i)==68)
warp(0,1,4,44);e.run(4,32);e.run(30);print(C,pos(),'caramelle',n(),end=' ')
if C=='pieno':
    veri=[(L.r16(B_()+4*i),L.r16(B_()+4*i+2)) for i in range(30)]
    for i in range(30):L.w16(B_()+4*i,13+i%5);L.w16(B_()+4*i+2,99^key())
def esamina():
    for i in range(12):
        e.run(4,A if i<1 or i>=1 and i<6 else B);e.run(70);ims.append(e.img())
    e.run(60)
esamina();print('->',n(),'flag',fl(0x3a),end=' ')
if C=='pieno':
    for i,(a,b) in enumerate(veri):L.w16(B_()+4*i,a);L.w16(B_()+4*i+2,b)
esamina();print('->',n(),'flag',fl(0x3a),end=' ')
p=pos();e.run(40,16);e.run(20);print('si muove',pos()!=p)
sheet(ims,'k/vaso_%s.png'%C,6)
