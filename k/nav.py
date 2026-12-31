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
def perid(g,m,i,dopo=500):SC(0,b'\x39'+bytes([g,m,i])+H(0xffff)+H(0xffff)+b'\x27\x6c\x02');r.passo(n=dopo)
def lungo():         # mappe piu' lunghe di 127 caselle: il compagno finiva al centro
    perid(37,42,2);va(U_,2,300);stato('Percorso 23, in fondo');va(L_,2);stato('avanti')
def diglett():
    perid(35,37,0);stato('Grotta Diglett');perid(35,38,0);va(U_,1);va(D_,1);r.passo({0:D_},40);r.passo(n=400);stato('usciti dalla Grotta Diglett');va(D_,2);stato('fuori')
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
sys.path.insert(0,S_+'/net');import sy;RIS=sy.RAM['gSpecialVar_Result']
def parla():            # si gira verso il marinaio e gli parla
    for d in(U_,R_,D_,L_):
        premi(0,d,16);premi(0,A,40)
        if r.e[0].L.r8(CTL):return True
def viaggia(no):        # risponde NO alla prima domanda (se serve) e poi SI
    L=r.e[0].L;q0=r.pos(0)[:2]
    if no:
        L.w16(RIS,7)
        for _ in range(30):
            premi(0,2,40)
            if L.r16(RIS)==0:break
    for _ in range(26):
        premi(0,A,50)
        if r.pos(0)[:2]!=q0:break
    r.passo(n=500)
def settipelago():
    pianta(37,5,25,30,400);assert parla();viaggia(1);stato('primo porto')
    visti=[]
    for _ in range(9):
        p=r.pos(0)
        if p[:2] in visti:break
        visti.append(p[:2])
        if not parla():print('??? nessun marinaio in',p);r.foto('nessuno');return
        viaggia(0);stato('porto dopo')
    print('porti visti',len(visti));parla();viaggia(1);stato('di nuovo ad Aranciopoli')
def vola(reg,sec,t):    # menu, POKéMON, VOLO, SELECT per la regione, cursore sulla citta', A
    L=r.e[0].L;premi(0,8,40)
    for _ in range(9):
        if L.r8(0x2037610+L.r8(0x203760e))==1:break
        premi(0,D_,8)
    premi(0,A,120);premi(0,A,30);premi(0,D_,10)
    if t=='primo':r.foto('menu')
    premi(0,A,200)
    for _ in range(5):
        if L.r8(0x203f7f0)==reg:break
        premi(0,4,60)
    M=L.r32(0x203a144);X,Y=L.r8(0x859dee8+8*sec)+1,L.r8(0x859dee8+8*sec+1)+2
    for _ in range(60):
        x,y=L.r16(M+0x54),L.r16(M+0x56)
        if(x,y)==(X,Y):break
        premi(0,R_ if x<X else L_ if x>X else D_ if y<Y else U_,12)
    r.foto('mappa '+t);print('regione',L.r8(0x203f7f0),'cursore',(x,y),'voluto',(X,Y));premi(0,A,100);r.foto('decollo');r.passo(n=160);r.foto('in volo');r.passo(n=800);stato('volo '+t)
def volo():
    SC(0,b'\x7b\x00\x00\x13\x00\x02');SC(0,b'\x29\x6c\x08\x29\x77\x08\x29\x70\x08'+b''.join(b'\x29'+H(0x2890+i) for i in(0,5,13))+b'\x02')
    pianta(0,9,10,12);va(L_,3)
    vola(0,8,'primo');va(D_,2);stato('cammina')
    vola(1,int(os.environ['SK']),'a Kanto');va(D_,2);stato('cammina a Kanto')
    vola(2,int(os.environ['SI']),'al Settipelago');vola(0,1,'ritorno a Hoenn')
def lascia():
    pianta(0,9,5,10);va(U_,1);r.passo({0:U_},40);r.passo(n=260);stato('in casa');premi(1,2,80)
    for _ in range(6):premi(1,A,60)
    r.foto('1 smette');r.passo(n=300);print('il giocatore 2 ha smesso:',r.pos(1),lead(1),'bloccato',r.e[1].L.r8(CTL))
    a=r.pos(1);r.passo({1:L_},30);r.passo(n=30);b=r.pos(1);print('si muove da solo',a,b)
