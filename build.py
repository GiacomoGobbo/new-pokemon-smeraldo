import struct
exec(open('mkpatch.py').read())
from PIL import Image
base=bytes(open(ROM,'rb').read())
w=lambda o:struct.unpack_from('<I',r,o)[0]
def W(o,f,*v):struct.pack_into('<'+f,r,o,*v)
cur=FREE-0x8000000+0x400
def add(b,al=4):
    global cur
    cur=(cur+al-1)&~(al-1);o=cur;assert all(x==255 for x in r[o:o+len(b)]);r[o:o+len(b)]=b;cur+=len(b);return o+0x8000000
def lz(d):
    out=bytearray(b'\x10'+struct.pack('<I',len(d))[:3]);i=0
    while i<len(d):
        fl=0;blk=bytearray()
        for bit in range(8):
            if i>=len(d):break
            bl=0;bd=0
            for j in range(max(0,i-1024),i-1):
                n=0
                while n<18 and i+n<len(d) and d[j+n]==d[i+n]:n+=1
                if n>bl:bl,bd=n,i-j
            if bl>=3:fl|=128>>bit;blk+=bytes([(bl-3)<<4|(bd-1)>>8,(bd-1)&255]);i+=bl
            else:blk.append(d[i]);i+=1
        out.append(fl);out+=blk
    while len(out)%4:out.append(0)
    return bytes(out)
def tiles(px,W_,H_):
    o=bytearray()
    for ty in range(0,H_,8):
        for tx in range(0,W_,8):
            for y in range(8):
                for x in range(0,8,2):o.append(px[ty+y][tx+x]|px[ty+y][tx+x+1]<<4)
    return bytes(o)
c15=lambda c:c[0]>>3|(c[1]>>3)<<5|(c[2]>>3)<<10
def fit(im,mw,mh,pal,W_,H_,bottom):
    # riduzione con filtro, poi ogni pixel torna al colore piu' vicino della palette originale
    im=im.crop(im.getchannel('A').getbbox());k=min(1,mw/im.width,mh/im.height);s=(max(1,round(im.width*k)),max(1,round(im.height*k)))
    q=im.convert('RGBa').resize(s,Image.LANCZOS if k<1 else Image.NEAREST).convert('RGBA')
    px=[[0]*W_ for _ in range(H_)];ox=(W_-s[0])//2;oy=H_-s[1] if bottom else (H_-s[1])//2
    for y in range(s[1]):
        for x in range(s[0]):
            p=q.getpixel((x,y))
            if p[3]>=120:px[oy+y][ox+x]=1+min(range(len(pal)),key=lambda i:sum((a-b)**2 for a,b in zip(p[:3],pal[i])))
    return px,s
