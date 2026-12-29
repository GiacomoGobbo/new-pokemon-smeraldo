exec(open(__import__('os').environ.get('SMERALDO','.')+'/k/tn2.py').read())
TT=os.environ['TT'];import time;T0=time.time();U_,D_,L_,R_=64,128,32,16
r=Rete(2)
for j in(0,1):r.warp(j,0,9,10+2*j,12)
r.passo(n=300);r.collega();r.passo(n=120);print(r.st(0),r.st(1),r.pos(0),r.pos(1));r.foto('collegati')
if TT=='cammina':
    for d,n in((D_,40),(L_,40),(U_,60),(R_|2,60)):r.passo({0:d},n);r.foto(str(d))
    r.passo(n=60);r.foto('fermo');print(r.pos(0),r.pos(1))
    # gli oggetti dell'amico nell'altra partita
    for j in(0,1):
        L=r.e[j].L;print([(hex(L.r8(0x2037350+36*k+8)),L.r8(0x2037350+36*k+5),L.r16(0x2037350+36*k+16)-7,L.r16(0x2037350+36*k+18)-7) for k in range(16) if L.r8(0x2037350+36*k)&1])
    r.salva('n_cammina.png',2);print('byte',r.bytes,'%.0fs'%(time.time()-T0))
MOS=[57,57,57,57]
STA=int(open('k/sta').read(),16);SY_=json.load(open('k/dlc.sym'))
def premi(j,k,g=14):r.passo({j:k},4);r.passo(n=g)
def parla(voce):
    # il giocatore 0 va accanto al giocatore 1 e gli parla
    r.passo({0:R_},24);r.passo(n=20);premi(0,A,60);r.foto('menu')
    for _ in range(voce//2 if False else voce):premi(0,D_)
    r.foto('scelta');premi(0,A,90);r.foto('chiede')
    for _ in range(12):
        premi(1,A,25)
        if r.e[1].L.r8(Z_+0x23b6+5) or r.e[1].L.r8(Z_+0x23b6):break
    r.foto('risponde')
def lotta(maxf=int(os.environ.get('MX',14000)),ogni=int(os.environ.get('OG',300)),foto=int(os.environ.get('FO',24)),mosse=(57,57,57,57),danno=True,js=(0,1)):
    k=0;vis=set();fin=0
    while k<maxf:
        ks={}
        for j in js:
            L=r.e[j].L
            if inbat(r.e[j]):vis.add(j)
            if L.r32(0x30022c4)&~1==0x81afcb8 and k%120==0:L.w8(0x203cec8+9,random.randrange(1,6))
            if k%24<3:ks[j]=A if L.r32(0x30022c4)&~1!=0x81afcb8 else (0,A,A,A,2)[k//24%5]
        for j in js:
            L=r.e[j].L
            if L.r8(0x2022fec)&4 and inbat(r.e[j]) and k%10==0:
                for q in range(4):
                    if L.r16(BM+0x58*q+0x2c):L.w16(BM+0x58*q+12,MOS[q]);L.w8(BM+0x58*q+0x24,20)
            if danno and L.r8(0x2022fec)&4 and inbat(r.e[j]) and k>900 and k%10==0:
                for q in danno if isinstance(danno,tuple) else (1,):
                    if L.r16(BM+0x58*q+0x28)>30:L.w16(BM+0x58*q+0x28,20)
        r.passo(ks);k+=1
        if k%ogni==0 and len(r.im)<foto:r.foto('%d'%k)
        if len(vis)==len(js) and all(r.e[j].L.r32(0x30022c4)&~1==OW for j in js):
            fin+=1
            if fin>5:break
        if time.time()-T0>int(os.environ.get('TM',85)):print('tempo');break
    return k,vis,[r.e[j].L.r8(OUT) for j in js]
if TT in('uno','doppio','squadra','caccia'):
    v=dict(uno=0,doppio=1,squadra=2,caccia=3)[TT]
    if TT=='caccia':
        for j in(0,1):r.warp(j,0,16,8+2*j,9)
        r.passo(n=300);r.foto('erba')
    parla(v);print(r.st(0),r.st(1));print('lotta',lotta(danno=(1,3)));r.passo(n=100);r.foto('dopo')
    for _ in range(4):premi(0,A,60);premi(1,A,60);r.foto('fine')
    print(r.pos(0),r.pos(1),[hex(r.e[j].L.r32(0x30022c4)) for j in(0,1)],[r.e[j].L.r8(STA) for j in(0,1)],'%.0fs'%(time.time()-T0));r.salva('n_%s.png'%TT,4)
if TT=='segui':
    parla(4);print('lead',[r.e[j].L.r8(Z_+0x23ca) for j in(0,1)])
    for _ in range(3):premi(0,A,40);premi(1,A,40)
    for d,n in((D_,60),(L_,80),(U_,90),(R_|2,60)):r.passo({1:d},n);r.foto(str(d));print(r.pos(0),r.pos(1))
    # il capogruppo cambia mappa
    r.warp(1,0,0,20,12);r.passo(n=500);r.foto('altra mappa');print(r.pos(0),r.pos(1))
    r.passo({1:R_},60);r.passo(n=30);print(r.pos(0),r.pos(1));premi(0,2,60);r.foto('B')
    for _ in range(6):premi(0,A,60);r.foto('stacca')
    r.passo(n=300);r.foto('casa');print('dopo',r.pos(0),r.pos(1),'lead',r.e[0].L.r8(Z_+0x23ca));r.salva('n_segui.png',3)
