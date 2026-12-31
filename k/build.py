from kb import *
import kb,json,sys
G={(g,m):h for g,m,h in maps(F)};FMSEC={}
KB=lambda g:g+KG
# ================= testi
TX={}
def text(a):
    if a not in TX:
        o=bytearray();i=a
        while 1:
            c=F.u8(i);i+=1
            if c==0xfd:
                k=F.u8(i);i+=1
                if k==6:o+=enc('BLU')[:-1]
                elif k in(1,2,3,4,5):o+=bytes([c,k])
                else:o+=enc('ROCKET')[:-1]
                continue
            if c==0xfc:
                k=F.u8(i);n={1:1,2:1,3:1,4:3,5:1,6:1,8:1,0xb:2,0xc:1,0xd:1,0xe:1,0x10:2,0x11:1,0x12:1,0x13:1,0x14:1}.get(k,0)
                if k in(0xb,0x10):
                    s=SONG.get(F.u16(i+1));
                    if s is not None:o+=bytes([c,k])+H(s)
                elif k!=6 and k<0x15:o+=F.b(i-1,2+n)
                i+=1+n;continue
            o.append(c)
            if c==255:break
        TX[a]=add(bytes(o),1)
    return TX[a]
def T(s):return add(enc(s),1)
# ================= movimenti
MV={}
def move(a):
    if a not in MV:
        o=[]
        while 1:
            c=F.u8(a+len(o))
            if c==0xfe or len(o)>200:break
            o.append(c)
        def f(c):
            if c<4:return c
            if c<8:return c-4
            if c<16:return 4+(c&3)
            if c<0x14:return 8+c-0x10
            if c<0x18:return 12+c-0x14
            if c<0x1d:return 0x10+c-0x18
            if c<0x21:return 0x15+c-0x1d
            if c<0x31:return 0x19+c-0x21
            return 0x56 if c==0x62 else 0x13
        MV[a]=add(bytes(f(c) for c in o)+b'\xfe',1)
    return MV[a]
# ================= script
heal=[struct.unpack_from('<bbhh',F.d,0x3e5e40+8*k) for k in range(20)];print('cure',heal)
NAT={}      # routine native
SP={0x18d:0x1dd,0:0,0xb4:0xb7,0x9e:0xa1,0xfc:0xff,0xfd:0x100,0xfe:0x101,0xff:0x102,0x9f:0xa2}
TRD=set()
for k,h in G.items():
    for o in ev(F,h)[0]:
        w_=walk(F,F.u32(o+16)) if F.u32(o+16) else {}
        if any(q[1]==0x26 and q[3][1]==0xfc for l in w_.values() for q in l):TRD|={q[0] for l in w_.values() for q in l if q[1]==0x16 and q[3][0]==0x8008}
MART={}
import lv
def op(c,*a):return ('i',c,a)
def txt_yes(s):return [op(0x0f,('b',0),('w',T(s))),op(9,('b',5))]
def native_heal(n):
    g,m,x,y=heal[n-1];return [op(0x16,('h',0x8004),('h',KB(g)|m<<8)),op(0x16,('h',0x8005),('h',x)),op(0x16,('h',0x8006),('h',y)),op(0x23,('w',NAT['heal']|1))]