def species(sp,src,shiny,back,backsh,name,frm):
    a=Image.open(src).convert('RGBA');b=Image.open(shiny).convert('RGBA');m={}
    for y in range(a.height):
        for x in range(a.width):
            p,q=a.getpixel((x,y)),b.getpixel((x,y))
            if p[3]:m.setdefault(p[:3],{}).setdefault(q[:3] if q[3] else p[:3],0);m[p[:3]][q[:3] if q[3] else p[:3]]+=1
    pal=list(m);assert len(pal)<=15,len(pal);sh=[max(v,key=v.get) for v in m.values()]
    f,s=fit(a,64,64,pal,64,64,False)
    # in mancanza dello sprite di spalle: lo stesso sprite fornito, specchiato
    bk,bs=fit(a.transpose(Image.FLIP_LEFT_RIGHT) if back is None else Image.open(back).convert('RGBA'),64,64,pal,64,64,True)
    F=tiles(f,64,64);pf=add(lz(F));pa=add(lz(F+F));pb=add(lz(tiles(bk,64,64)))
    P=lambda c:add(lz(struct.pack('<16H',0,*[c15(x) for x in c],*[0]*(15-len(c)))))
    pn,ps=P(pal),P(sh)
    for t,p in((0x300ddc,pf),(0x30227c,pb),(0x309b50,pa),(0x30303c,pn),(0x303dfc,ps)):W(t+8*sp,'I',p)
    sz=lambda s:(min(64,(s[0]+7)&~7)//8)<<4|min(64,(s[1]+7)&~7)//8
    r[0x3006fc+4*sp:0x3006fc+4*sp+4]=bytes([sz(s),(64-s[1])//2,0,0]);r[0x301b9c+4*sp:0x301b9c+4*sp+4]=bytes([sz(bs),0,0,0])
    # icona: riduzione dello sprite fornito con la piu' adatta delle palette comuni
    best=None
    for k in range(3):
        o=w(0x578c24+8*k)-0x8000000;ip=[tuple((c>>5*j&31)*8 for j in range(3)) for c in struct.unpack_from('<16H',r,o)][1:]
        e=sum(min(sum((x-y)**2 for x,y in zip(c,q)) for q in ip)*sum(m[c].values()) for c in pal)
        if best is None or e<best[0]:best=(e,k,ip)
    i1,_=fit(a,30,28,best[2],32,32,True);i2=[[0]*32]*0+i1[1:]+[[0]*32]
    W(0x57838c+4*sp,'I',add(tiles([[0]*32]+i1[1:],32,32)+tiles(i1[2:]+[[0]*32]*2 if not any(map(any,i1[:2])) else i1,32,32)));r[0x578a6c+sp]=best[1]
    n=bytes(0xBB+ord(c)-65 for c in name)+b'\xff';r[0x317f8c+11*sp:0x317f8c+11*sp+11]=n+bytes(11-len(n))
    for t,z in((0x31fdcc,28),(0x31e298,8)):r[t+z*sp:t+z*sp+z]=r[t+z*frm:t+z*frm+z]
    W(0x56bd64+4*sp,'I',w(0x56bd64+4*frm));W(0x328d7c+4*sp,'I',w(0x328d7c+4*frm))
    return s
MZ,RG=252,253
print('Magnezone',species(MZ,'sprite/mz.png','sprite/mzs.png','sprite/mzb.png','sprite/mzbs.png','MAGNEZONE',82));print('Regigigas',species(RG,'sprite/rg.png','sprite/rgs.png','sprite/rgb.png','sprite/rgbs.png','REGIGIGAS',401))
DK=254;print('Dusknoir',species(DK,'sprite/dk.png','sprite/dks.png','sprite/dkb.png','sprite/dkbs.png','DUSKNOIR',362))
B_=0x31fdcc
o=B_+28*DK;r[o:o+10]=bytes([45,100,135,45,65,135,7,7,45,210]);W(o+10,'H',1<<4|2<<10)
o=B_+28*MZ;r[o:o+10]=bytes([70,70,115,60,130,90,13,8,30,211]);W(o+10,'H',3<<8)
o=B_+28*RG;r[o:o+10]=bytes([110,160,110,100,80,110,0,0,3,255]);W(o+10,'H',3<<2)
L_=[(1,7),(1,8),(1,9),(1,23),(1,109),(25,146),(40,279),(50,5),(65,276),(75,63),(90,89)]
W(0x328d7c+4*RG,'I',add(b''.join(struct.pack('<H',l<<9|m) for l,m in L_)+b'\xff\xff'))
W(0x324d1c+40*362,'HHHH',4,40,DK,0);W(0x324d1c+40*82,'HHHH',4,40,MZ,0) # Magneton -> Magnezone al livello 40
# testo
M={' ':0,'.':0xAD,',':0xB8,'!':0xAB,'?':0xAC,"'":0xB4,'\n':0xFE,'\f':0xFB,'…':0xB0,'É':0x06,'é':0x1B,'è':0x1A,'à':0x16}
T=lambda s:bytes(M[c] if c in M else 0xBB+ord(c)-65 if c.isupper() else 0xD5+ord(c)-97 for c in s)+b'\xff'
# Pokédex: tabella ampliata a 390 voci
D=0x568c80;t=bytearray(r[D:D+32*387])
def dex(cat,h_,kg,txt):
    c=T(cat);return c+bytes(12-len(c))+struct.pack('<HHIHhHhHH',h_,kg,add(T(txt),1),0,256,0,256,0,0)[:20]
t+=dex('MAGNETE',12,1800,'Tre unità fuse in un solo corpo di\nmetallo. Fluttua seguendo i campi\nmagnetici e capta segnali lontani.')
t+=dex('COLOSSO',37,4200,'Dorme da tempo immemorabile in una\nsala sigillata. Si narra che la sua\nforza possa smuovere la terra.')
t+=dex('PRESA',22,1066,'La sua antenna capta segnali che\nnessun altro riesce a sentire.\nAppare soltanto di notte.')
t+=dex('IGNOTO',0,0,'')
ND=add(bytes(t));n=0
for i in range(0,0x1db000,4):
    v=struct.unpack_from('<I',base,i)[0]
    if D+0x8000000<=v<D+0x8000000+0x20 :W(i,'I',ND+v-D-0x8000000);n+=1
print('riferimenti Pokédex spostati',n)
# evento: parete di fondo della stanza interna della Sala Incisa, dopo la Lega
O=0x823932e;FL=0x39
p=lambda v:struct.pack('<I',v);h2=lambda v:struct.pack('<H',v)
ask=add(T('Dal muro proviene un respiro\nlento e profondo…\fBussare alla parete?'),1);wake=add(T('La parete trema!\nQualcosa di enorme si risveglia!'),1);gone=add(T('Il colosso è tornato a dormire\noltre la parete…'),1)
def script(at):
    s=b'\x69\x2b'+h2(0x864)+b'\x06\x00'+p(O)+b'\x2b'+h2(FL)+b'\x06\x01'+p(O)
    s+=b'\x0f\x00'+p(ask)+b'\x09\x05\x21'+h2(0x800d)+h2(0)
    x=len(s);s+=b'\x06\x01'+p(0)
    s+=b'\x0f\x00'+p(wake)+b'\x09\x04\x68\xa1'+h2(RG)+h2(2)+b'\x28'+h2(40)+b'\xc5\xb6'+h2(RG)+b'\x46'+h2(0)+b'\x29'+h2(0x8c1)+b'\x25\x3b\x01\x27\x2a'+h2(0x8c1)
    s+=b'\x26'+h2(0x800d)+h2(0xb7)+b'\x21'+h2(0x800d)+h2(7)
    y=len(s);s+=b'\x06\x01'+p(0)+b'\x0f\x00'+p(gone)+b'\x09\x04'
    end=at+len(s);s+=b'\x6b\x02';cg=at+len(s);s+=b'\x29'+h2(FL)+b'\x6b\x02'
    s=bytearray(s);struct.pack_into('<I',s,x+2,end);struct.pack_into('<I',s,y+2,cg);return bytes(s)
S=add(script(((cur+3)&~3)+0x8000000));e=w(w(0x4832bc+96)-0x8000000+4*72)-0x8000000;e=w(e+4)-0x8000000;bg=w(e+16)-0x8000000;c=0
for k in range(r[e+3]):
    if w(bg+12*k+8)==O:W(bg+12*k+8,'I',S);c+=1
print('punti evento',c,'script',hex(S),'fine dati',hex(cur))
# versi: Magnezone usa quello di Magneton, Regigigas quello di Regirock
cr=asm('''push {lr}; lsls r0,r0,#16; lsrs r0,r0,#16; cmp r0,#250; bls e; cmp r0,#251; beq m; cmp r0,#252; bne k; movs r0,#200; adds r0,#200; b t
 k: cmp r0,#253; bne n; ldr r0,=361; b t
 n: ldr r1,=275; cmp r0,r1; bhi t; movs r0,#200; b e
 m: movs r0,#81; b e
 t: ldr r1,=0xfffffeec; adds r0,r0,r1; lsls r0,r0,#1; ldr r1,=0x831f01c; ldrh r0,[r0,r1]
 e: pop {r1}; bx r1
 .ltorg''',FREE+0x200)
r[FREE-0x8000000+0x200:FREE-0x8000000+0x200+len(cr)]=cr
put(0x806d514,h('00b50004000c011c'),h('00490847')+struct.pack('<I',(FREE+0x200)|1))
open('full.gba','wb').write(r)

print('S',hex(S));open('S.txt','w').write(hex(S))
t_=bytearray(r)
for q in(252,253,254):t_[0x30303c+8*q:0x30303c+8*q+4]=r[0x303dfc+8*q:0x303dfc+8*q+4]
open('shinytest.gba','wb').write(t_)
