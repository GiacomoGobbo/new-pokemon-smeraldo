# gioca a caso a Kanto: cammina, parla, lotta contro selvatici e allenatori, entra ovunque, usa Surf e gli altri aiuti; segnala blocchi
# ROM=k/uni.gba SEME=1 TM=100 DA="[(35,37,10,10)]" python gioca.py
import os,time,random as Rn,pickle
S_=os.environ['SMERALDO'];SEME=int(os.environ.get('SEME',1));TM=float(os.environ.get('TM',100));rg=Rn.Random(SEME)
exec(open(S_+'/k/lib3.py').read().replace("ROM='k/uni.gba'","ROM=os.environ['ROM']"));sys.path.insert(0,'net');import sy
exec(open('k/lott.py').read())
R0=open(os.environ['ROM'],'rb').read();u32=lambda a:struct.unpack_from('<I',R0,a&0x1ffffff)[0];u16=lambda a:struct.unpack_from('<H',R0,a&0x1ffffff)[0];u8=lambda a:R0[a&0x1ffffff]
HDR,*_=pickle.load(open('k/w.pk','rb'));M=[(g+34,m) for g,m in sorted(HDR) if g not in(0,)]
boot(os.environ.get('SAVN','evento.sav'));CTL=0x3000f2c;cb=lambda:L.r32(0x30022c4)&~1
def campo():return cb()==OW and not L.r8(CTL)
def mappa(g,m):
    h=HDR[g-34,m];l=u32(h);w,hh,_,mp=[u32(l+4*i) for i in range(4)];return w,hh,lambda x,y:3 if not(0<=x<w and 0<=y<hh) else u16(mp+2*(y*w+x))>>10&3
T0=time.time();ims=[];VIS={};lotte=pers=n=0;guai=[];per=[]
def sblocca():
    """menu, dialoghi, lotte: si deve sempre poter tornare a camminare"""
    global lotte,pers
    f=0
    while f<5400:
        if inbat(e):
            z=fight(e,None,cap=9000);lotte+=1
            if z[2] not in(1,4,7):pers+=1
            if z[0]>=9000:return False
            f=0;continue
        if campo():
            e.run(6)
            if campo():return True
        k=f//12;key=1 if f<1500 else (2 if k%3 else 1) if f<3000 else rg.choice((1,2,2,8,128,64,16,32))
        e.run(3,key);e.run(9);f+=12
    return False
def cura():
    for i in range(L.r8(0x20244e9)):
        a=0x20244ec+100*i;L.w16(a+0x56,L.r16(a+0x58));L.w32(a+0x50,0) if hasattr(L,'w32') else None
def nuovo():
    for _ in range(40):
        g,m=rg.choice(M);w,hh,col=mappa(g,m);lib=[(x,y) for x in range(w) for y in range(min(hh,127)) if col(x,y)==0 and sum(col(x+a,y+b)==0 for a,b in((0,1),(1,0),(0,-1),(-1,0)))>1]
        if lib and w<128:x,y=rg.choice(lib);warp(g,m,x,y,200);return
ESC=0
while time.time()-T0<TM:
    nuovo();n+=1;passi=[];fermo=0;d=rg.choice((16,32,64,128))
    if not sblocca():guai.append(('avvio',pos()))
    for q in range(110):
        p=pos();VIS[p[:2]]=VIS.get(p[:2],0)+1;per.append((p,d));per=per[-12:]
        a=rg.random()
        if a<.12:e.run(4,1);e.run(10)
        elif a<.15 and q>20:e.run(4,8);e.run(20);[ (e.run(4,rg.choice((64,128))),e.run(8)) for _ in range(rg.randint(0,6))];e.run(4,1);e.run(40);[(e.run(4,2),e.run(24)) for _ in range(6)]
        else:
            if a>.7 or fermo>1:d=rg.choice((16,32,64,128))
            e.run(rg.choice((17,33,49)),d|(2 if rg.random()<.3 else 0));e.run(4)
        if not campo():
            if not sblocca():
                guai.append(('BLOCCO',pos(),hex(cb()),L.r8(CTL),per[-4:]));print('NO',SEME,guai[-1],flush=True);ims.append(e.img());e.L.e_save(('k/guaio_%d_%d.st'%(SEME,len(guai))).encode());boot(os.environ.get('SAVN','evento.sav'));break
            cura()
        fermo=fermo+1 if pos()==p else 0
        if fermo>25:
            # nessuna direzione possibile?
            z=pos();ok=False
            for d_ in(16,32,64,128)*2:
                e.run(24,d_);e.run(12)
                if pos()!=z or not campo():ok=True;break
            if not ok:guai.append(('FERMO',z));print('NO',SEME,guai[-1],flush=True);ims.append(e.img());break
            fermo=0
if ims:sheet(ims[:60],'k/gio_%d.png'%SEME,6)
print('seme',SEME,'partenze',n,'mappe viste',len(VIS),'lotte',lotte,'perse',pers,'guai',len(guai),'%.0fs'%(time.time()-T0),flush=True)
