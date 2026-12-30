# il capogruppo va in giro: i compagni devono arrivare con lui, ovunque
import os
os.environ['TT']='-';N=int(os.environ.get('N','3'));S_=os.environ.get('SMERALDO','.');P=os.environ['PR'].split(',')
sv=os.environ.get('SAVN','k/episodio.sav')
src=open(S_+'/k/tn3.py').read().replace('r=Rete(2)',"r=Rete(%d,rom=os.environ.get('ROM','k/uni.gba'),sav=%r,rit=int(os.environ.get('RIT','6')))"%(N,sv)).replace("(r.st(0),r.st(1),r.pos(0),r.pos(1))","(0)")
src=src.replace("for j in(0,1):r.warp(j,0,9,10+2*j,12)","PO=r.pos(0)\nfor j in range(N):r.warp(j,0,9,8+2*j if j<2 else 9+j,12)")
exec(src)
CTL=0x3000f2c;JJ=range(N);lead=lambda j:r.e[j].L.r8(Z_+0x23ca);cb=lambda j:r.e[j].L.r32(0x30022c4)&~1
r.passo({0:R_},24);r.passo(n=20);premi(0,A,60)
for _ in range(3):premi(0,D_)
premi(0,A,120)
for _ in range(14):
    for j in JJ:premi(j,A,20)
    if all(lead(j)==0 for j in JJ[1:]):break
for _ in range(6):premi(0,2,30)
print('capogruppo',[lead(j) for j in JJ]);r.im=[]
def stato(t):
    p=[r.pos(j) for j in JJ];c=[r.e[j].L.r8(CTL) for j in JJ];av=[r.e[j].L.r8(0x2037590) for j in JJ]
    ok=all(q[:2]==p[0][:2] and abs(q[2]-p[0][2])+abs(q[3]-p[0][3])<=j+2 for j,q in enumerate(p)) and all(lead(j)==0 for j in JJ[1:]) and not any(c[1:]) and all(cb(j)==cb(0) for j in JJ)
    print('OK ' if ok else '???',t,p,'seguono',[lead(j) for j in JJ],'bloccati',c,'avatar',av,'cb',[hex(cb(j))[-5:] for j in JJ] if len({cb(j) for j in JJ})>1 else '');r.foto(t)
def va(k,n=1,at=20):r.passo({0:k},16*n+6);r.passo(n=at)
def pianta(g,m,x,y,dopo=260):r.warp(0,g,m,x,y);r.passo(n=dopo);p=r.pos(0);assert p==(g,m,x,y),p
SC=lambda j,b:(r.script(j,b),r.passo(n=10))
def casa():
    pianta(0,9,5,10);va(U_,1);stato('davanti alla porta');r.passo({0:U_},40);r.passo(n=260);stato('entrati in casa')
    va(U_,5);stato('in cucina');r.passo({0:U_},40);r.passo(n=260);stato('scale 2 piano');va(L_,1);va(D_,2);stato('camera')
    r.passo({0:U_},60);va(R_,2,200);va(U_,1,200);stato('di nuovo giu?')
    pianta(1,0,8,6);va(D_,1);va(D_,3,260);stato('usciti di casa');va(D_,3);stato('fuori')
def confine():
    pianta(0,16,10,3);va(U_,2);stato('verso il confine');va(U_,2);stato('oltre il confine');va(U_,3);stato('in citta');va(D_,7);stato('tornati nel 101')
def rientro():       # al posto della sconfitta: un compagno si ritrova altrove
    pianta(0,9,10,12);va(L_,3);stato('insieme');r.warp(1,2,2,7,5);r.passo(n=300);print('compagno al Centro',r.pos(1));va(R_,3,300);stato('ha raggiunto il gruppo');va(L_,2);stato('di nuovo in fila')
def acqua():          # il capogruppo arriva direttamente in acqua (per esempio da una grotta)
    x,y=[int(q) for q in os.environ['ACQ'].split(',')];pianta(0,18,x+4,y,400);stato('arrivo in acqua');va(R_,3,40);stato('avanti')
def esceasc():
    pianta(13,16,2,3);va(U_,1);va(U_,1,300);stato('in ascensore');premi(1,2,80)
    premi(1,A,80);premi(1,A,60);premi(1,D_,10);premi(1,A,60)
    for _ in range(3):premi(1,2,40)
    print('smette in ascensore',r.pos(1),lead(1));r.passo({1:D_},60);r.passo(n=300);print('esce da solo in',r.pos(1),r.e[1].L.r8(CTL),hex(cb(1)));r.foto('esce da solo')
