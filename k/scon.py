# in grotta: salva dal menu, ricarica, esce; poi sconfitta contro un selvatico
import os
exec(open(os.environ['SMERALDO']+'/k/lib3.py').read().replace("ROM='k/uni.gba'","ROM=os.environ['ROM']"))
boot();ims=[];ST_=b"k/_sc.st";L.e_save(ST_)
def perid(g,m,i,n=300):fisso();runscript(e,b'\x39'+bytes([g,m,i])+H(0xffff)+H(0xffff)+b'\x27\x6c\x02');e.run(n)
def passi(d,n):
    for _ in range(n):e.run(17,d);e.run(8)
def t(k,n=20):e.run(4,k);e.run(n)
def salva():
    e.run(4,8);e.run(60)
    for i in range(9):
        if L.r8(0x2037610+L.r8(0x203760e))==5:break
        t(128,12)
    for i in range(14):t(1,70)
    for i in range(5):t(2,40)
    n='k/sc_%d.sav'%os.getpid();L.e_savdump(n.encode());boot(n);os.remove(n)
import sys;sys.path.insert(0,'net');import sy
T=sy.find('TrySavingData')[0]
for nome,centro,g,m,i,dst in(('Diglett',(39,4,8,4),35,38,0,(37,29)),('Primisola/Brace',(66,0,8,5),35,97,0,None),('Grotta Gelata',(69,1,8,4),35,110,0,None),('Grotta Perduta',(65,3,8,4),36,12,0,None)):
    boot() if 0 else L.e_load(ST_);warp(*centro);perid(g,m,i);a=pos()
    if 1:
        salva();b=pos();e.run(30);im=e.img();ims.append(im)
        passi(64,1);passi(128,1);e.run(30,128);e.run(250);c=pos();ims.append(e.img())
        print('OK ' if b==a and c[:2]!=a[:2] else '???',nome,'salvato in',a,'ricaricato',b,'uscito',c)
    perid(g,m,i)
    n=L.r8(0x20244e9)
    for q in range(n):L.w16(0x20244ec+100*q+0x56,1 if q==0 else 0)
    runscript(e,b'\xb6'+H(143)+bytes([90])+H(0)+b'\xb7\x02');k=0
    while k<9000:
        if inbat(e) and k%60==0 and L.r16(BM+0x28)>1:L.w16(BM+0x28,1);L.w16(BM+12,33);L.w8(BM+0x24,20);[L.w16(BM+4+2*z,1) for z in range(4)]
        e.run(3,1);e.run(9);k+=12
        if k>1500 and L.r32(0x30022c4)&~1==OW and not L.r8(0x3000f2c):break
    ims.append(e.img());hp=[L.r16(0x20244ec+100*q+0x56) for q in range(n)]
    print('OK ' if all(hp) else '???',nome,'sconfitta -> ',pos(),'PS',hp)
sheet(ims,'k/scon.png',6)