def tr(q,prev):
    c,v,f=q[1],q[3],q[4]
    M=lambda x:vm(x)
    if c==0x16 and q[0] in TRD:return [op(c,('h',0x8008),('h',v[1]+4))]
    if c==0x25:
        s=v[0]
        if s==0x187:return [op(0x16,('h',0x800d),('h',0))]
        if s==0x138:return [op(0xb7)]
        if s==0xa5:return [op(0x85,('b',0),('w',T('BLU')))]     # club dei fan: il nome dell'idolo
        return [op(0x25,('h',SP[s]))] if s in SP else []
    if c==0x26:
        return [op(0x26,('h',M(v[0])),('h',SP[v[1]]))] if v[1] in SP else [op(0x16,('h',M(v[0])),('h',0))]
    if c==0x27:
        return [] if prev and (prev[1]==0x25 and prev[3][0] not in SP or prev[1] in(0x9c,0x23)) else [op(0x27)]
    if c in(0x23,0x24,0xc7,0xc8,0xc9,0xca,0xcb,0xcf,0xd0,0xcc,0xcd,0xd2,0xd3,0x9c,0x9d,0x9e,0x34):return [] if c!=0x24 else [op(2)]
    if c in(0x29,0x2a,0x2b):return [op(c,('h',fm(v[0])))]
    if c in(0x60,0x61,0x62):return [op(c,('h',v[0]+TR))]
    if c in(8,9):
        if v[0]==9:return [op(9,('b',0))]
        if v[0]==8:return []
    if c in(0x2f,0x31,0x36,0x33):
        s=SONG.get(v[0])
        return [] if s is None else [op(c,('h',s),*([('b',v[1])] if c==0x33 else []))]
    if c in(0x39,0x3a,0x3b,0x3d,0x3e,0x3f,0x40,0x41,0xc4,0xd1):
        return [op(0x39 if c==0xd1 else c,('b',KB(v[0]) if v[0]<127 else v[0]),('b',v[1]),('b',v[2]),('h',M(v[3])),('h',M(v[4])))]
    if c==0x3c:return [op(c,('b',KB(v[0])),('b',v[1]))]
    if c in(0x6f,0x71,0x70):return [op(c,*[('b',(x+114 if i==2 else x)) for i,x in enumerate(v)])]
    if c==0x84:return [op(0x85,('b',v[0]),('w',text(STD(v[1]))))]
    if c==0x86:
        if v[0] not in MART:
            l=[]
            while F.u16(v[0]+2*len(l)):l.append(F.u16(v[0]+2*len(l)))
            MART[v[0]]=add(H(*l,0))
        return [op(c,('w',MART[v[0]]))]
    if c==0x94:return [op(0x94)]
    if c==0x9f:return native_heal(v[0])
    if c==0xb6:print('fisso',v,lv.sl(v[0],v[1]));return [op(c,('h',v[0]),('b',lv.sl(v[0],v[1])),('h',v[2]))]
    if c==0xa7:return [op(c,('h',layout(F.u32(0x8347c6c+4*(v[0]-1)))[1]))]
    if c==0xd4:return [op(0x80,('b',v[0]),('h',M(v[1])))]
    if c==0x5c:
        t=v[0];o=[('b',t if t!=9 else 3),('h',v[1]+TR),('h',v[2])]
        r=list(zip(f[3:],v[3:]))
        if t==9:r=r[:1]
        return [('i',c,tuple(o+[(('s',x) if k=='s' else ('w',text(x))) for k,x in r]))]
    if c in(0x4f,0x50):
        return [op(c,('h',M(v[0])),('w',move(v[1])),*[('b',KB(v[2])) if i==0 else ('b',v[3]) for i in range(len(v)-2)])]
    if c in(0x52,0x54,0x56,0x58,0x59,0xa8,0xa9):return [op(c,('h',M(v[0])),('b',KB(v[1])),*[('b',x) for x in v[2:]])]
    if c==0x0f:
        return [op(c,('b',v[0]),('w',text(v[1]) if F.p(v[1]) else v[1]))]
    o=[]
    for k,x in zip(f,v):
        if k=='t':o.append(('w',text(x) if F.p(x) else x))
        elif k=='s':o.append(('s',x))
        elif k=='h':o.append(('h',M(x)))
        else:o.append((k,x))
    return [('i',c,tuple(o))]
def STD(n):return F.u32(STDT+4*n)
DONE={};NURSE=set();fix=[];blk=[]
def assemble(il):
    b=bytearray();fx=[]
    for _,c,a in il:
        b.append(c)
        for k,x in a:
            if k=='b':b.append(x&255)
            elif k=='h':b+=H(x)
            elif k=='w':b+=W(x)
            elif k=='s':fx.append((len(b),x));b+=W(0)
    return bytes(b),fx