def lotta(ps):
    L=r.e[0].L;n=L.r8(0x20244e9)
    for i in range(n):
        a=0x20244ec+100*i;L.w16(a+0x56,(1 if i==0 else 0) if ps else L.r16(a+0x58))
        if not ps:
            for o in(0x5a,0x5e,0x60):L.w16(a+o,900)
    SC(0,b'\x5c\x03'+H(333)+H(0)+(0x85e85ce).to_bytes(4,"little")+b'\x02');r.passo(n=400);r.foto('lotta');print('in lotta',[hex(cb(j)) for j in JJ])
    BM=0x2024084
    for q in range(110):
        if cb(0)==0x8038424:
            L.w16(BM+0xc,120 if ps else 33);L.w8(BM+0x24,20)
            if not ps and L.r16(BM+0x58+0x28)>1:L.w16(BM+0x58+0x28,1)
        premi(0,A,30)
        if q==20:r.foto('durante')
        if cb(0)==cb(1):break
    r.passo(n=500);print('mosse',q,'squadra',n)
def allenatore():
    pianta(0,16,8,14);stato('prima della lotta');lotta(0);stato('dopo la vittoria');premi(0,A,40);premi(0,A,40);va(L_,2);stato('riparte')
def sconfitta():
    pianta(0,16,8,14);lotta(1);r.passo(n=300);stato('dopo la sconfitta')
    for _ in range(12):premi(0,2,30)
    va(D_,2);stato('riparte dal centro')
def salto():
    pianta(0,16,8,4);va(D_,1);stato('sopra il dislivello');va(D_,1,40);stato('saltato');va(R_,1);va(D_,3);stato('dopo il salto')
def grotta():
    pianta(0,21,48,18);va(U_,1);va(U_,1,400);stato('nella grotta');pianta(24,7,35,5);va(U_,1);va(U_,1,260);stato('scala giu');va(D_,2);va(L_,2);stato('piano -1')
def bici():
    pianta(0,9,10,12)
    for j in JJ:SC(j,b'\x44\x03\x01\x01\x00\x02')
    L=r.e[0].L;L.w16(L.r32(0x3005d8c)+0x496,259);premi(0,4,60);stato('capo in bici');va(L_,1);r.passo({0:R_},50);r.passo(n=40);stato('pedala');r.passo({0:L_},60);r.passo(n=40);stato('pedala ancora')
    pianta(0,9,5,10,300);va(U_,1);r.passo({0:U_},60);r.passo(n=260);stato('in casa (bici lasciata)')
    va(U_,2);stato('cammina dentro')
def surf():
    x,y=[int(q) for q in os.environ['ACQ'].split(',')]
    for j in(0,):SC(j,b'\x7b\x00\x00\x39\x00\x02');SC(j,b'\x29\x6b\x08\x02')
    pianta(0,18,x-2,y);va(R_,2);stato('riva')
    for _ in range(7):premi(0,A,50)
    r.passo(n=120);stato('in acqua');va(R_,3,40);stato('naviga');va(D_,2,40);stato('naviga 2');va(U_,2,40);va(L_,6,80);stato('di nuovo a riva');va(L_,1,60);stato('a piedi')
def pedane():
    pianta(24,24,31,6);va(U_,1);va(U_,1,300);stato('pedana di teletrasporto');va(D_,1);va(D_,1);stato('due passi dopo')
def ascensore():
    pianta(13,16,2,3);va(U_,1);va(U_,1,300);stato('in ascensore')
    va(L_,1);va(U_,1);va(R_,1)
    for d in (U_,L_,R_,U_):
        premi(0,d,10);premi(0,A,40)
        if r.e[0].L.r8(CTL):break
    r.foto('menu ascensore');premi(0,U_,10);premi(0,A,500);r.foto('salita');stato('arrivati');va(D_,4,300);va(D_,3,300);stato('usciti dal piano')
def nave():
    print('salvataggio',PO);r.warp(0,*PO);r.passo(n=300);stato('dal marinaio');r.passo({0:U_},4);r.passo(n=20)
    for q in range(26):
        premi(0,A,50)
        if q%6==5:r.foto('nave')
        if r.pos(0)[:2]!=PO[:2]:break
    r.passo(n=500);stato('sbarcati');PS=r.pos(0);va(L_,1);va(D_,2);va(L_,2);va(R_,2);stato('a passeggio');r.foto('a passeggio')
    pianta(*PS)
    q0=PS[:2]
    for d in(U_,R_,D_,L_):
        premi(0,d,16);premi(0,A,40)
        if r.e[0].L.r8(CTL):break
    for q in range(26):
        premi(0,A,50)
        if r.pos(0)[:2]!=q0:break
    r.foto('ritorno');r.passo(n=500);stato('ripartiti da Kanto')
def lascia():
    pianta(0,9,5,10);va(U_,1);r.passo({0:U_},40);r.passo(n=260);stato('in casa');premi(1,2,80)
    for _ in range(6):premi(1,A,60)
    r.foto('1 smette');r.passo(n=300);print('il giocatore 2 ha smesso:',r.pos(1),lead(1),'bloccato',r.e[1].L.r8(CTL))
    a=r.pos(1);r.passo({1:L_},30);r.passo(n=30);b=r.pos(1);print('si muove da solo',a,b)
for p in P:
    try:globals()[p]()
    except AssertionError as e:print('ERR',p,'pos',e);r.foto('err')
r.salva('nav_%s.png'%P[0],2);print('%.0fs'%(time.time()-T0))
