# grafica originale dell'episodio: meteorite, cielo, titoli; il razzo viene dal Centro Spaziale del gioco
import numpy as np,struct,math
from PIL import Image,ImageDraw,ImageFont
rng=np.random.RandomState(7)
def hx(s):return tuple(int(s[i:i+2],16)//8*8 for i in(0,2,4))
# --- tavolozze (15 colori + trasparente)
SP=[hx(x) for x in('05060f','101430','8890b8','f8f8f8')]
ROCK=[hx(x) for x in('1a1428','2c2240','443458','5c4870','78608a','947ca4','b49cbc','d4c0d4')]
GLOW=[hx(x) for x in('1c5a78','38a8c0','90f0f0')]
PALR=SP+ROCK+GLOW                         # superficie
ROCK2=[hx(x) for x in('140c24','2a1440','44205c','602c78','803c90','a058a8','c080c0','e4b0dc')]
GLOW2=[hx(x) for x in('186078','30b8c0','a0fff0')]
PALN=SP+ROCK2+GLOW2                        # nucleo
def noise(n,f):
    g=np.random.RandomState(n).rand(f,f);y,x=np.mgrid[0:32,0:32]*f/32.;i,j=y.astype(int),x.astype(int);a,b=y-i,x-j;a=a*a*(3-2*a);b=b*b*(3-2*b)
    return (g[i%f,j%f]*(1-a)*(1-b)+g[(i+1)%f,j%f]*a*(1-b)+g[i%f,(j+1)%f]*(1-a)*b+g[(i+1)%f,(j+1)%f]*a*b)
NT=.55*noise(1,4)+.3*noise(2,8)+.15*noise(3,16);NT=(NT-NT.min())/(NT.max()-NT.min())
EDG=noise(5,8)*5
STAR=np.zeros((64,64),int)
for _ in range(26):
    y,x=rng.randint(64,size=2);STAR[y,x]=rng.choice([1,2,2,3])
for y,x in((12,40),(47,15)):STAR[y,x]=3;STAR[y-1,x]=STAR[y+1,x]=STAR[y,x-1]=STAR[y,x+1]=2
def dist(cells,h,w,cx,cy):
    # distanza (con segno) dal bordo della roccia, calcolata dalle nove caselle vicine
    py,px=np.mgrid[0:16,0:16]+.5;d=np.full((16,16),99.)
    for dy in(-1,0,1):
        for dx in(-1,0,1):
            y,x=cy+dy,cx+dx;v=0<=y<h and 0<=x<w and cells[y][x]!='.'
            if not v:
                qx=np.maximum(np.maximum(dx*16-px,px-(dx*16+16)),0);qy=np.maximum(np.maximum(dy*16-py,py-(dy*16+16)),0);d=np.minimum(d,np.hypot(qx,qy))
    return d
def draw(cells):
    """cells: '.' vuoto, '#' roccia, 'o' cratere 2x2 (angolo alto sx 'O'), 'b' masso, 'c' cristallo, 's' scala luminosa"""
    h,w=len(cells),len(cells[0]);im=np.zeros((h*16,w*16),int)          # indici 0..14
    for y in range(h):
        for x in range(w):
            Y,X=np.mgrid[y*16:y*16+16,x*16:x*16+16];t=NT[Y%32,X%32];c=cells[y][x];st=STAR[Y%64,X%64].copy()
            if c!='.':
                d=dist(cells,h,w,x,y)-EDG[Y%32,X%32]*.6
                r=8+np.where(t>.72,1,0)-np.where(t<.33,1,0)-np.where(t<.13,1,0)
                r=np.where(d<5,r-1,r);r=np.where(d<2.2,10,r);r=np.where(d<.9,5,r)
                a=np.where(d<0,st,r)
            else:
                a=st
                if y and cells[y-1][x]!='.':                                  # parete sotto il bordo sud
                    dl=np.minimum(X%16 if not(x and cells[y-1][x-1]!='.') else 99,15-X%16 if not(x+1<w and cells[y-1][x+1]!='.') else 99)
                    dep=13-4*noise(9,8)[X%32,X%32]-np.maximum(0,6-dl)*1.6;yy=Y%16
                    f=7-(yy/4).astype(int)-np.where(NT[(Y*2)%32,(X*3)%32]>.6,1,0);f=np.clip(f,4,7)
                    a=np.where(yy<dep,np.where(yy>dep-1.5,4,f),st)
            im[y*16:y*16+16,x*16:x*16+16]=a
    def ell(cy,cx,ry,rx):
        y0,y1=int(cy-ry-3),int(cy+ry+4);Y,X=np.mgrid[y0:y1,int(cx-rx-3):int(cx+rx+4)];return Y,X,np.hypot((Y+.5-cy)/ry,(X+.5-cx)/rx)
    for y in range(h):
        for x in range(w):
            c=cells[y][x];cy,cx=y*16+8,x*16+8
            if c=='O':
                Y,X,r=ell(y*16+16,x*16+16,10,13);s=(Y-(y*16+16))/10.
                v=im[Y,X];v=np.where(r<1,np.where(s>.15,8,6),v);v=np.where(r<.78,np.where(s>.3,7,5),v);v=np.where((r<1)&(r>.88)&(s>.1),11,v);v=np.where((r<1)&(r>.9)&(s<-.1),4,v);im[Y,X]=v
            if c=='P' and cells[y-1][x]!='P' and cells[y][x-1]!='P':
                Y,X,r=ell(y*16+16,x*16+16,13,15);v=im[Y,X];v=np.where(r<1,4,v);v=np.where((r<1)&(r>.86),13,v);v=np.where((r<.8)&(r>.72)&((X+Y)%3>0),12,v);v=np.where(r<.35,0,v);im[Y,X]=v
            if c=='b':
                Y,X,r=ell(cy+1,cx,6.5,7);v=im[Y,X];sh=((X-cx)+(Y-cy))/9.
                v=np.where(r<1,np.clip(9-np.round(sh*2),5,11),v);v=np.where((r<1)&(r>.86),4,v);im[Y,X]=v
            if c=='c':
                for dx,hh,ww in((-3,9,3),(3,7,2),(0,13,3)):
                    for k in range(hh):
                        q=min(ww,(k+1)//2+0 if k<4 else ww)
                        for j in range(-q,q+1):
                            yy=cy+6-hh+k;xx=cx+dx+j
                            if abs(j)==q:im[yy,xx]=12
                            else:im[yy,xx]=14 if j<0 else 13
    return im
FN='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def text(im,s,size,y,col,edge,x=None):
    f=ImageFont.truetype(FN,size);m=Image.new('L',(im.shape[1],im.shape[0]));d=ImageDraw.Draw(m);w=d.textlength(s,font=f);d.fontmode='1';d.text(((im.shape[1]-w)/2 if x is None else x,y),s,font=f,fill=255);b=np.array(m)>127
    e=np.zeros_like(b)
    for dy in(-1,0,1):
        for dx in(-1,0,1):e|=np.roll(np.roll(b,dy,0),dx,1)
    im[e]=edge;im[b]=col
def meteor():
    a=np.zeros((64,64),int);Y,X=np.mgrid[0:64,0:64];cy=cx=31.5;an=np.arctan2(Y-cy,X-cx)
    R=26+2.2*np.sin(3*an+1)+1.6*np.sin(5*an)+1.0*np.sin(9*an+2);r=np.hypot(Y-cy,X-cx)
    l=(-(X-cx)*.62-(Y-cy)*.7)/26;t=NT[Y%32,X%32]
    v=np.clip(np.round(8+l*3.4+(t-.5)*2.4),4,11);a=np.where(r<R,v+1,0);a=np.where((r<R)&(r>R-1.4),5,a)
    for y,x,q in((22,24,6),(40,37,8),(26,44,4),(45,20,4),(14,36,3)):
        d=np.hypot((Y-y)*1.15,X-x);s=(Y-y+X-x)/q/1.4;a=np.where((d<q)&(r<R),np.where(d>q*.75,np.where(s>0,12,5),np.where(s>.2,8,6)),a)
    for k in range(70):                                                         # venature luminose
        p=k/70.;x=int(12+38*p);y=int(34+5*math.sin(p*9)+8*p*math.sin(p*3));
        if r[y,x]<R[y,x]-3:a[y,x]=14;a[y+1,x]=13
    return a.astype(int)
def tiles4(a):   # indici 0-15 -> tessere 4bpp
    o=b''
    for y in range(0,a.shape[0],8):
        for x in range(0,a.shape[1],8):
            t=a[y:y+8,x:x+8]
            for r in t:o+=bytes(int(r[2*i])|int(r[2*i+1])<<4 for i in range(4))
    return o
def pal16(cs):return struct.pack('<16H',0,*[(r>>3)|(g>>3)<<5|(b>>3)<<10 for r,g,b in cs],*[0]*(15-len(cs)))
def rgb(im,pal):return np.array(pal,'u1')[im]
SUP=['............................',
     '............................',
     '...........######...........',
     '.........##########.........',
     '........####PP######........',
     '........c###PP####c#........',
     '.........##########.........',
     '..........###..###..........',
     '...........##...##..........',
     '......########..#######.....',
     '.....####b####.####Oo###....',
     '....####################....',
     '....##Oo######b####oo###....',
     '....##oo######....#####.....',
     '.....#########.....###......',
     '......####b##.......##......',
     '........####.......####.....',
     '.........###......######....',
     '.........####....##b#####...',
     '......############c######...',
     '.....############Oo#####....',
     '.....##b#########oo###......',
     '......################......',
     '........############........',
     '.........##########.........',
     '..........########..........',
     '............................',
     '............................',
     '............................',
     '............................']
NUC=['........................',
     '........................',
     '.........######.........',
     '.......##########.......',
     '......c##########c......',
     '.....##############.....',
     '.....##############.....',
     '.....c############c.....',
     '......############......',
     '.......##########.......',
     '.........######.........',
     '..........####..........',
     '...........##...........',
     '...........##...........',
     '........########........',
     '.......##b####c##.......',
     '.......##########.......',
     '........###..###........',
     '........##....##........',
     '.......###....###.......',
     '......c###....###c......',
     '.......##########.......',
     '........########........',
     '.........######.........',
     '..........####..........',
     '..........####..........',
     '........................',
     '........................']
from ren2 import picE
def rocket():
    im=np.array(picE_pulito()).astype(int)
    a=im[40:136,1008:1040];b=im[40:136,1072:1104];m=(a!=b).any(2)
    m&=~((a[...,1]>a[...,0]+20)&(a[...,1]>a[...,2]-20))
    m[88:]=False                                                   # sotto c'e' il tetto
    # riempi i buchi interni riga per riga
    for y in range(96):
        q=np.where(m[y])[0]
        if len(q):m[y,q[0]:q[-1]+1]=True
    return a,m,im
def picE_pulito():
    import ren2;from PIL import ImageDraw as D_
    old=ren2.ImageDraw.Draw
    class N:
        def __init__(s,*a):pass
        def rectangle(s,*a,**k):pass
        def text(s,*a,**k):pass
    ren2.ImageDraw.Draw=N;r=picE((0,6));ren2.ImageDraw.Draw=old;return r
def quant(rgb_,n):
    im=Image.fromarray(rgb_.astype('u1')//8*8);q=im.quantize(n,dither=0);p=np.array(q.getpalette()[:n*3]).reshape(-1,3)//8*8;return np.array(q),p
def rampa():
    a,m,im=rocket();im=im.copy();z=im[40:136,1008:1040];z[m]=im[40:136,1072:1104][m];return im[8:168,904:1144]
def grad(stops,h):
    out=np.zeros((h,3));ys=[p for p,_ in stops]
    for c in range(3):out[:,c]=np.interp(np.arange(h),ys,[k[c] for _,k in stops])
    return out
BAY=np.array([[0,32,8,40,2,34,10,42],[48,16,56,24,50,18,58,26],[12,44,4,36,14,46,6,38],[60,28,52,20,62,30,54,22],[3,35,11,43,1,33,9,41],[51,19,59,27,49,17,57,25],[15,47,7,39,13,45,5,37],[63,31,55,23,61,29,53,21]])/64.-.5
def cielo():
    g=grad([(0,(4,4,14)),(150,(10,14,44)),(260,(30,60,130)),(380,(90,150,220)),(511,(190,224,248))],512);im=np.repeat(g[:,None],256,1)+BAY[np.mgrid[0:512,0:256][0]%8,np.mgrid[0:512,0:256][1]%8][...,None]*10
    im=np.clip(im,0,255)//8*8
    for _ in range(90):y=int(200*rng.rand()**1.5);x=rng.randint(256);im[y,x]=(248,248,248) if rng.rand()<.4 else (136,144,184)
    Y,X=np.mgrid[0:512,0:256]
    for cy,cx,s in((330,40,1),(365,180,1.3),(405,90,1.2),(440,215,1),(470,30,1.5),(490,150,1.4)):
        for dx,dy,r in((-22,3,9),(-9,-3,13),(8,-1,12),(22,4,8)):
            xx=(X-(cx+dx*s)+128)%256-128;d=np.hypot(xx/1.4,Y-(cy+dy*s));r*=s;b=(d<r)&(Y<cy+7*s);im[b]=(248,248,248);im[b&(Y>cy+3*s)]=(208,224,240)
    return im
def liscio(sd,fs):
    r=np.random.RandomState(sd);o=0;w=1.;t=0
    for f in fs:
        g=Image.fromarray((r.rand(max(2,f),f)*255).astype('u1')).resize((256,256),Image.BICUBIC);o=o+np.array(g)/255.*w;t+=w;w*=.5
    o=o/t;return (o-o.min())/(o.max()-o.min())
def stelle(terra=False):
    im=np.zeros((256,256,3));im[:]=(4,4,14)
    for _ in range(150):y,x=rng.randint(256,size=2);im[y,x]=[(80,88,128),(136,144,184),(248,248,248)][rng.randint(3)]
    if terra:
        Y,X=np.mgrid[0:256,0:256];r=np.hypot(X-120,Y-262);n=liscio(4,(6,9,18,40));nu=liscio(12,(8,20,44))
        a=(r<150);im[(r<158)&~a]=(16,32,72);im[(r<154)&~a]=(40,88,160)
        im[a]=(24,72,168);im[a&(n>.52)]=(48,136,72);im[a&(n>.6)]=(80,168,88);im[a&(nu>.7)]=(232,240,248);im[a&(r>144)]=(104,176,232)
        sh=(X-120)*.6+(Y-190)*.5;q=a&(sh>48);im[q]=im[q]*.5
    return im//8*8
def testo(righe):
    im=np.zeros((160,256),int);v=np.zeros((160,240),int)
    for s_,z,y in righe:text(v,s_,z,y,1,2)
    im[:,:240]=v;return im
def fumo():
    Y,X=np.mgrid[0:32,0:32];a=np.zeros((32,32),int)
    for cy,cx,r in((18,10,8),(14,18,10),(20,22,8),(22,15,8)):
        d=np.hypot(Y-cy,X-cx);a=np.where(d<r,np.maximum(a,np.where(d<r*.55,3,np.where(d<r*.8,2,1))),a)
    return a
def fiamma(k):
    Y,X=np.mgrid[0:32,0:32];L=25+4*k;w=7*(1-(Y/L))**.6 if 0 else 7*np.clip(1-Y/L,0,1)**.6;d=np.abs(X-15.5)+((Y*7+k*3)%5)*.25
    return np.where(d<w*.4,3,np.where(d<w*.72,2,np.where(d<w,1,0)))*(Y<L)
def scheggia():
    a=np.zeros((16,16),int);P=Image.new('L',(16,16));ImageDraw.Draw(P).polygon([(3,5),(9,1),(14,7),(11,14),(4,12)],fill=1);b=np.array(P);Y,X=np.mgrid[0:16,0:16];a=np.where(b,np.clip(12-(X+Y)//3,6,12),0);return a
def scia():
    a=np.zeros((32,32),int);
    for i in range(28):
        w=1 if i<16 else 2
        for j in range(w):a[2+i,29-i+j]=3 if i>21 else 2 if i>10 else 1
    return a
def pack8(im):
    """immagine RGB -> tessere 8bpp, mappa, tavolozza (massimo 224 colori)"""
    im=(im.astype(int)//8*8).astype('u1');h,w,_=im.shape;c,ix=np.unique(im.reshape(-1,3),axis=0,return_inverse=True);ix=ix.reshape(h,w)+1;assert len(c)<224,len(c)
    T={};L=[];M=np.zeros((h//8,w//8),int)
    for y in range(h//8):
        for x in range(w//8):
            t=ix[8*y:8*y+8,8*x:8*x+8].astype('u1')
            for f in range(4):
                q=t[::-1] if f&2 else t;q=q[:,::-1] if f&1 else q;b=q.tobytes()
                if b in T:M[y,x]=T[b]|f<<10;break
            else:T[t.tobytes()]=len(L);M[y,x]=len(L);L.append(t.tobytes())
    print('immagine',w,h,'colori',len(c),'tessere',len(L));assert len(L)<=768
    p=np.zeros(240,int);p[1:len(c)+1]=[(r>>3)|(g>>3)<<5|(b>>3)<<10 for r,g,b in c.astype(int)]
    m=np.concatenate([M[k:k+32] for k in range(0,len(M),32)]);return b''.join(L),m.astype('<u2').tobytes(),p.astype('<u2').tobytes()
def pad(im,h,w):
    o=np.zeros((h,w,3));o[:im.shape[0],:im.shape[1]]=im;o[:im.shape[0],im.shape[1]:240+8]=im[:,239:240];o[:im.shape[0],248:]=im[:,:1];return o
def pack4(im):
    L=[b'\0'*32];M=[]
    for y in range(0,im.shape[0],8):
        for x in range(0,256,8):
            b=tiles4(im[y:y+8,x:x+8])
            if b not in L:L.append(b)
            M.append(L.index(b)|15<<12)
    M+=[0xf000]*(1024-len(M));assert len(L)<=256;return b''.join(L),struct.pack('<1024H',*M)
def sprites():
    a,m,_=rocket();q,p=quant(np.where(m[...,None],a,a[m].mean(0)),15);R=np.where(m,q+1,0)
    met=meteor();sc=[scheggia()];sc.append(np.rot90(sc[0]));sc.append(np.where(np.pad(sc[0][::2,::2],4)>0,np.pad(sc[0][::2,::2],4),0))
    fire=[(248,120,32),(248,208,64),(248,248,248)];wh=[(136,136,168),(200,200,224),(248,248,248)]
    b=tiles4(R[:64])+tiles4(R[64:])+tiles4(met)+tiles4(fiamma(0))+tiles4(fiamma(1))+tiles4(fumo())+tiles4(scia())+b''.join(map(tiles4,sc))
    return b.ljust(192*32,b'\0'),pal16([tuple(x) for x in p])+pal16(PALR)+pal16(fire)+pal16(wh),R,p
if __name__=='__main__':
    a,m,_=rocket();R=rampa().astype('u1').copy();R2=R.copy();z=R2[32:128,104:136];z[m]=a[m]
    W=Image.new('RGB',(1000,840));W.paste(Image.fromarray(R).resize((480,320),0),(0,0));W.paste(Image.fromarray(R2).resize((480,320),0),(490,0));W.paste(Image.fromarray(stelle(True).astype('u1')).resize((512,512),0),(0,325))
    W.paste(Image.fromarray(np.where(m[...,None],a,(255,0,255)).astype('u1')).resize((128,384),0),(600,325))
    W.save('art2.png');print('\n'.join(NUC))
