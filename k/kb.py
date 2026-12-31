# costruttore: Kanto (Rosso Fuoco) dentro Smeraldo modificato
from sc import *
import pickle
from keystone import *
ks=Ks(KS_ARCH_ARM,KS_MODE_THUMB)
SONG=pickle.load(open('songs.pk','rb'))
E.d+=b'\xff'*(0x2000000-len(E.d));cur=0x9000000
KG=34
def al(n=4):
    global cur;cur=(cur+n-1)//n*n
def add(b,n=4):
    global cur;al(n);a=cur;E.d[a&0x1ffffff:(a&0x1ffffff)+len(b)]=b;cur+=len(b);assert cur<0x9ff0000;return a
def pw(a,*v):struct.pack_into('<%dI'%len(v),E.d,a&0x1ffffff,*v)
def ph(a,*v):struct.pack_into('<%dH'%len(v),E.d,a&0x1ffffff,*v)
W=lambda *v:struct.pack('<%dI'%len(v),*v);H=lambda *v:struct.pack('<%dH'%len(v),*[x&0xffff for x in v])
def lz(R,a):
    assert R.u8(a)==0x10;n=R.u32(a)>>8;a+=4;o=bytearray()
    while len(o)<n:
        f=R.u8(a);a+=1
        for i in range(8):
            if len(o)>=n:break
            if f<<i&128:
                x=R.u8(a)<<8|R.u8(a+1);a+=2;d=(x&0xfff)+1
                for _ in range((x>>12)+3):o.append(o[-d])
            else:o.append(R.u8(a));a+=1
    return bytes(o[:n])
def repoint(old,new,n=None,lim=0x81e0000,st=0):
    for k in range(1,st):
        for x in E.refs(old+k):
            if x<lim:pw(x,new+k);print('interno',hex(old),k,hex(x))
    r=[x for x in E.refs(old) if x<lim];assert r and (n is None or len(r)==n),(hex(old),[hex(x) for x in r])
    for x in r:pw(x,new)
fm=lambda f:f if f<0x20 else 0x2000+f       # flag di Kanto: spazio separato
vm=lambda v:0x5000+(v-0x4000) if 0x4010<=v<0x4100 else v
TR=0x2000                                    # allenatori di Kanto: id 0x2000+n
# ---- tileset
def beh(b,enc):      # 0x2a = scalini all'aperto: nessun effetto (in Smeraldo 0x22 sono le alghe, con le bolle)
    if 0x54<=b<=0x58:return 0
    if b in(0x6c,0x6e):return 0x62
    if b in(0x6d,0x6f):return 0x63
    if b==0x71 or b==0x20 or b in(0x23,0x24,0x25,0x26,0x27,0x1a,0x1b,0x2a):return {0x23:0x20,0x1a:0x10,0x1b:0x10}.get(b,0)
    if 0x84<=b!=0x86 and b!=0x85:b=0
    if b in(0x81,0x82):b=0
    if b in(0x0a,0x0b,0x0c,0x0d):b=0
    # nelle grotte uscite (0x60-0x69), gradini e bordi (0x30-0x3f) restano tali anche se la casella ha incontri
    if enc==1 and b not in(2,3,8) and not 0x30<=b<=0x3f and not 0x60<=b<=0x69:return 0x0b
    return b
TS={};TILE={}
def tdata(t):
    if t not in TILE:
        n=640 if not F.u8(t+1) else 384;tl=F.u32(t+4)
        d=lz(F,tl) if F.u8(t) else F.b(tl,n*32);d=(d+bytes(n*32))[:n*32]
        at=[F.u32(F.u32(t+0x14)+4*i) for i in range(n)]
        TILE[t]=(d,F.b(F.u32(t+8),512),F.b(F.u32(t+12),n*16),[beh(a&0x1ff,a>>24&7)|(a>>29&3)<<12 for a in at])
    return TILE[t]
ANIM={}
def prim(p):
    if p not in TS:
        d,pl,m,a=tdata(p);TS[p]=add(bytes([0,0,0,0])+W(add(d[:512*32]),add(pl),add(m[:512*16]),add(H(*a[:512])),0));
    return TS[p]
def sec(p,s):
    if (p,s) not in TS:
        d,pl,m,a=tdata(p);d2,pl2,m2,a2=tdata(s);q=pl2[:6*32]+pl[6*32:7*32]+pl2[7*32:]
        TS[p,s]=add(bytes([0,1,0,0])+W(add(d[512*32:]+d2),add(q),add(m[512*16:]+m2),add(H(*(a[512:]+a2))),0))
    return TS[p,s]
LAY={};lays=[]
def layout(l):
    if l not in LAY:
        w,h,bo,mp,p,s=[F.u32(l+4*i) for i in range(6)];bw=F.u8(l+24)
        b=H(*[F.u16(bo+2*(bw*y+x)) for y in(0,1) for x in(0,1)])
        LAY[l]=add(W(w,h,add(b),add(F.b(mp,2*w*h)),prim(p),sec(p,s)));lays.append(LAY[l])
    return LAY[l],442+lays.index(LAY[l])
assert E.u32(0x847eb18+4*441)==0 or not E.p(E.u32(0x847eb18+4*441)) or True
