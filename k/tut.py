# partite online casuali: V 0 1v1, 1 doppio, 2 squadra, 3 caccia, 6 2v2, 7 2v1 ; EV gelo|esce|cade|picchi ; ripete finche' c'e' tempo
import os
os.environ['TT']='-';G=lambda k,d:os.environ.get(k,str(d));V=int(G('V',3));N=int(G('N',{6:4,7:3}.get(V,2)));SEME=int(G('SEME',0));S_=G('SMERALDO','.');EV=G('EV','');TM=float(G('TM',75));JJ=range(N)
SQ=([int(x) for x in G('SQ','3').split(',')]*4)[:N];LV=[int(x) for x in G('LV','3,7' if V==3 else '30,60').split(',')]
src=open(S_+'/k/tn3.py').read().replace('r=Rete(2)',"r=Rete(%d,rom=G('ROM','k/uni.gba'),rit=int(G('RIT','6')))"%N).replace("(r.st(0),r.st(1),r.pos(0),r.pos(1))","(0)").replace("r.passo(n=300);r.collega()","squadre();r.passo(n=300);r.collega()")
src=src.replace("for j in(0,1):r.warp(j,0,9,10+2*j,12)","for j in range(N):r.warp(j,0,17,(18,20,21,22)[j],9) if V==3 else r.warp(j,0,9,10+2*j if j<2 else 7+2*j,12 if j<2 else 14)")
import random as _r
rg=_r.Random(SEME);SPEC=list(range(1,202))+list(range(202,252))+list(range(277,412));PP=0x20244ec;PC=0x20244e9
def squadre():
    from struct import pack
    for j in JJ:
        L=r.e[j].L;r.passo(n=200)
        for i in range(0,600,4):L.w32(PP+i,0)
        L.w8(PC,0)
        for _ in range(SQ[j]):runscript(r.e[j],b'\x79'+pack('<HBHIIB',rg.choice(SPEC),rg.randint(*LV),0,0,0,0)+b'\x02');r.passo(n=6)
        if G('MM',0)!='0':
            for i in range(SQ[j]):
                for z in range(4):runscript(r.e[j],b'\x7b'+pack('<BBH',i,z,rg.choice([rg.randint(1,354),rg.randint(1,354),57,85,53,89,58]))+b'\x02');r.passo(n=3)
                if i>1 and rg.random()<.25:L.w16(PP+100*i+0x56,rg.choice([0,1]))
                elif rg.random()<.2:L.w32(PP+100*i+0x50,rg.choice([8,16,64,3]))
# un giocatore puo' congelarsi (scheda in secondo piano)
t2=open(S_+'/k/tn2.py').read();a="                x.run(1,(keys or {}).get(j,0))\n";assert a in t2
t2=t2.replace(a,"                if s.t<GELO.get(j,0):continue\n"+a);GELO={}
open(S_+'/k/_tn2g_%d.py'%os.getpid(),'w').write(t2);src=src.replace('/tn2.py','/_tn2g_%d.py'%os.getpid());assert '_tn2g' in src
exec(src);os.remove(S_+'/k/_tn2g_%d.py'%os.getpid())
random.seed(SEME);CTL=0x3000f2c;b8=lambda j,a:r.e[j].L.r8(a);nb=lambda j:b8(j,Z_+0x23b6);lead=lambda j:b8(j,Z_+0x23ca);cb=lambda j:r.e[j].L.r32(0x30022c4)&~1
PMS=lambda j:[bytes(b8(j,PP+100*i+z) for z in range(8)).hex() for i in range(b8(j,PC))]
NOMI=lambda j:[(r.e[j].L.r16(PP+100*i+0x56),b8(j,PP+100*i+0x54)) for i in range(b8(j,PC))]
VIVI=set(JJ);male=[];DU={}
def err(t):male.append(t);print('  !!',t);r.foto('!! '+t[:40])
def stato(j):
    L=r.e[j].L;return (L.r32(0x2024214),L.r32(0x2024068),L.r32(0x3005d04),L.r32(0x30022c4),L.r8(0x203ced1))+tuple(L.r16(BM+0x58*q+0x28) for q in range(4))+tuple(L.r16(PP+100*i+0x56) for i in range(6))
