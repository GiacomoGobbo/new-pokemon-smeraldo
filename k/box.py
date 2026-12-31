# Box del PC: Pokemon presi e depositati in una regione, ritirati nell'altra; dati identici, anche dopo il salvataggio
import os,sys
exec(open(os.environ['SMERALDO']+'/k/lib3.py').read().replace("ROM='k/uni.gba'","ROM=os.environ['ROM']"))
boot('k/episodio.sav');ims=[];PP=0x20244ec;PC=0x20244e9
f=lambda:ims.append(e.img())
def t(k,n=60):e.run(4,k);e.run(n)
sq=lambda:[bytes(L.r8(PP+100*i+z) for z in range(80)) for i in range(L.r8(PC))]
def box():
    s=L.r32(0x3005d94)+4;return {(b,p):bytes(L.r8(s+80*(30*b+p)+z) for z in range(80)) for b in range(14) for p in range(30) if L.r32(s+80*(30*b+p))}
def svuota():
    for i in range(0,600,4):L.w32(PP+i,0)
    L.w8(PC,0)
def dona(l):
    for s,lv,it in l:runscript(e,b'\x79'+H(s)+bytes([lv])+H(it)+bytes(9)+b'\x02');e.run(20)
def pc(op):                            # apre il PC, "PC di ???", e sceglie la voce op
    e.run(4,64);e.run(20);t(1,120)
    for i in range(12):
        if L.r32(0x30022c4)&~1!=OW:break
        g=e.img();t(1,90)
        if menu():break
    f()
    for _ in range(op):t(128,20)
    f();t(1,260);f()
import subprocess
def menu():
    return any(L.r32(0x3005e00+40*i)&~1==TM and L.r8(0x3005e00+40*i+4) for i in range(16))
sys.path.insert(0,'net');import sy;TM=sy.find('Task_PCMainMenu')[0];print('menu',hex(TM))
def esci():
    for i in range(14):
        t(2,70)
        if L.r32(0x30022c4)&~1==OW:break
    f()
    for i in range(6):t(2,50)
def deposita(n):                       # n volte il secondo della squadra
    pc(1);
    t(128,30)
    for _ in range(n):
        f();t(1,60);f();t(1,90);f();t(1,200);f()
        t(64,30) if 0 else 0
    esci()
def ritira(n):
    pc(0)
    for _ in range(n):t(1,60);f();t(1,220);f();t(16,30)
    esci()
KANTO=(67,2,11,2);HOENN=(2,2,10,2)
def salva():
    e.run(4,8);e.run(60)
    for i in range(9):
        if L.r8(0x2037610+L.r8(0x203760e))==5:break
        t(128,12)
    for i in range(14):t(1,70)
    for i in range(5):t(2,40)
    n='k/box_%d.sav'%os.getpid();L.e_savdump(n.encode());boot(n);os.remove(n)
def confronta(nome,prima):
    d=sq()+list(box().values());ok=sorted(d)==sorted(prima);print('OK ' if ok else '!!!',nome,'squadra',len(sq()),'box',sorted(box()),'pos',pos());return ok
AR=lambda:(L.r8(0x2039d78),L.r8(0x2039d79))
def vai(area,tasto,pos_=None,ta2=16,mx=12):
    for i in range(mx):
        if AR()[0]==area and pos_ in(None,AR()[1]):return
        t(tasto if AR()[0]!=area else ta2,45)
    print('   cursore',AR(),'voluto',area,pos_)
def sposta():                          # SPOSTA POKéMON: il primo Pokemon della squadra nella seconda casella del Box, portandolo in mano
    pc(2);vai(3,64,0,32);f();t(1,150);vai(1,64,1,128);f();t(1,90);f();t(1,120);f();t(2,120);f();vai(0,32,1,16);f();t(1,90);f();t(1,120);f();esci()
random_=__import__('random').Random(5)
NUOVI=[int(q) for q in os.environ.get('NUOVI','').split(',') if q]
svuota();warp(*KANTO);dona([(25,30,13),(133,22,0),(150,60,139),(131,44,200),(6,50,0)]);A_=sq()
deposita(2);confronta('depositati 2 a Secondisola',A_)
salva();confronta('salvato e ricaricato a Secondisola',A_)
warp(*HOENN);ritira(2);confronta('ritirati 2 a Hoenn',A_);print('   box vuoti',not box())
svuota();dona([(277,15,0),(280,40,13),(373,55,139)]+[(q,60,0) for q in NUOVI][:3]);B_=sq()
deposita(len(B_)-1);confronta('depositati %d a Hoenn'%(len(B_)-1),B_);salva();warp(39,4,11,2);ritira(len(B_)-1);confronta('ritirati a Kanto (Smeraldopoli)',B_)
warp(*KANTO);deposita(1);sposta();confronta('SPOSTA a Secondisola',B_);f();warp(*HOENN);confronta('di nuovo a Hoenn',B_);ritira(1);confronta('ritirato a Hoenn',B_);salva();confronta('salvato a Hoenn',B_)
sheet(ims,'k/box.png',8)
