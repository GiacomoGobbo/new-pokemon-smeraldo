# attraversa davvero ogni passaggio di Kanto e Settipelago (uscite, scale, porte, botole) e controlla dove si arriva
# ROM=k/uni.gba I=parte N=parti [SOLO=gruppi] python varchi.py
import os,time
S_=os.environ['SMERALDO'];I=int(os.environ.get('I',0));N=int(os.environ.get('N',1))
os.chdir(S_+'/k');import sys;sys.path.insert(0,S_+'/k')
from kb import *
from kb import F
G_={(g,m):h for g,m,h in maps(F)};LAV=[]
for k,h in sorted(G_.items()):
    l=F.u32(h);w,hh=F.u32(l),F.u32(l+4);d=F.u32(l+12);p,s=F.u32(l+16),F.u32(l+20)
    def at(x,y):
        c=F.u16(d+2*(y*w+x));t=c&0x3ff;ts,n=(p,t) if t<640 else (s,t-640);return F.u32(F.u32(ts+0x14)+4*n)&0x1ff,c>>10&3
    if k[0] in(0,2) and k[1]==0 and k[0]==0:continue
    W_=[(F.s16(q),F.s16(q+2),F.u8(q+5),(F.u8(q+7),F.u8(q+6))) for q in ev(F,h)[1]]
    for i,(x,y,wi,to) in enumerate(W_):
        if not(0<=x<w and 0<=y<hh) or to not in G_ or k[0]==0:continue
        b=at(x,y)[0];T=[(F.s16(q),F.s16(q+2)) for q in ev(F,G_[to])[1]]
        if b in(0x62,0x6c,0x6e):v=[(x,y,'D')]
        elif b in(0x63,0x6d,0x6f):v=[(x,y,'S')]
        elif b==0x64:v=[(x,y,'U')]
        elif b==0x65:v=[(x,y,'G')]
        elif b in(0x60,0x61,0x66,0x67,0x69,0x6a,0x6b):
            v=[(x-dx,y-dy,t) for dx,dy,t in((0,-1,'U'),(0,1,'G'),(-1,0,'S'),(1,0,'D')) if 0<=x-dx<w and 0<=y-dy<hh and at(x-dx,y-dy)[1]==0 and not any(q[:2]==(x-dx,y-dy) for q in W_)]
            if b==0x69:v=[q for q in v if q[2]=='U']
        else:continue
        LAV.append((k,i,b,(x,y),v,to,T[wi] if wi<len(T) else None))
print('passaggi',len(LAV));TUTTI=LAV
if os.environ.get('SOLO'):LAV=[l for l in LAV if l[0][0] in eval(os.environ['SOLO'])]
LAV=LAV[I::N];R0=os.environ['ROM']
exec(open(S_+'/k/lib3.py').read().replace("ROM='k/uni.gba'","ROM=os.environ['ROM']"));sys.path.insert(0,'net');import sy
d=bytearray(open(R0,'rb').read())                          # copia di prova: niente incontri ne' sfide
for f in('StandardWildEncounter','CheckForTrainersWantingBattle'):a=sy.find(f)[0]&0x1fffffe;d[a:a+4]=b'\0\x20\x70\x47'
ROM='k/_v%d.gba'%os.getpid();open(ROM,'wb').write(d);boot();os.remove(ROM)
DIR={'D':16,'S':32,'U':64,'G':128};t0=time.time();ko=[];ok=0;L.e_state=None if 0 else None
for k,i,b,xy,v,to,dst in LAV:
    esito=[]
    for x,y,t in v or [(0,0,None)]:
        if t is None:esito.append('nessun accesso');break
        warp(k[0]+34,k[1],x,y,170);p=pos()
        if p!=(k[0]+34,k[1],x,y):esito.append(('partenza',p));continue
        for _ in range(3):
            e.run(24,DIR[t]);e.run(10)
            if pos()[:2]!=p[:2] or pos()[2:]!=p[2:]:break
        for _ in range(12):
            if pos()[:2]!=p[:2] or (to==k and dst and abs(pos()[2]-dst[0])+abs(pos()[3]-dst[1])<2):break
            e.run(20)
        e.run(90);q=pos();a=(q[0]-34,q[1])
        if a==to and (dst is None or abs(q[2]-dst[0])+abs(q[3]-dst[1])<3):esito=None;break
        esito.append((t,q))
    if esito is None:ok+=1
    else:ko.append(1);print('NO',k,i,hex(b),xy,'->',to,dst,esito,flush=True)
print('parte',I,'riusciti',ok,'falliti',len(ko),'%.0f s'%(time.time()-t0),flush=True)
