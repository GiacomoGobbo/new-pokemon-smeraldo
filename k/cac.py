# caccia nell'erba: il capogruppo cammina, gli altri lo seguono in fila; incontri come offline
import os
os.environ['TT']='-';N=int(os.environ.get('N','2'));S_=os.environ.get('SMERALDO','.')
src=open(S_+'/k/tn3.py').read().replace('r=Rete(2)',"r=Rete(%d,rom=os.environ.get('ROM','k/uni.gba'),rit=int(os.environ.get('RIT','6')))"%N).replace("(r.st(0),r.st(1),r.pos(0),r.pos(1))","(0)")
src=src.replace("for j in(0,1):r.warp(j,0,9,10+2*j,12)","for j in range(N):r.warp(j,0,17,(18,20,21,22)[j],9)")
exec(src)
CTL=[int(l.split()[0],16) for l in open('sym/pokeemerald.sym') if l.endswith(' sLockFieldControls\n')][0];JJ=range(N);random.seed(int(os.environ.get('SEME','1')));GI=int(os.environ.get('GI','2'));TM=float(os.environ.get('TM','85'))
nb=lambda j:r.e[j].L.r8(Z_+0x23b6);lead=lambda j:r.e[j].L.r8(Z_+0x23ca);cb=lambda j:r.e[j].L.r32(0x30022c4)&~1
r.passo({0:R_},24);r.passo(n=20);premi(0,A,60);r.foto('menu')
for _ in range(3):premi(0,D_)
premi(0,A,120);r.foto('invito')
for _ in range(14):
    for j in JJ:premi(j,A,20)
    if all(lead(j)==0 for j in JJ[1:]):break
for _ in range(5):
    for j in JJ:premi(0,2,10) if j==0 else r.passo(n=14)
r.foto('accodati');print('capogruppo',[lead(j) for j in JJ])
fatte=0;k=0;fila=[];mosse=[(R_,18),(L_,18)];ultimo=time.time()
while fatte<GI and time.time()-T0<TM:
    # cammina finche' non arriva un incontro
    d=random.choice([L_,R_,U_,D_]);
    x,y=r.pos(0)[2:]
    if x<20:d=R_
    if x>24:d=L_
    if y<8:d=D_
    if y>9:d=U_
    r.passo({0:d},17);r.passo(n=1);p=[r.pos(j) for j in JJ];fila.append(p)
    L=r.e[0].L
    if L.r8(Z_+0x23b6-0+0x0) or cb(0)!=OW or r.e[0].L.r8(STA)==9:pass
    r.passo(n=2)
    if any(nb(j) or cb(j)!=OW for j in JJ):
        r.passo(n=200);fatte+=1;print('incontro',fatte,'dopo passi',len(fila),'pos',p,'in squadra',[nb(j) for j in JJ],'nemico',[(e.L.r16(BM+0x58+0),e.L.r8(BM+0x58+0x2a)) for e in r.e]);r.foto('incontro')
        q=0;fin=0;og=0
        while time.time()-T0<TM:
            ks={}
            for j in JJ:
                L=r.e[j].L
                if inbat(r.e[j]) and q%10==0:
                    BT=L.r32(0x2022fec)
                    if BT&4 or not BT&2:
                        for b in range(4):
                            if L.r16(BM+0x58*b+0x2c):L.w16(BM+0x58*b+12,57);L.w8(BM+0x58*b+0x24,20)
                        if q>900 or not BT&2:
                            for b in(1,3):
                                if L.r16(BM+0x58*b+0x28)>5:L.w16(BM+0x58*b+0x28,5)
                if q%24<3:ks[j]=A if cb(j)!=0x81afcb8 else (D_,A,A,A,2)[q//24%5]
                if cb(j)==OW and q%24<3:ks[j]=0 if j and not r.e[j].L.r8(CTL) else 2
            MO=os.environ.get('MODO','')
            for j in JJ:
                L=r.e[j].L;lk=L.r32(0x2022fec)&2
                if MO=='fuga' and lk and inbat(r.e[j]):[L.w8(0x20244ac+z,3) for z in range(4)]
                if MO=='palla' and not lk and nb(j)==0 and cb(j)!=OW:
                    L.w8(0x20244ac,1);L.w8(0x203ce58+5,1);[L.w16(0x203ce58+8+2*z,0) for z in range(5)]
            if MO=='cade' and q==1500:
                for j in JJ:r.e[j].L.w8(Z_+4,0)
                r.on=False
            if MO=='uno':                    # si stende un solo selvatico (BER), l'altro resta sano per un po'
                for j in JJ:
                    L=r.e[j].L
                    if inbat(r.e[j]) and L.r32(0x2022fec)&2:
                        for b in(0,2):L.w16(BM+0x58*b+12,33 if q<4500 else 57);L.w8(BM+0x58*b+0x24,20)
                        if os.environ.get('BER')=='3' and q<4500:      # Splash, e il secondo cade per il veleno a fine turno
                            for b in range(4):L.w16(BM+0x58*b+12,150)
                            if L.r16(BM+0x58*3+0x28):L.w32(BM+0x58*3+0x4c,8)
                        for b in(1,3):
                            z=b==int(os.environ.get('BER','1')) or q>4500
                            if q%10==0 and L.r16(BM+0x58*b+0x28):L.w16(BM+0x58*b+0x28,1 if z else L.r16(BM+0x58*b+0x2c))
            r.passo(ks);q+=1
            if MO=='uno' and r.e[0].L.r32(0x2022fec)&2:
                s_=r.e[0].L;bs=s_.r8(0x2024210);z_=(bs,[s_.r16(BM+0x58*b) for b in(1,3)],[s_.r16(0x2024744+100*i+0x56) for i in range(6)])
                if z_!=globals().get('_z'):_z=z_;print('   ',q,'assenti',bs,'specie',z_[1],'ps nemici',z_[2],'tipo',hex(s_.r32(0x2022fec)));r.foto('u%d'%q)
            if q%400==0 and og<14:r.foto(str(q));og+=1
            if all(cb(j)==OW and not r.e[j].L.r8(CTL) for j in JJ):
                fin+=1
                if fin>150:break
            else:fin=0
        r.foto('tornati');print('squadre',[e.L.r8(0x20244e9) for e in r.e],end=' ');print('  finita in',q,'esiti',[r.e[j].L.r8(OUT) for j in JJ],'pos',[r.pos(j) for j in JJ],'capogruppo',[lead(j) for j in JJ],'%.0fs'%(time.time()-T0))
print('ultimi passi',fila[-6:]);r.foto('fine')
for d in (L_,L_,R_,R_)*(not os.environ.get('GIRO')):r.passo({0:d},18)
r.passo(n=20);print('in fila',[r.pos(j) for j in JJ],'incontri',fatte);r.foto('fila');r.salva('cac_%d%s.png'%(N,os.environ.get('NO','')),4 if N==2 else 2)

def giro(t):
    for d in (L_,L_,R_,R_,L_,R_):
        r.passo({0:d},18)
        if any(cb(j)!=OW for j in JJ):print('  (incontro durante il giro)');break
    r.passo(n=60);print(t,[r.pos(j) for j in JJ],[lead(j) for j in JJ]);r.foto(t)
if os.environ.get('GIRO'):
    r.im=r.im[:4]
    r.warp(0,0,9,10,12);r.passo(n=500);giro('capogruppo cambia mappa')
    r.warp(1,0,16,8,9);r.passo(n=400);print('seguace altrove',r.pos(1));giro('seguace ritorna');r.salva('cac_g%d.png'%N,2)
