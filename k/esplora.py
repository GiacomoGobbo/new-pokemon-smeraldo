# robot a Kanto: parla con tutti (TIPO=parla) o calpesta tutti i punti evento (TIPO=tocca); segnala blocchi, uscite strane e scritte
# ROM=k/uni.gba TIPO=parla I=0 N=4 python esplora.py
import os,time,json
S_=os.environ['SMERALDO'];I=int(os.environ.get('I',0));N=int(os.environ.get('N',1));TIPO=os.environ.get('TIPO','parla')
exec(open(S_+'/k/lib3.py').read().replace("ROM='k/uni.gba'","ROM=os.environ['ROM']"));sys.path.insert(0,'net');import sy
exec(open('k/lott.py').read())
R0=open(os.environ['ROM'],'rb').read();u32=lambda a:struct.unpack_from('<I',R0,a&0x1ffffff)[0];u16=lambda a:struct.unpack_from('<H',R0,a&0x1ffffff)[0];s16=lambda a:struct.unpack_from('<h',R0,a&0x1ffffff)[0];u8=lambda a:R0[a&0x1ffffff]
p8=lambda v:0x8000000<=v<0xa000000
import re
GT=u32(0x808bf6c) if 0 else None
HDR,*_=__import__('pickle').load(open('k/w.pk','rb'))
d=bytearray(R0)
for f in('StandardWildEncounter',)+(('CheckForTrainersWantingBattle',) if TIPO!='lotte' else ()):a=sy.find(f)[0]&0x1fffffe;d[a:a+4]=b'\0\x20\x70\x47'
ROM='k/_e%d.gba'%os.getpid();open(ROM,'wb').write(d);boot(os.environ.get('SAVN','evento.sav'));os.remove(ROM)
ST_=('k/_e%d.st'%os.getpid()).encode();e.L.e_save(ST_);CTL=0x3000f2c;cb=lambda:L.r32(0x30022c4)&~1
D8={(0,-1):64,(0,1):128,(-1,0):32,(1,0):16}
LAV=[]
for (g,m),h in sorted(HDR.items()):
    ev_=u32(h+4);l=u32(h);w,hh,_,mp=[u32(l+4*i) for i in range(4)];no,nw,nc,nb=[u8(ev_+i) for i in range(4)]
    if g==0:continue
    g+=34
    col=lambda x,y:3 if not(0<=x<w and 0<=y<hh) else u16(mp+2*(y*w+x))>>10&3
    O=[(u8(q),s16(q+4),s16(q+6),u32(q+16)) for q in (u32(ev_+4)+24*i for i in range(no))]
    WP={(s16(u32(ev_+8)+8*i),s16(u32(ev_+8)+8*i+2)) for i in range(nw)};occ={o[1:3] for o in O}
    if TIPO=='parla':
        for i,x,y,s in O:
            if not p8(s):continue
            v=[(x-dx,y-dy,k) for (dx,dy),k in D8.items() if col(x-dx,y-dy)==0 and (x-dx,y-dy) not in WP|occ]
            v2=[(x-2*dx,y-2*dy,k) for (dx,dy),k in D8.items() if col(x-2*dx,y-2*dy)==0 and (x-2*dx,y-2*dy) not in WP|occ]
            LAV.append((g,m,'ogg',i,(v or v2 or [(x,y,None)])[0],s))
        for q in (u32(ev_+16)+12*i for i in range(nb)):
            x,y,t,s=u16(q),u16(q+2),u8(q+5),u32(q+8)
            if t<5 and p8(s):
                v=[(x-dx,y-dy,k) for (dx,dy),k in D8.items() if col(x-dx,y-dy)==0 and (x-dx,y-dy) not in WP|occ and (t==0 or (t,k) in((1,64),(2,128),(3,16),(4,32)))]
                if v:LAV.append((g,m,'cartello',(x,y),v[0],s))
    else:
        for q in (u32(ev_+12)+16*i for i in range(nc)):
            x,y,var,val,s=u16(q),u16(q+2),u16(q+6),u16(q+8),u32(q+12)
            v=[(x-dx,y-dy,k) for (dx,dy),k in D8.items() if col(x-dx,y-dy)==0 and (x-dx,y-dy) not in WP]
            if p8(s) and v:LAV.append((g,m,'punto',(x,y,hex(var),val),v[0],s,var,val))
