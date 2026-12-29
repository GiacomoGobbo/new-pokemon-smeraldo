# lotte selvatiche casuali: cerca blocchi
import os,sys,random,time
P=int(os.environ.get('P','0'));SEME=int(os.environ.get('SEME','0'));MAX=float(os.environ.get('MAX','85'));RX=os.environ.get('ROM');CASO=os.environ.get('CASO')
exec(open(os.path.dirname(os.path.abspath(__file__))+'/lib3.py').read().replace('./libe2.so','./libe4.so'))
if RX:ROM=RX
from struct import pack
MF=0x3005d04;SCEL=0x803be79;INB=(0x8038420,0x8038424)
boot(n='k/r_bf%d.sav'%os.getpid());L.e_vel(1)
PP=0x20244ec;PC=0x20244e9   # squadra
M=[None,(0,16,10,10),(0,24,20,10),(0,19,20,10)][P%4]
if M:warp(*M)
base_=('k/bf_%d.st'%os.getpid()).encode();L.e_save(base_)
SPEC=list(range(1,255))+list(range(277,412))
def crea(rg):
    L.e_load(base_);e.run(1+rg.randrange(40))
    mie=[(rg.choice(SPEC),rg.randint(5,60)) for _ in range(3)]
    if rg.random()<.5:mie=[(a,rg.randint(4,14)) for a,_ in mie]
    lv=max(2,min(80,mie[0][1]+rg.randint(-8,12)));s=rg.choice(SPEC)
    for i in range(0,600,4):L.w32(PP+i,0)
    L.w8(PC,0);runscript(e,b''.join(b'\x79'+pack('<HBHIIB',a,b,rg.choice([0,0,133,139,142,157,175,179,183,187,197,200]),0,0,0) for a,b in mie)+b'\x02');e.run(30)
    runscript(e,b'\xb6'+pack('<HBH',s,lv,rg.choice([0,0,139,142,133]))+b'\xb7\x02')
    return mie,(s,lv)
def lotta(seme,ms=None):
    rg=random.Random(seme);mie,av=crea(rg);t=0;ult=0;vv=None;visto=False;i=0;turni=0;stato=None;fin=None;log=[]
    while turni<14 and i<40000:
        f=L.r32(MF);cb=L.r32(0x30022c4)&~1
        if cb in INB:visto=True
        if visto and cb==OW:return i,turni,None
        if f==SCEL and not L.r32(0x2024068)&0xf1f0 and L.r32(0x2024068)&1:
            # menu del giocatore: LOTTA e una mossa a caso
            e.run(12);
            for k in rg.choice([[A,A],[A,R,A],[A,D,A],[A,D,R,A]]):e.run(3,k);e.run(10)
            i+=50;turni+=1;ult=i
            for _ in range(20):
                if L.r32(MF)!=SCEL:break
                e.run(3,A);e.run(12);i+=15
            for _ in range(3):log.append(1)
        if cb==0x81afcb8:
            # squadra: scendo e scelgo; se non va (KO) riprovo piu' giu'
            for k in rg.choice([[D],[D,D],[]])+[A]:e.run(3,k);e.run(14)
            e.run(20);e.run(3,A);e.run(60);i+=130
            if L.r32(0x30022c4)&~1==0x81afcb8:e.run(3,B);e.run(20)
            if i-ult<=1500:continue
        k=0
        if i%30<3:k=A if rg.random()<.85 else B
        for _ in range(3):e.run(1,k)
        i+=3
        v=(L.r32(0x2024214),L.r32(0x2024068),L.r8(0x20383fd),L.r32(MF),L.r16(BM+0x28),L.r16(BM+0x58+0x28),L.r32(0x20383f0),L.r32(0x30022c4))
        if v!=vv:vv=v;ult=i
        if i-ult>1500:return i,turni,dict(seme=seme,mie=mie,av=av,turno=turni,mossa=L.r16(0x20241ea),att=L.r8(0x202420b),pc=hex(L.e_pc()),mf=hex(f),anim=L.r8(0x20383fd),cb=hex(cb),scr=hex(L.r32(0x2024214)),exe=hex(L.r32(0x2024068)))
    return i,turni,None
if __name__=='__main__':
    if CASO:
        print(lotta(int(CASO)));L.e_vel(0);e.run(2);e.img().save('k/bf_caso.png');sys.exit()
    t0=time.time();n=tt=k=0
    while time.time()-t0<MAX:
        if k%50==49:print('...',P,k,tt,flush=True)
        s=(SEME*4+P)*100000+k;k+=1;i,t,b=lotta(s);n+=i;tt+=t
        if b:print('BLOCCO',b,flush=True);L.e_vel(0);e.run(2);e.img().save('k/bf_%d.png'%s);L.e_vel(1)
    print('parte',P,'mappa',pos(),'lotte',k,'turni',tt,'fotogrammi',n)