def tasti(j,k):
    L=r.e[j].L;c=cb(j)
    if c==0x81afcb8:                                 # squadra: si sceglie a turno uno in forze, scrivendo il cursore
        if (k//126)%5==4:return 2 if (k//18)%2 else 0     # ogni tanto si esce dal menu
        f=(k//18)%7;q=[i for i in range(6) if L.r16(PP+100*i+0x56)] or [0]
        if f==1:L.w8(0x203cec8+9,q[_r.Random(k//126*7+j+SEME).randrange(len(q))])
        return {0:2,2:0,3:A,5:A,6:A}.get(f,0) if f else 2
    if inbat(r.e[j]):
        if G('MOSSA',0)!='0' and k>1000 and L.r8(0x2022fec)&4:      # tutti (o solo i nemici) usano questa mossa
            for b in range(4):
                if L.r16(BM+0x58*b+0x2c) and (G('CHI','tutti')=='tutti' or b&1):
                    for z in range(4):L.w16(BM+0x58*b+12+2*z,int(G('MOSSA',0)));L.w8(BM+0x58*b+0x24+z,20)
        for b in range(4):
            L.w8(0x20244ac+b,rg.choices((0,1,2,3),(90,3,6,float(G('FUGA',1))))[0]);L.w8(0x20244b0+b,rg.randrange(4)) if rg.random()<.5 else 0
        return rg.choice([A]*9+[D_,L_,2,8])
    if c==OW:return 2 if b8(j,CTL) else 0
    return rg.choice([A,A,A,2,8,D_])
EP=0x2024744
def lati():
    # ogni copia: (squadra del lato 0, squadra del lato 1), viste dal proprio lato
    o=[]
    for j in JJ:
        L=r.e[j].L;f=[tuple((L.r8(a+100*i+0x54),L.r16(a+100*i+0x56)) for i in range(6)) for a in(PP,EP)]
        id_=L.r16(0x20229e8+28*L.r8(Z_+0x23b8)+0x18);o.append(tuple(f if id_%2==0 else f[::-1]))
    return o
DV=[0]
def diverge(k):
    if V not in(6,7) or not all(nb(j) and inbat(r.e[j]) and not r.e[j].L.r32(0x2024068)&~0xf for j in JJ):DV[0]=0;return
    v=lati();DV[1:]=[DV[1]+1 if len(DV)>1 else 1]
    if all(x==v[0] for x in v):DV[0]=0;return
    DV[0]+=1
    if DV[0]==60:
        print('   DIVERGENZA a',k)
        for x in v:print('     ',x)
        err('divergenza a %d'%k)
def segui_lotta(n0):
    os.environ['RAFF']=G('RAF2',G('RAFF','0'))      # RAF2: a raffica solo in lotta (nei menu il robot sbaglierebbe voce)
    vv={};ult=r.t;k=0;ks={};fin=0;vis=set();q0=r.t;ev=rg.randint(300,3500) if EV else 0;hanno=set()
    while time.time()-T0<TM+15:
        if k%18==0:ks={j:tasti(j,k) for j in VIVI}
        r.passo(ks if k%18<3 else None);k+=1
        for j in VIVI:
            if nb(j):vis.add(j)
        if ev and k==ev:
            j=rg.choice(sorted(VIVI));print('  evento',EV,'giocatore',j,'al fotogramma',k,'in lotta',[nb(q) for q in JJ])
            if EV=='gelo':GELO[j]=r.t+int(G('DG',900))
            if EV=='cade':
                r.on=False
                for q in JJ:r.e[q].L.w8(Z_+4,0)
            if EV=='esce':
                r.e[j].L.w8(Z_+4,0);VIVI.discard(j)
                r.q=[m for m in r.q if m[1]!=j]
                for q in VIVI:r.q.append((r.t+r.rit+3,q,j,bytes((4,0,j,11))))
            r.foto('evento');ult=r.t
        if EV=='picchi' and k%1500==700:r.rit=rg.choice((60,120))
        if EV=='picchi' and k%1500==1100:r.rit=int(G('RIT',6))
        if k%10==0 and k>900:diverge(k)
        if k%15000==0:print('   k',k,'PS',[y for x,y in NOMI(0)[:3]],[y for x,y in NOMI(2)[:3]] if N>2 else '','|',[y for x,y in NOMI(1)[:3]],[y for x,y in NOMI(3)[:3]] if N>3 else '',flush=True)
        if k%10==0 and G('DUP',0)!='0':
            for j in VIVI:
                p=PMS(j);z=(tuple(p),tuple(b8(j,0x203cf00+q) for q in range(3)),tuple(r.e[j].L.r16(0x202406e+2*q) for q in range(4)))
                if DU.get(j)!=z:
                    DU[j]=z;print('   d',k,j,[x[:4] for x in p],'ord',['%02x'%x for x in z[1]],'campo',z[2],'cb',hex(cb(j))[-5:],'scr',hex(r.e[j].L.r32(0x2024214)))
        if k%10==0:
            v=[stato(j) for j in VIVI]
            if v!=vv:vv=v;ult=r.t
            elif r.t-ult>3500:
                for j in JJ:
                    x=r.e[j].L;print('   fermo',j,'me',b8(j,Z_+0x23b8),'scr',hex(x.r32(0x2024214)),'exec',hex(x.r32(0x2024068)),'mf',hex(x.r32(0x3005d04)),'tipo',hex(x.r32(0x2022fec)),'ctrl',[hex(x.r32(0x3005d60+4*q)) for q in range(4)],'bufA',[x.r8(0x2023064+0x200*q) for q in range(4)],'bufB',[x.r8(0x2023864+0x200*q) for q in range(4)],'UI..',[x.r8(0x203f6b0+q) for q in range(5)],'anelli',[x.r16(Z_+8+2*q) for q in range(4)],'brs',[x.r8(0x300307c+q) for q in range(4)],'cl/sb',[b8(j,Z_+0x23be+q) for q in range(4)],'pend',x.r16(Z_+0x23b4),'azioni',[x.r8(0x2024274+q) for q in range(4)],'comm',[x.r8(0x2024332+q) for q in range(8)],'coda',len([m for m in r.q if m[1]==j]))
                err('BLOCCO cb %s nb %s'%([hex(cb(j)) for j in JJ],[nb(j) for j in JJ]));return False
        if all(cb(j)==OW and not b8(j,CTL) and not nb(j) for j in VIVI):
            fin+=1
            if fin>150:return k
        else:fin=0
        if k>int(G('MAXF',45000)):print('  lunga: tempo, ps',[NOMI(j) for j in JJ]);return None
    print('  tempo scaduto a',k,'fotogrammi (non un blocco)');return None
def controlla(t,pr):
    for j in VIVI:
        d=PMS(j)
        if d[:len(pr[j][0])]!=pr[j][0] or len(d)>len(pr[j][0])+1 or V!=3 and len(d)!=len(pr[j][0]):err('%s squadra %d cambiata %s -> %s'%(t,j,pr[j][0],d))
        if V!=3 and NOMI(j)!=pr[j][1]:err('%s ps/livelli di %d cambiati %s %s'%(t,j,pr[j][1],NOMI(j)))
        L=r.e[j].L
        if L.r32(0x2022fec)&2:err('%s bandiera di collegamento rimasta a %d'%(t,j))
def cura():
    for j in VIVI:r.script(j,b'\x25\x00\x00\x02')
    r.passo(n=20)
esiti=[];gi=0
if V==3:
    r.passo({0:R_},24);r.passo(n=20);premi(0,A,60)
    for _ in range(3):premi(0,D_)
    premi(0,A,120)
    for _ in range(14):
        for j in JJ:premi(j,A,20)
        if all(lead(j)==0 for j in JJ[1:]):break
    for _ in range(5):premi(0,2,24)
    if not all(lead(j)==0 for j in JJ[1:]):err('non accodati %s'%[lead(j) for j in JJ])
while time.time()-T0<TM and not male:
    cura();pr={j:(PMS(j),NOMI(j)) for j in JJ}
    if V==3:
        for q in range(400):
            x,y=r.pos(0)[2:];d=R_ if x<20 else L_ if x>24 else D_ if y<8 else U_ if y>9 else rg.choice([L_,R_,U_,D_]);r.passo({0:d},17);r.passo(n=3)
            if any(nb(j) or cb(j)!=OW for j in VIVI):break
        else:err('nessun incontro');break
        r.passo(n=120)
        if EV=='gelo' and int(G('DG',900))>1200 and gi:break
        if len(VIVI)>1 and sum(nb(j)>0 for j in VIVI)<2:err('incontro senza squadra %s'%[nb(j) for j in JJ])
    else:
        if gi:
            for j in JJ:r.warp(j,0,9,10+2*j if j<2 else 7+2*j,12 if j<2 else 14)
            r.passo(n=300)
        parla(V)
        for _ in range(30):
            if all(nb(j) for j in JJ):break
            for j in range(1,N):premi(j,A,12)
        if not all(nb(j) for j in JJ):err('lotta non partita %s'%[nb(j) for j in JJ]);break
    r.im=r.im[-6:];gi+=1;k=segui_lotta(gi)
    if G('RAF2',''):os.environ['RAFF']='0'
    if k:esiti.append((k,[b8(j,OUT) for j in JJ]));controlla('dopo %d'%gi,pr)
    if not k or G('UNA',0)!='0':break
    if EV in('cade','esce') :
        if EV=='esce' and V==3 and len(VIVI)>1 and 0 in VIVI:pass
        else:break
if V==3 and not male and 0 in VIVI and EV!='cade' and k:
    for d in(L_,L_,R_,R_):r.passo({0:d},18)
    r.passo(n=90);p=[r.pos(j) for j in JJ]
    if not any(nb(j) or cb(j)!=OW for j in VIVI) and any(abs(p[j][2]-p[0][2])+abs(p[j][3]-p[0][3])>4 for j in VIVI):err('fila rotta %s lead %s'%(p,[lead(j) for j in JJ]))
r.foto('fine');NOME='tut_%d_%s%d'%(V,EV,SEME);r.im=r.im[-12:];r.salva(NOME+'.png',2)
if male:[r.e[j].L.e_save(('k/%s_%d.st'%(NOME,j)).encode()) for j in JJ]
print('confronti fra le copie',DV[1:]);print('RIS','MALE' if male else 'bene','V',V,'N',N,'SQ',SQ,'LV',LV,'EV',EV or '-','RIT',G('RIT',6),'seme',SEME,'lotte',esiti,'%.0fs'%(time.time()-T0))
