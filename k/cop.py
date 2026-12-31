# lotte in coppia a caso: allenatori presi da tutto il gioco, squadre/mosse/tasti casuali, controlli su stato, premi e squadre
# env: SEME N RIT RAF2 TM ; EV gelo|esce0|esce1|cade ; FUGA (peso di FUGGI) ; FORZA debole|pari|forte ; NM Pokemon (es. 1,3) ; EVS=1 mosse evitate no
import os
S_=os.environ.get('SMERALDO','.');os.environ.setdefault('PR','x');os.environ.setdefault('N','2')
exec(open(S_+'/k/nav.py').read().split('\nfor p in P:')[0])
import random as _r
from struct import pack,unpack_from
G=lambda k,d:os.environ.get(k,str(d));SEME=int(G('SEME',1));rg=_r.Random(SEME);random.seed(SEME);TM=float(G('TM',70));EV=G('EV','')
rom=open(S_+'/'+G('ROM','k/uni.gba'),'rb').read();import re
NT=int(re.search(r'TRAINERS (0x[0-9a-f]+)',open(S_+'/k/net_sym.h').read()).group(1),16)-0x8000000
PP=0x20244ec;PC=0x20244e9;BM=0x2024084;EP=0x2024744;OW_=OW;SPEC=list(range(1,252))+list(range(277,412))
b8=lambda j,a:r.e[j].L.r8(a);nb=lambda j:b8(j,Z_+0x23b6);male=[]
def T(i):
    o=NT+40*i;return dict(n=rom[o+32],d=rom[o+24],p=unpack_from('<I',rom,o+36)[0],fl=rom[o],nome=rom[o+4:o+16])
def lv(i):
    t=T(i);st=16 if t['fl']&1 else 8;p=t['p']-0x8000000;return max(rom[p+st*q+2] for q in range(t['n']))
val=[i for i in list(range(1,855))+list(range(0x2001,0x2001+742)) if 0<T(i)['n']<=6 and 0x8000000<T(i)['p']<0xa000000 and i!=1024]
DOP=[i for i in val if T(i)['d'] and T(i)['n']>1];SIN=[i for i in val if not T(i)['d']]
print('allenatori',len(val),'in doppio',len(DOP));
def err(t):male.append(t);print('  !!',t);r.foto('!! '+t[:40])
sq=lambda j,n=6,a=PP:[bytes(b8(j,a+100*i+z) for z in range(100)) for i in range(n)]
soldi=lambda j:(lambda L:L.r32(L.r32(0x3005d8c)+0x490)^L.r32(L.r32(0x3005d90)+0xac))(r.e[j].L)
F=lambda j,i:fl(j,0x500+i) if i<0x2000 else None
def prepara(med):
    d=dict(debole=-15,pari=0,forte=25)[G('FORZA','pari')]
    for j in JJ:
        L=r.e[j].L
        for i in range(0,600,4):L.w32(PP+i,0)
        L.w8(PC,0);n=rg.randint(*map(int,G('NM','1,6').split(',')))
        for i in range(n):
            s=rg.choice(SPEC);SC(j,b'\x79'+pack('<HBHIIB',s,max(2,min(100,med+d+rg.randint(-3,3))),rg.choice([0,139,142,200,179,183,187]),0,0,0)+b'\x02')
            for z in range(4):SC(j,b'\x7b'+pack('<BBH',i,z,rg.choice([rg.randint(1,354),rg.randint(1,354),57,85,53,89,58]))+b'\x02')
        for i in range(n):           # qualcuno arriva malconcio o svenuto
            if n>1 and i and rg.random()<.25:L.w16(PP+100*i+0x56,rg.choice([0,1]))
            elif rg.random()<.2:L.w32(PP+100*i+0x50,rg.choice([8,16,64,3]))
    r.passo(n=20)