def script(a):
    if a==0:return 0
    if a in DONE:return DONE[a]
    st=[a];new=[]
    while st:
        x=st.pop()
        if x in DONE:continue
        l=dis(F,x);il=[];p=None
        for q in l:
            assert q[1]!=-1,(hex(x),q);il+=tr(q,p)
            if q[1] not in(0x30,):p=q
        b,fx=assemble(il);DONE[x]=add(b,1);new.append((DONE[x],fx));st+=[y for _,y in fx if y not in DONE]
    for ad,fx in new:
        for o,y in fx:struct.pack_into('<I',E.d,(ad+o)&0x1ffffff,DONE[y])
    return DONE[a]
def raw(il):   # script scritto da me: 's' = indirizzo gia' finale
    return add(assemble([(i,c,tuple(('w',x) if k=='s' else (k,x) for k,x in a)) for i,c,a in il])[0],1)
# ================= codice
def asm(s,a=None):
    global_a=kb.cur if a is None else a
    if a is None:al();global_a=kb.cur;return add(bytes(ks.asm(s,global_a)[0]))
    b=bytes(ks.asm(s,a)[0]);return b
SV=lambda n:E.u32(0x81db618+4*n)
NAT['heal']=asm(f'''push {{lr}}; ldr r0,=0x3005d8c; ldr r0,[r0]; adds r0,#0x1c; ldr r1,={SV(4)}; ldrb r2,[r1]; strb r2,[r0]; ldrb r2,[r1,#1]; strb r2,[r0,#1]
 movs r2,#0xff; strb r2,[r0,#2]; ldr r1,={SV(5)}; ldrh r2,[r1]; strh r2,[r0,#4]; ldr r1,={SV(6)}; ldrh r2,[r1]; strh r2,[r0,#6]; pop {{r0}}; bx r0
 .ltorg''')
