# casi particolari del gioco in compagnia
import os
CASO=os.environ['CASO'];os.environ['TT']='-';RIT=int(os.environ.get('RIT',6))
src=open(__import__('os').environ.get('SMERALDO','.')+'/k/tn3.py').read()
N=4 if CASO in('quattro','quattro_no') else 2
src=src.replace('r=Rete(2)','r=Rete(%d,rit=%d)'%(N,RIT)).replace("(r.st(0),r.st(1),r.pos(0),r.pos(1))","(0)")
src=src.replace("for j in(0,1):r.warp(j,0,9,10+2*j,12)","for j in range(N):r.warp(j,0,9,10+2*j if j<2 else 7+2*j,12 if j<2 else 14)")
exec(src)
PP=lambda j:bytes(r.e[j].L.r8(0x20244ec+i) for i in range(600))
prima=[PP(j) for j in range(N)]
campo=lambda j:r.e[j].L.r32(0x30022c4)&~1==OW
lib=lambda j:r.e[j].L.r8(STA)==0 if False else True
def fine():
    print(CASO,'campo',[campo(j) for j in range(N)],'nb',[r.e[j].L.r8(Z_+0x23b6) for j in range(N)],'squadra uguale',[PP(j)==prima[j] for j in range(N)],'pos',[r.pos(j) for j in range(N)],'%.0fs'%(time.time()-T0));r.salva('v_%s.png'%os.environ.get('NM',CASO),4 if N==2 else 2)
def chiudi(js,n=4):
    for _ in range(n):
        for j in js:premi(j,2,30)
    r.foto('chiuso')
def cammina():
    a=[r.pos(j) for j in range(N)];r.passo({j:D_ for j in range(N)},40);r.passo(n=20);b=[r.pos(j) for j in range(N)];print('si muovono dopo',[x!=y for x,y in zip(a,b)])
if CASO=='no':
    parla(0) if False else None
    r.passo({0:R_},24);r.passo(n=20);premi(0,A,60);premi(0,A,150);r.foto('chiesto');premi(1,A,60);premi(1,2,60);r.foto('rifiuto');premi(1,2,60);r.passo(n=60);r.foto('risposta');chiudi((0,1));cammina();fine()
if CASO=='annulla':
    r.passo({0:R_},24);r.passo(n=20);premi(0,A,60);premi(0,A,150);r.passo({0:2},90);r.passo(n=60);r.foto('annullato')
    for _ in range(3):premi(1,A,60);r.foto('l altro dice si');premi(0,A,60)
    r.passo(n=1000);r.foto('dopo');chiudi((0,1));cammina();fine()
if CASO=='occupato':  # l'altro ha il menu aperto: non risponde
    premi(1,8,60);r.foto('menu altro');r.passo({0:R_},24);r.passo(n=20);premi(0,A,60);premi(0,A,150);r.passo(n=1600);r.foto('scaduto');chiudi((0,1));chiudi((0,1));cammina();fine()
if CASO=='cade':
    parla(int(os.environ.get('V','0')));k=0
    lotta(maxf=int(os.environ.get('Q','1300')),danno=False);r.foto('prima')
    for j in(0,1):r.e[j].L.w8(Z_+4,0)
    r.on=False;r.passo(n=400);r.foto('caduta')
    for _ in range(3):premi(0,A,60);premi(1,A,60);r.foto('msg')
    chiudi((0,1));cammina()
    # si ricollegano e rifanno la lotta
    r.q=[];r.collega();r.passo(n=200);r.foto('ricollegati');print('on',[r.st(j)['on'] for j in(0,1)]);fine()
if CASO=='bye':
    parla(0);lotta(maxf=1300,danno=False)
    # il server avvisa: l'altro giocatore e' uscito
    L=r.e[0].L;w=L.r16(Z_+12)
    for i,c in enumerate((4,0,1,11)):L.w8(Z_+0x1010+((w+i)&4095),c)
    L.w16(Z_+12,w+4);r.e[1].L.w8(Z_+4,0);r.passo(n=300);r.foto('uscito');premi(0,A,60);premi(0,A,60);r.foto('msg');chiudi((0,));fine()
if CASO=='fuga':
    parla(int(os.environ.get('V','0')));js=(0,1);k=0
    while k<4000 and not(k>900 and all(campo(j) for j in js)):
        ks={}
        if k<800:
            if k%24<3:ks={1:A,0:A} if k<500 else {}
        else:
            for q in range(4):r.e[0].L.w8(0x20244ac+q,3)
            if k%24<3:ks={0:A,1:A}
        r.passo(ks);k+=1
        if k%300==0:r.foto(str(k))
    print(k,[r.e[j].L.r8(OUT) for j in js])
    for _ in range(3):r.passo(n=60);r.foto('msg');premi(0,A,20);premi(1,A,20)
    chiudi(js);cammina();fine()
if CASO in('quattro','quattro_no'):
    parla(6)
    for _ in range(10):
        for j in(2,3):
            premi(j,A if CASO=='quattro' or j==2 else 2,20)
        if r.e[3].L.r8(Z_+0x23b6):break
    r.foto('invitati')
    if CASO=='quattro':print('lotta',lotta(js=(0,1,2,3),danno=(1,3),ogni=700,foto=30,maxf=int(os.environ.get('MF','16000'))))
    for _ in range(3):
        r.passo(n=60);r.foto('msg')
        for j in range(4):premi(j,A,10)
    chiudi(range(4));cammina();fine()
if CASO=='squadra':
    parla(2);print('lotta',lotta(danno=(1,3),ogni=900,foto=30,maxf=24000))
    for _ in range(3):r.passo(n=60);r.foto('msg');premi(0,A,20);premi(1,A,20)
    chiudi((0,1));cammina();fine()
if CASO=='cattura':
    for j in(0,1):r.warp(j,0,16,8+2*j,9)
    r.passo(n=300);parla(3);print('lotta',lotta(danno=(1,3),ogni=900))
    n0=[r.e[j].L.r8(0x20244e9) for j in(0,1)];L=r.e[0].L;k=0
    print('BALL',[L.r16(L.r32(0x3005d8c)+0x650+4*i) for i in range(4)])
    # LOTTA -> ZAINO -> BALL
    while k<5000:
        ks={}
        for j in(0,1):
            L=r.e[j].L;L.w8(0x20244ac,1);L.w8(0x203ce58+5,1)
            for q in range(5):L.w16(0x203ce58+8+2*q,0)
            if k%30<3:ks[j]=A
        r.passo(ks);k+=1
        if k%250==0:r.foto(str(k))
        if k>1200 and all(campo(j) for j in(0,1)):break
    r.passo(n=60);r.foto('fine');chiudi((0,1));print('esito',[r.e[j].L.r8(OUT) for j in(0,1)],'squadra',n0,[r.e[j].L.r8(0x20244e9) for j in(0,1)]);cammina();fine()