# coppia di allenatori: chi segue combatte insieme. CC=gemelle|due|kanto  EV=perde|cade|cade0|uno (EV=uno: un solo Pokemon a testa)
def fl(j,f):L=r.e[j].L;return L.r8(L.r32(0x3005d8c)+0x1270+(f>>3))>>(f&7)&1
def coppia():
    EV=os.environ.get('EV','');CC=os.environ.get('CC','gemelle');PP=0x20244ec;L=r.e[0].L;BM=0x2024084;Q=[0,1]
    for j in Q:
        LL=r.e[j].L
        for i in range(600):LL.w8(PP+i,0)
        LL.w8(0x20244e9,0)
        for i in range(1 if EV=='uno' else 3):SC(j,b'\x79'+H([277,130,65][i]+j)+bytes([25])+bytes(11)+b'\x02')
    A_,B_=dict(gemelle=(483,0),due=(114,615),kanto=(0x2000+121,0x2000+130)).get(CC,(271,0))
    den=lambda j:sum(r.e[j].L.r32(r.e[j].L.r32(0x3005d8c)+0x490+0*k)^r.e[j].L.r32(r.e[j].L.r32(0x3005d90)+0xac) for k in(0,))
    esp=lambda j:[(r.e[j].L.r8(PP+100*i+0x54),r.e[j].L.r16(PP+100*i+0x56)) for i in range(r.e[j].L.r8(0x20244e9))]
    pers=lambda j:[r.e[j].L.r32(PP+100*i) for i in range(r.e[j].L.r8(0x20244e9))]
    d0=[den(j) for j in Q];e0=[esp(j) for j in Q];p0=[pers(j) for j in Q];raw0=[bytes(r.e[j].L.r8(PP+i) for i in range(300)) for j in Q]
    if CC=='gemelle':pianta(0,19,int(os.environ.get('GX','28')),18);va(U_,1);va(U_,1,60)
    else:
        pianta(0,9,10,14);va(L_,2);L.w8(0x30060a8,0 if CC=='palestra' else 2);L.w16(0x2038bca,A_);L.w16(0x2038bcc,B_);r.script(0,b'\x69\x5d\x6b\x02')
    if EV=='uno':premi(0,A,30)
    os.environ['RAFF']=os.environ.get('RAF2','0')
    r.foto('incontro');vis=set();k=0;perso=0;tipi=set()
    ult=None;tu=r.t
    while k<26000 and time.time()-T0<float(os.environ.get('TM','85')):
        ks={}
        if k%20==0:
            for j in Q:
                c=cb(j);x=r.e[j].L
                if c==0x81afcb8:
                    q=[i for i in range(6) if x.r16(PP+100*i+0x56)] or [0];f=k//20%6
                    if f==1:x.w8(0x203cec8+9,q[(k//120+j)%len(q)])
                    ks[j]=(2,0,2,A,A,A)[f]
                elif inbat(r.e[j]) or x.r8(CTL):ks[j]=A
        r.passo(ks,3 if ks else 1);k+=3 if ks else 1
        if k%20:pass
        for j in Q:
            x=r.e[j].L
            if x.r8(Z_+0x23b6):vis.add(j);tipi.add((j,x.r8(Z_+0x23b6+3),hex(x.r32(0x2022fec))))
        if L.r8(0x2022fec)&4 and inbat(r.e[0]) and k>900 and vis=={0,1}:
            for q in range(4):
                a=BM+0x58*q
                if L.r16(a+0x2c):[(L.w16(a+12+2*z,(150 if q%2==0 else 129) if EV=='perde' else 57),L.w8(a+0x24+z,20)) for z in range(4)]
                if (q&1)==(0 if EV=='perde' else 1) and L.r16(a+0x28)>3:L.w16(a+0x28,2)
        if EV.startswith('cade') and not perso and (vis=={0,1} and k>(1500 if EV=='cade' else 0) if EV=='cade' else L.r8(Z_+0x23b6+0x23+0) if 0 else (len(vis)==0 and k>int(os.environ.get('KC','60')) if EV=='cade0' else 0)):
            perso=k;r.on=False;print('cade a',k,'in lotta',sorted(vis))
            for j in Q:r.e[j].L.w8(Z_+4,0)
        if k in(300,303,600,601,900,901,902,1200,1201,1202,1203,1800,1801,1802,1803,2600,2601,2602,2603) and len(r.im)<14 and (len(r.im)<3 or k%300<4):r.foto('%d'%k)
        st=[hex(cb(j)) for j in Q]
        if vis or perso:
            if all(cb(j)==OW and not r.e[j].L.r8(CTL) for j in Q):
                fin=locals().get('fin',0)+1
                if fin>120:break
            else:fin=0
    r.foto('fine')
    if k>=26000 or time.time()-T0>float(os.environ.get('TM','85')):
        for j in Q:x=r.e[j].L;print('   fermo?',j,'scr',hex(x.r32(0x2024214)),'exec',hex(x.r32(0x2024068)),'mf',hex(x.r32(0x3005d04)),'ctrl',[hex(x.r32(0x3005d60+4*q)) for q in range(4)],'bufA',[x.r8(0x2023064+0x200*q) for q in range(4)],'mons',[(x.r16(BM+88*q),x.r16(BM+88*q+0x28),[x.r16(BM+88*q+12+2*z) for z in range(4)],[x.r8(BM+88*q+0x24+z) for z in range(4)]) for q in range(4)])
    r.passo(n=200)
    print(CC,EV,'fotogrammi',k,'lottano',sorted(vis),'tipi',sorted(tipi),'cb',[hex(cb(j)) for j in Q],'bloccati',[r.e[j].L.r8(CTL) for j in Q])
    print('  battuti: capo',fl(0,0x500+A_) if A_<0x2000 else 'k','%s'%(fl(0,0x500+B_) if 0<B_<0x2000 else '-'),'compagno',fl(1,0x500+A_) if A_<0x2000 else 'k','| soldi',d0,'->',[den(j) for j in Q],'| liv/ps',e0,'->',[esp(j) for j in Q],'| stessa squadra',[pers(j)==p0[j] for j in Q],'esperienza cambiata',[bytes(r.e[j].L.r8(PP+i) for i in range(300))!=raw0[j] for j in Q],'segue',lead(1),'pos',[r.pos(j) for j in Q])
for p in P:
    try:globals()[p]()
    except AssertionError as e:print('ERR',p,'pos',e);r.foto('err')
r.salva('nav_%s%s%s.png'%(P[0],os.environ.get('CC',''),os.environ.get('EV','')),2);print('%.0fs'%(time.time()-T0))