def tasti(j,k):
    L=r.e[j].L;c=cb(j)
    if c==0x81afcb8:
        if (k//126)%5==4:return 2 if (k//18)%2 else 0
        f=(k//18)%7;q=[i for i in range(6) if L.r16(PP+100*i+0x56)] or [0]
        if f==1:L.w8(0x203cec8+9,q[(k//126+j)%len(q)])
        return {0:2,2:0,3:A,5:A,6:A}.get(f,0) if f else 2
    if inbat(r.e[j]):
        for b in range(4):
            L.w8(0x20244ac+b,rg.choices((0,1,2,3),(90,3,8,float(G('FUGA',1))))[0])
            if rg.random()<.5:L.w8(0x20244b0+b,rg.randrange(4))
        return rg.choice([A]*9+[D_,L_,2,8])
    if c==OW_:return (A if rg.random()>=float(G('PB',0)) else 2) if b8(j,CTL) else 0
    return rg.choice([A,A,A,2,8,D_])
def uguali():           # le due copie devono vedere le stesse squadre (specie, PS)
    f=lambda j:[(b8(j,a+100*i+0x54),r.e[j].L.r16(a+100*i+0x56)) for a in(PP,EP) for i in range(6)]
    return [f(j) for j in(0,1)]
esiti=[];nl=0;GELO={}
def una():
    global nl
    if rg.random()<.4:A_=rg.choice(DOP);B_=0;med=lv(A_)
    else:A_=rg.choice(SIN);q=[i for i in SIN if i!=A_ and abs(lv(i)-lv(A_))<6 and (i<0x2000)==(A_<0x2000)];B_=rg.choice(q);med=max(lv(A_),lv(B_))
    prepara(med);pianta(0,9,10,14);va(L_,2)
    for i in(A_,B_):
        for j in JJ:
            if i and i<0x2000:SC(j,b'\x62'+H(i)+b'\x02')
    d=[(sq(j),b8(j,PC),soldi(j)) for j in JJ];t0=r.t
    L=r.e[0].L;L.w8(0x30060a8,2 if B_ else 0);L.w16(0x2038bca,A_);L.w16(0x2038bcc,B_);r.script(0,b'\x69\x5d\x6b\x02')
    os.environ['RAFF']=G('RAF2',0);vis=set();k=fin=0;ks={};vv=None;ult=r.t;ev=rg.randint(200,4000) if EV else 0;div=0;turni=0;rot=0;esito={};viv=set(JJ);evf=0
    while 1:
        if k%18==0:ks={j:tasti(j,k) for j in viv if j<2 or not inbat(r.e[j])}
        r.passo(ks if k%18<3 else None);k+=1
        for j in(0,1):
            if nb(j):
                vis.add(j)
            if b8(j,OUT) and inbat(r.e[j]):esito[j]=b8(j,OUT)
        if ev and k==ev:
            evf=1;print('   evento',EV,'a',k,'in lotta',[nb(j) for j in JJ])
            if EV=='cade':
                r.on=False
                for q in JJ:r.e[q].L.w8(Z_+4,0)
            if EV in('esce0','esce1'):
                j=int(EV[4]);r.e[j].L.w8(Z_+4,0);r.q=[m for m in r.q if m[1]!=j]
                for q in JJ:
                    if q!=j:r.q.append((r.t+r.rit+3,q,j,bytes((4,0,j,11))))
        if EV=='gelo' and k%1500==900:r.rit=rg.choice((60,150,240))
        if EV=='gelo' and k%1500==1300:r.rit=int(G('RIT',6))
        ld=[lead(j) for j in JJ]
        if ld!=globals().get('LD_',ld):print('    capogruppo a',k,LD_,'->',ld,'tasti',{j:ks.get(j) for j in ks},'nb',[nb(j) for j in JJ],'cb',[hex(cb(j)) for j in JJ],'CTL',[b8(j,CTL) for j in JJ]);r.foto('capo %d'%k)
        globals()['LD_']=ld
        if k%10==0:
            v=[(r.e[j].L.r32(0x2024214),r.e[j].L.r32(0x2024068),r.e[j].L.r32(0x3005d04),cb(j),b8(j,0x203ced1),r.pos(j)) for j in viv]+uguali()
            if v!=vv:vv=v;ult=r.t
            elif r.t-ult>3500:
                for j in JJ:x=r.e[j].L;print('   fermo',j,[hex(z) if type(z)==int else z for z in v[j]] if j<len(v)-2 else '','ctrl',[hex(x.r32(0x3005d60+4*q)) for q in range(4)],'bufA',[x.r8(0x2023064+0x200*q) for q in range(4)],'sync',[x.r8(Z_+0x23b6+q) for q in range(20)])
                err('BLOCCO nb %s cb %s'%([nb(j) for j in JJ],[hex(cb(j)) for j in JJ]));return 0
            u=v[-2:]
            if all(nb(j) and inbat(r.e[j]) for j in(0,1)) and vis=={0,1} and all((x[1]&~0xff)==0 for x in v[:2]) and k>900 and u[0]!=u[1]:
                div+=1
                if div==60:turni+=1;print('   divergenza a',k,'\n    ',u[0],'\n    ',u[1]);r.foto('divergenza %d'%k)
            else:div=0
        if (vis or evf) and all(cb(j)==OW_ and not b8(j,CTL) and not nb(j) for j in JJ):
            fin+=1
            if fin>240:break
        else:fin=0
        if k%6000==0:print('    k',k,'PS',[y for x,y in uguali()[0]])
        if not vis and k>2500:err('mai partita');return 0
        if time.time()-T0>TM+25:print('  tempo scaduto a',k,'(non un blocco)',hex(A_),hex(B_),'PS',uguali()[0],'mosse',[[r.e[0].L.r16(BM+88*q+12+2*z) for z in range(4)] for q in range(4)]);r.foto('tempo');return 0
    os.environ['RAFF']='0';nl+=1;v=b8(0,OUT);o=esito.get(0,0);vinto=F(0,A_) if A_<0x2000 else None
    nome='%s/%s'%(hex(A_),hex(B_))
    e=[(sq(j),b8(j,PC),soldi(j)) for j in JJ];pos=[r.pos(j) for j in JJ];dg=[]
    vv_=o&0x7f==1 and not evf or (vinto==1)
    for j in(0,1):
        a,b=d[j],e[j]
        if a[1]!=b[1] or [x[:4] for x in a[0]]!=[x[:4] for x in b[0]]:err('%s squadra di %d cambiata'%(nome,j))
        for i in range(a[1]):
            p,q=a[0][i],b[0][i]
            if p[0x54]!=q[0x54]:err('%s livello %d.%d cambiato'%(nome,j,i))
            sano=(not vv_ and j==0 and not evf)
            if not sano and (p[0x50:0x54]!=q[0x50:0x54] or p[0x56:0x58]!=q[0x56:0x58]):err('%s PS/stato %d.%d %s -> %s'%(nome,j,i,p[0x50:0x58].hex(),q[0x50:0x58].hex()))
        dg.append(b[2]-a[2])
        L=r.e[j].L
        if L.r32(0x2022fec)&2:err('tipo di lotta rimasto a %d: %x'%(j,L.r32(0x2022fec)))
        if j and any(F(1,i) for i in(A_,B_) if 0<i<0x2000):err('segnalino anche al compagno')
    if vinto is not None and B_ and F(0,B_)!=vinto:err('segnalini dei due diversi')
    if vis=={0,1} and not evf:
        if len(esito)==2 and len({(z&0x7f) for z in esito.values()})>1:err('esiti diversi %s'%esito)
        if vinto is not None and bool(vinto)!=(o&0x7f==1):err('esito %x ma segnalino %s'%(o,vinto))
        if o==1 and (dg[0]<=0 or dg[1]<=0):err('niente soldi %s'%dg)
    if not EV and any(lead(j) for j in JJ[1:]):err('non segue piu %s'%[lead(j) for j in JJ])
    print(' ',nome,'liv',med,'pok',[x[1] for x in d],'esito',{q:hex(z) for q,z in esito.items()},'segno',vinto,'soldi',dg,'pos',pos,'fot',k,'div',turni);esiti.append(o)
    if evf and EV!='gelo':return 0
    # si cammina: la fila tiene?
    if pos[0][:2]==(0,9):
        for q in(R_,R_,L_,L_):r.passo({0:q},18)
        r.passo(n=120);p=[r.pos(j) for j in JJ]
        if any(p[j][:2]!=p[0][:2] or abs(p[j][2]-p[0][2])+abs(p[j][3]-p[0][3])>j+2 for j in JJ):err('fila rotta %s'%p)
    else:
        r.passo(n=200);p=[r.pos(j) for j in JJ]
        if any(q[:2]!=p[0][:2] for q in p):err('non raggiunge il capo %s'%p)
    return 1
T0=time.time()
while time.time()-T0<TM and not male:
    r.im=r.im[-3:]
    try:
        if not una():break
    except AssertionError as e:err('assert %s'%e)
r.foto('fine');r.salva('cop_%s%d.png'%(EV,SEME),2)
print('RIS','MALE' if male else 'bene','N',N,'EV',EV or '-','seme',SEME,'lotte',[hex(x) for x in esiti],male,'%.0fs'%(time.time()-T0))