def put(a,old,b):
    assert E.b(a,len(old)//2)==bytes.fromhex(old),(hex(a),E.b(a,len(old)//2).hex());E.d[a&0x1ffffff:(a&0x1ffffff)+len(b)]=b
KAN='ldr r3,=0x3005d8c; ldr r3,[r3]; ldrb r3,[r3,#4]; cmp r3,#34;'
EXT=f'''lsrs r3,r2,#7; movs r1,#160; muls r3,r1; movs r1,#127; ands r2,r1; adds r2,r2,r3; ldr r1,=0x20ec; adds r2,r2,r1'''
# segnalini: id 0x2000-0x28ff nello spazio delle basi segrete 10-12 (non usate senza Mixa record)
hf=asm(f'''ldr r0,=0x3fff; cmp r2,r0; bhi sp; movs r0,#0x20; lsls r0,r0,#8; cmp r2,r0; bhs ext
 ldr r0,=0x3005d8c; ldr r0,[r0]; lsrs r1,r2,#3; ldr r2,=0x1270; adds r1,r1,r2; ldr r2,=0x809d741; bx r2
 ext: push {{r3}}; subs r2,r2,r0; lsrs r2,r2,#3; {EXT}; ldr r0,=0x3005d8c; ldr r0,[r0]; adds r1,r2,#0; pop {{r3}}; ldr r2,=0x809d741; bx r2
 sp: ldr r1,=0x809d731; bx r1
 .ltorg''')
put(0x809d710,'0448',asm('ldr r0,[pc,#0x14]; bx r0',0x809d710)[:4]);pw(0x809d728,hf|1)
hv=asm(f'''ldr r0,=0x3fff; cmp r1,r0; bhi a; movs r0,#0; b out
 a: lsrs r0,r1,#8; cmp r0,#0x50; bne old
 push {{r3}}; movs r2,#0xff; ands r2,r1; lsls r2,r2,#1; ldr r0,=384; adds r2,r2,r0; {EXT}; ldr r0,=0x3005d8c; ldr r0,[r0]; adds r0,r0,r2; pop {{r3}}
 out: ldr r1,=0x809d69d; bx r1
 old: ldr r0,=0x809d675; bx r0
 .ltorg''')
put(0x809d664,'0248',asm('ldr r0,[pc,#4]; bx r0',0x809d664)[:4]);pw(0x809d66c,hv|1)
# ================= grafica dei personaggi
FG=0x8398e30;EG=0x8502364
used=Counter()
for g,m,h in maps(F):
    for o in ev(F,h)[0]:used[F.u8(o+1)]+=1
RES=set(range(0,5))|{59,60,61,62,63,82,86,87}|set(range(88,94))|set(range(100,113))|set(range(136,144))|set(range(189,203))|{69}
SPEC={92:59,97:87,96:86,95:82}
free=[i for i in range(4,239) if i not in RES];GM=dict(SPEC)
for i in sorted(used):
    if i<152 and i not in GM and i not in(0,7):GM[i]=free.pop(0)
allimg=sorted({F.u32(F.u32(FG+4*i)+28) for i in range(152)});allan=sorted({F.u32(F.u32(FG+4*i)+24) for i in range(152)})
NUR=F.u32(F.u32(FG+4*64)+24);NB=None
AN={};ANT={};IMG={};SUB={}
def anim(a):
    if a not in AN:
        n=0
        while F.s16(a+4*n)>=0 or F.s16(a+4*n)==-3:n+=1
        AN[a]=add(F.b(a,4*(n+1)))
    return AN[a]
def antab(t):
    if t not in ANT:
        nx=min([x for x in allan if x>t]+[t+4*48]);l=[]
        while t+4*len(l)<nx and F.p(F.u32(t+4*len(l))) and F.u32(t+4*len(l))%4==0:l.append(F.u32(t+4*len(l)))
        a=[anim(x) for x in l]
        while len(a)<20:a.append(a[0])
        pass
        ANT[t]=add(W(*(a+[a[0]]*(64-len(a)))))
    return ANT[t]
def imtab(t):
    if t not in IMG:
        nx=min([x for x in allimg if x>t]+[t+8*40]);b=b'';s=F.u16(t+4)
        while t+len(b)<nx and F.p(F.u32(t+len(b))) and F.u16(t+len(b)+4)==s:
            b+=W(PIC(F.u32(t+len(b)),s),s)
        IMG[t]=add(b)
    return IMG[t]
PC={}
def PIC(a,n):
    if (a,n) not in PC:PC[a,n]=add(F.b(a,n))
    return PC[a,n]
def subt(t):
    if t not in SUB:
        b=b''
        for i in range(6):
            n,p=F.u32(t+8*i),F.u32(t+8*i+4)
            if n>16 or(n and not F.p(p)):break
            b+=W(n,add(F.b(p,4*n)) if n else 0)
        SUB[t]=add(b)
    return SUB[t]
EB=E.u32(E.u32(E.u32(EG+4*58)+24)+80);NB=add(E.b(EB,20));aff=E.u32(E.u32(EG)+32);tag=lambda t:t+0x40 if 0x1100<=t<0x1140 else t
def gfx(i):
    g=F.u32(FG+4*i);p=F.u16(g+2);pp=p if 0x1103<=p<=0x110a else tag(p)
    rp=F.u16(g+4);b=H(F.u16(g),pp,rp if 0x1103<=rp<=0x110a else tag(rp))+F.b(g+6,10)
    return add(b+W(add(F.b(F.u32(g+16),8)),subt(F.u32(g+20)),antab(F.u32(g+24)),imtab(F.u32(g+28)),aff))
tab=[E.u32(EG+4*i) for i in range(239)]
for i,j in GM.items():tab[j]=gfx(i)
NG=add(W(*tab))
# elenco delle animazioni con la posa in piedi: senza, chi si gira resta fermo a meta' passo
sa=E.b(0x85061f0,56);q=0x839c718
while F.u32(q):
    if F.u32(q) in ANT:sa+=W(ANT[F.u32(q)])+F.b(q+4,4)
    q+=8
print('pose in piedi',len(sa)//8-7);repoint(0x85061f0,add(sa+bytes(8)),1)
# tutti i personaggi "da folla" di Hoenn restano negli altri id
hg=asm(f'''lsls r1,r1,#2; {KAN} ldr r0,=0x8502364; blo d; ldr r0,={NG}
 d: adds r1,r1,r0; ldr r0,[r1]; pop {{r1}}; bx r1
 .ltorg''')
put(0x808e6de,'0348',asm('ldr r0,[pc,#0xc]; bx r0',0x808e6de)[:4]);pw(0x808e6ec,hg|1)
NP=add(E.b(0x850890c,35*8)+b''.join(W(add(F.b(F.u32(0x839e1d8+8*i),32)),F.u16(0x839e1d8+8*i+4)+0x40) for i in range(18))+W(0,0x11ff))
for x in(0x808e8d0,0x808e964):pw(x,NP)
hp=asm(f'''{KAN} blo n; ldr r3,=0x1103; subs r3,r5,r3; cmp r3,#7; bhi n; adds r5,#0x40
 n: movs r2,#0; ldr r0,={NP}; ldrh r1,[r0,#4]; ldr r3,=0x808e9a1; bx r3
 .ltorg''')
put(0x808e99a,'0022',asm('ldr r0,[pc,#0x20]; bx r0',0x808e99a)[:4]);pw(0x808e9bc,hp|1)
# ================= porte
db=b''
for i in range(32):
    o=0x8354658+12*i;t,p=F.u32(o+4),F.u32(o+8)
    if F.u8(o+3)==0:tl=b''.join(bytes(128)+F.b(t+128*k,128) for k in range(3));pl=bytes([15]*4)+F.b(p,4)
    else:tl=F.b(t,256*3);pl=F.b(p,8)
    db+=F.b(o,3)+b'\x01'+W(add(tl),add(pl))
ND=add(db+bytes(12))
hd=asm(f'''push {{lr}}; adds r2,r0,#0; {KAN} blo n; ldr r2,={ND}
 n: lsls r1,r1,#16; lsrs r1,r1,#16; ldr r3,=0x808a6cb; bx r3
 .ltorg''')
put(0x808a6b4,'00b5021c0904090c',asm('ldr r2,[pc,#0]; bx r2',0x808a6b4)[:4]+W(hd|1))
hm=asm('''ldrh r3,[r2]; lsrs r3,r3,#12; cmp r3,#15; beq q; push {r4,r5,r6,lr}; adds r3,r0,#0; adds r4,r1,#0; adds r5,r2,#0; ldr r6,=0x3000e20; ldr r0,=0x8089efb; mov ip,r0; bx ip
 q: bx lr
 .ltorg''')
put(0x8089ef0,'70b5031c0c1c151c',asm('ldr r3,[pc,#0]; bx r3',0x8089ef0)[:4]+W(hm|1))
# ================= allenatori
EC,FC_=0x830f698,0x82375fc
tb=bytearray(E.b(0x830f9f4,855*40)+bytes((TR-855)*40));pty={}
for i in range(743):
    t=0x8237b6c+40*i;b=bytearray(F.b(t,40));b[1]+=66;b[3]+=93;f=b[0];n=b[32]
    if n:
        p=F.u32(t+36);b[36:40]=W(add(lv.party(F.b(p,n*(16 if f&1 else 8)),f,n)))
    tb+=b
tb+=bytes([3,66+107,E.u8(0x830f9f4+40*335+2),9])+enc('ORFEO').ljust(12,b'\0')+H(19,19,19,19)+W(0,7,6)+W(add(b''.join(H(255,100,s,i,*m) for s,i,m in(
 (150,141,(94,58,85,105)),(406,180,(337,89,245,349)),(404,209,(57,58,87,347)),(405,183,(89,126,157,14)),(249,200,(177,94,58,105)),(250,215,(221,89,85,105))))))   # Mewtwo Rayquaza Kyogre Groudon Lugia Ho-Oh
tb+=bytes([3,66+108,E.u8(0x830f9f4+40*335+2),62])+enc('ZENO').ljust(12,b'\0')+H(19,19,19,19)+W(0,7,6)+W(add(b''.join(H(255,l,s,i,*m) for l,s,i,m in(
 (95,359,200,(337,58,195,347)),(95,230,209,(57,58,337,349)),(96,334,200,(337,89,157,242)),(96,149,141,(337,85,58,349)),(97,142,186,(157,89,332,242)),(98,397,142,(337,89,53,349))))))   # Altaria Kingdra Flygon Dragonite Aerodactyl Salamence
NT=add(bytes(tb));repoint(0x830f9f4,NT,35,st=40)
NC=add(E.b(EC,66*13)+F.b(FC_,107*13)+enc('EX CAMPIONE').ljust(13,b'\0')+enc('DRACONIDE').ljust(13,b'\0'));repoint(EC,NC,st=13)
def pics():
    p=E.b(0x8305018,93*8);q=E.b(0x8305300,93*8)
    P=b''.join(W(add(F.b(F.u32(0x8232620+8*i),lzlen(F.u32(0x8232620+8*i)))),0x800|(93+i)<<16) for i in range(148))
    Q=b''.join(W(add(F.b(F.u32(0x8232ac0+8*i),lzlen(F.u32(0x8232ac0+8*i)))),93+i) for i in range(148))
    repoint(0x8305018,add(p+P),st=8);repoint(0x8305300,add(q+Q),st=8)
def lzlen(a):
    n=F.u32(a)>>8;s=a;a+=4;k=0
    while k<n:
        f=F.u8(a);a+=1
        for i in range(8):
            if k>=n:break
            if f<<i&128:k+=(F.u8(a)>>4)+3;a+=2
            else:k+=1;a+=1
    return a-s
for x in E.refs(0x356)+E.refs(0x357):
    if x<0x81e0000:print('limite',hex(x),hex(E.u32(x)))
pw(0x806f0a8,TR+744);pw(0x806f0cc,TR+744)
pics()
ca,an=0x8305018-93*4,0x8305018-93*8
print('coord',[hex(x) for x in E.refs(ca)],E.b(ca,12).hex(),'anim',[hex(x) for x in E.refs(an)],hex(E.u32(an)))
fc=0x8232620-148*4;print('coord FR',[hex(x) for x in F.refs(fc)],F.b(fc,12).hex())
repoint(ca,add(E.b(ca,93*4)+F.b(fc,148*4)),st=4);repoint(an,add(E.b(an,93*4)+W(*[E.u32(an)]*148)),st=4)
tt=b''
for i in range(9):
    b=bytearray(F.b(0x826606c+60*i,60))
    if 121<=b[0x28]|b[0x29]<<8<=132:b[0x28:0x2a]=b'\0\0'
    b[0x2a]=255;tt+=b
repoint(0x83388cc,add(E.b(0x83388cc,240)+tt),st=60)
# ================= menu a scelta
def mlist(o):
    a,n=F.u32(o),F.u32(o+4)
    return W(add(b''.join(W(text(F.u32(a+8*i)),0) for i in range(n))),n)
PIANI=['ATRIO']+['PIANO %d'%i for i in range(1,9)]+['TETTO']
AMICI=['SFIDA 1 CONTRO 1','SFIDA IN DOPPIO','LOTTA IN SQUADRA','CACCIA INSIEME','MI ACCODO A TE','SEGUIMI','2 CONTRO 2','2 CONTRO 1','NIENTE']
ONL1=['CREA UNA LOBBY','ENTRA COL CODICE','ANNULLA'];ONL2=['RESTA','ESCI DALLA LOBBY']
NM=add(E.b(0x8587da0,114*8)+b''.join(mlist(0x83d7370+8*i) for i in range(65))+W(add(b''.join(W(T(t),0) for t in PIANI)),len(PIANI))+W(add(b''.join(W(T(t),0) for t in AMICI)),len(AMICI))+b''.join(W(add(b''.join(W(T(t),0) for t in l)),len(l)) for l in(ONL1,ONL2)));repoint(0x8587da0,NM,st=8)
STDT=0x83d7578
# musica delle lotte: capipalestra, Superquattro e campioni di Kanto, ex campione
jt=[E.u32(0x806e4d4+4*i) for i in range(62)];tj=jt+[0x806e640]*(172-62)
for j in range(107):
    n=txt(F,FC_+13*j,13);r={'CAPOPALESTRA':32,'SUPERQUATTRO':31,'CAMPIONE':38}.get(n)
    if r:tj[66+j-3]=jt[r-3];print('musica',n,66+j)
tj[170]=jt[38-3];tj[171]=jt[31-3];put(0x806e4b8,'3d28',bytes([171,0x28]));pw(0x806e4d0,add(W(*tj)))
exec(open('world.py').read())
