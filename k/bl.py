import os,sys,json,random,time
PARTE=int(os.environ['P']);TOT=int(os.environ['T']);SP=int(os.environ.get('SP','286'));SEME=int(os.environ.get('SEME','0'));ROMX=os.environ.get('ROM')
exec(open(os.path.dirname(os.path.abspath(__file__))+'/lib3.py').read().replace('./libe2.so','./libe4.so'))
if ROMX:ROM=ROMX
from struct import pack
MF=0x3005d04;SCEL=0x803be79
boot(n='k/r_bl%d.sav'%os.getpid())
runscript(e,b'\xb6'+pack('<HBH',SP,40,0)+b'\xb7\x02')
k=0
while L.r32(MF)!=SCEL and k<4000:e.run(1,A if k%40<3 else 0);k+=1
e.run(150);st=('k/bl_%d.st'%os.getpid()).encode();L.e_save(st)
if hasattr(L,'e_vel'):L.e_vel(1)
if PARTE==0:print('pronta',k,'mia',L.r16(BM),'sua',L.r16(BM+0x58),flush=True)
t0=time.time();R=[]
def prova(m,r,snap=None):
    L.e_load(st);e.run(1+r)
    for q,mv in(((0,150),(1,m)) if not os.environ.get('MIO') else ((0,m),(1,150))):
        for i in range(4):L.w16(BM+0x58*q+12+2*i,mv);L.w8(BM+0x58*q+0x24+i,20)
        L.w16(BM+0x58*q+0x2c,600);L.w16(BM+0x58*q+0x28,400)
    # premi A finche' il turno e' finito: si torna alla scelta oppure la lotta si chiude
    via=False;ult=0;s0=None;fermo=0
    for i in range(4000):
        e.run(1,A if i%24<3 and (i<60 or via) else 0)
        f=L.r32(MF);cb=L.r32(0x30022c4)&~1
        if f!=SCEL:via=True
        if via and i>100 and (f==SCEL or cb not in(0x8038420,0x8038424)):
            if f==SCEL:
                e.run(30)
                if L.r8(0x20383fe) or L.r8(0x20383ff):return i,dict(m=m,r=r,RESTA=(L.r8(0x20383fe),L.r8(0x20383ff)))
            return i,None
    return i,dict(m=m,r=r,pc=hex(L.e_pc()),mf=hex(L.r32(MF)),anim=L.r8(0x20383fd),cb=hex(L.r32(0x30022c4)),scr=hex(L.r32(0x2024214)),exe=hex(L.r32(0x2024068)))
if __name__=='__main__':
    n=0
    for m in range(1+PARTE,355,TOT):
        i,b=prova(m,random.Random(SEME*1000+m).randrange(60));n+=i
        if b:
            R.append(b);print('BLOCCO',b,flush=True);e.img().save('k/bl_%d.png'%m)
        if time.time()-t0>float(os.environ.get('MAX','85')):print('fermo a',m);break
    print('parte',PARTE,'fine, fotogrammi',n,'sec',round(time.time()-t0),'blocchi',len(R))