TOT=len(LAV);LAV=LAV[I::N]
if os.environ.get('SOLO'):LAV=[q for q in LAV if q[:2] in eval(os.environ['SOLO'])]
print('mie',len(LAV),flush=True)
T0=time.time();ims=[];TX={};C={'ok':0,'muto':0,'lotta':0};foto=0;ult=None
def var_(v,n):L.e_call(sy.find('VarSet')[0],0x80008b0,0x80008d2,v,n,0,0)
def testo():
    b=bytes(L.r8(0x2021fc4+i) for i in range(1)) and bytearray()
    for i in range(400):
        c=L.r8(0x2021fc4+i)
        if c==255:break
        b.append(c)
    return bytes(b)
for q in LAV:
    g,m,ti,i,(x,y,k),s=q[:6];L.e_load(ST_);warp(g,m,x,y,170)
    if TIPO=='tocca' and q[6]>=0x4000:var_(q[6],q[7])
    p0=pos();e.run(17,k or 0);e.run(9);att=0
    if TIPO=='parla':e.run(4,1);e.run(8)
    att=L.r8(CTL)
    if not att and TIPO=='parla':
        for _ in range(3):
            e.run(4,1);e.run(14)
            if L.r8(CTL):att=1;break
        if not att:                                   # si e' spostato: script diretto
            if ti=='ogg':L.w16(0x20375f2,i);[L.w8(0x3005df0,z) for z in range(16) if L.r8(0x2037350+36*z)&1 and L.r8(0x2037350+36*z+8)==i]
            L.e_call(0x8098f0c,0x80008b0,0x80008d2,s,0,0,0);L.w8(CTL,1);att=2
    f=0;fermo=0;lot='';fine=False;L0=0
    while f<3600:
        c=cb()
        if inbat(e):
            if not lot and foto<60:
                e.run(420);ims.append(e.img());foto+=1
            z=fight(e,None,cap=9000);lot='esito %d in %d'%(z[2],z[0]);C['lotta']+=1;f+=60
            if z[2]!=1:lot+=' ???'
            if z[0]>=9000:break
            continue
        if c==OW and not L.r8(CTL):
            fermo+=1
            if fermo>4:fine=True;break
            e.run(8);f+=8;continue
        fermo=0;n=f//10
        key=1 if f<1500 else (2 if n%3 else 1) if f<2600 else (8 if n%4==0 else 2 if n%4==1 else 1 if n%4==2 else 128)
        e.run(3,key);e.run(9);f+=12
        if f%36==0:
            t=testo()
            if t and t!=ult:TX.setdefault(t,(g,m,ti,i));ult=t
    # dopo: il giocatore si muove?
    mosso=False
    if fine:
        p=pos();e.run(20)
        for d_ in(128,64,16,32):
            e.run(20,d_);e.run(10)
            if pos()!=p:mosso=True;break
            if L.r8(CTL) or cb()!=OW:mosso=True;break
    if not fine or not mosso or '???' in lot:
        print('NO',(g,m),ti,i,'da',(x,y),'fine',fine,'mosso',mosso,lot,'cb',hex(cb()),'ctl',L.r8(CTL),'pos',pos(),'att',att,hex(s),flush=True)
        im=e.img();ims.append(im)
    else:C['ok']+=1;C['muto']+=att==0
json.dump([(list(k),v) for k,v in TX.items()],open('k/_tx_%s%d.json'%(TIPO,I),'w'))
if ims:sheet(ims[:120],'k/esp_%s%d.png'%(TIPO,I),8)
print('parte',I,'di',TOT,C,'%.0fs'%(time.time()-T0),flush=True)
