import os
src=open('/tmp/claude-0/s/068323857659/scratchpad/k/tn3.py').read().split("if TT in(")[0]
os.environ.setdefault('TT','doppio');SEME=int(os.environ.get('SEME','0'));random_=__import__('random')
N=int(os.environ.get('N','2'));JJ=range(N)
src=src.replace('for j in JJ:r.warp(j,0,9,10+2*j,12)','for j in JJ:r.warp(j,0,9,10+2*j if j<2 else 7+2*j,12 if j<2 else 14)').replace("r=Rete(2)","r=Rete(N,rom=os.environ.get('ROM','k/uni.gba'),rit=int(os.environ.get('RIT','6')))").replace("r.passo(n=300);r.collega()","squadre();r.passo(n=300);r.collega()")
SQ=[int(x) for x in os.environ.get('SQ','4,4').split(',')];LV=[int(x) for x in os.environ.get('LV','30,60').split(',')];VOCE=int(os.environ.get('V','1'))
PP=0x20244ec;PC=0x20244e9
rg=random_.Random(SEME);SPEC=list(range(1,255))+list(range(277,412));SQD=[]
def squadre():
    from struct import pack
    for j in JJ:
        L=r.e[j].L;r.passo(n=200)
        for i in range(0,600,4):L.w32(PP+i,0)
        L.w8(PC,0);sq=[(rg.choice(SPEC),rg.randint(*LV)) for _ in range(SQ[j])];SQD.append(sq)
        if os.environ.get('LVJ'):
            lo=[int(x) for x in os.environ['LVJ'].split(',')];sq=[(a,lo[j]) for a,_ in sq];SQD[-1]=sq
        for a in sq:runscript(r.e[j],b'\x79'+pack('<HBHIIB',a[0],a[1],0,0,0,0)+b'\x02');r.passo(n=6)
        if os.environ.get('RUG'):
            for i in range(len(sq)):runscript(r.e[j],b'\x7b'+pack('<BBH',i,0,int(os.environ['RUG']))+b'\x02');r.passo(n=6)
        print('squadra',j,L.r8(PC),sq)
exec(src)
sy_rs=0x0300307c
def stato(j):
    L=r.e[j].L;return (L.r32(0x2024214),L.r32(0x2024068),L.r32(0x3005d04),L.r8(0x20383fd),L.r32(0x20383f0),L.r32(0x30022c4))+tuple(L.r16(BM+0x58*q+0x28) for q in range(4))
def dett(j):
    L=r.e[j].L;print('  g',j,'cb2',hex(L.r32(0x30022c4)),'mf',hex(L.r32(0x3005d04)),'scr',hex(L.r32(0x2024214)),'exe',hex(L.r32(0x2024068)),'anim',L.r8(0x20383fd),'visT',L.r8(0x20383fe),'ctrl',[hex(L.r32(0x3005d60+4*q)) for q in range(4)],'battlers',L.r8(0x202406c),'tipo',hex(L.r32(0x2022fec)),'nb',L.r8(Z_+0x23b6),'mossa',L.r16(0x20241ea),'att',L.r8(0x202420b))
    for q in range(4):x=BM+0x58*q;print('     ',q,'specie',L.r16(x),'ps',L.r16(x+0x28),L.r16(x+0x2c),'mosse',[L.r16(x+12+2*i) for i in range(4)],'st2',hex(L.r32(x+0x50)))
    print('      squadra',[(L.r16(PP+100*i+0x56),L.r16(PP+100*i+0x58)) for i in range(6)],'assenti',hex(L.r8(0x2024210)))
if __name__=='__main__':
    parla(VOCE)
    for _ in range(40):
        if sum(r.e[j].L.r8(Z_+0x23b6)>0 for j in JJ)>=int(os.environ.get('NL',N)):break
        for j in range(1,N):premi(j,A,12)
    r.passo(n=60);JJ=[j for j in JJ if r.e[j].L.r8(Z_+0x23b6)] or JJ;NB=len(JJ)
    r.foto('via');print('in lotta',[r.e[j].L.r8(Z_+0x23b6) for j in JJ]);k=0;guid={};DB=[];HI=[];MUL=VOCE in(6,7);DBI=[];vis=set();vv=[None]*N;ult=0;ks={};fin=0;esito='tempo'
    MAXF=int(os.environ.get('MAXF','40000'))
    while k<MAXF and time.time()-T0<float(os.environ.get('TM','95')):
        if k%14==0:
            ks={}
            for j in JJ:
                L=r.e[j].L;pm=L.r32(0x30022c4)&~1==0x81afcb8
                ks[j]=rg.choice([A,A,A,D_,D_,16,16,32,2]) if pm else rg.choice([A]*8+[D_,U_,U_,L_,2])
            for j in JJ:
                L=r.e[j].L
                if L.r32(0x30022c4)&~1==0x81afcb8 and k-ult>500:
                    f=(k-ult-500)//14;mu=L.r32(0x2022fec)&0x40;CA=[i for i in ((0,2,3) if mu else range(6)) if L.r16(PP+100*i+0x56)] or [0];q=CA[(f//24)%len(CA)];fs=f%24;sl=L.r8(0x203ced1)     # scelta guidata: slot q, conferma, INVIA
                    if (f//24)%3==2:ks[j]=2
                    elif fs<5:ks[j]=2 if fs in(0,3) else 0
                    elif fs<16:ks[j]=0 if sl==q else rg.choice([D_,D_,16,U_,32])
                    else:ks[j]=A if fs in(16,19) else 0
                    guid[j]=guid.get(j,0)+1
                    if os.environ.get('DBG') and len(DB)<400:
                        if k%14==0:DB.append((k,'q',q,'fs',fs,'sl',sl,'ks',ks[j]))
                        if k%42==10 and len(DBI)<60:DBI.append(r.e[j].L.shot() if hasattr(r.e[j].L,'shot') else None)
        if os.environ.get('VINCI') and k%10==0:
            for j in JJ:
                L=r.e[j].L
                if inbat(r.e[j]):
                    for b in(1,3):
                        if L.r16(0x2024084+0x58*b+0x28)>1:L.w16(0x2024084+0x58*b+0x28,1)
            L=r.e[JJ[0]].L;z_=(L.r8(0x2024210),[L.r16(0x2024084+0x58*b) for b in(1,3)],[L.r16(0x2024744+100*i+0x56) for i in range(6)])
            if z_!=globals().get('_z'):_z=z_;print('  ',k,z_)
        r.passo(ks if k%14<3 else None);k+=1
        if MUL and k%6==0:
            ms=JJ[0];b=r.e[ms].L.r32(0x202449c)
            if r.e[ms].L.r8(Z_+0x23b6) and r.e[ms].L.r32(0x2022fec)&0x40 and b:
                rows=[];bad=0
                for bt in range(4):
                    x=[r.e[ms].L.r8(b+0x60+3*bt+i) for i in range(3)];o=[x[0]>>4,x[0]&15,x[1]>>4,x[1]&15,x[2]>>4,x[2]&15];rows.append(''.join(map(str,o)))
                    if sorted(o)==list(range(6)):
                        if {o[0],o[2],o[3]}!=({0,1,2} if bt in(0,3) else {3,4,5}):bad=1
                ev=[(rows,'mcom',[r.e[ms].L.r8(0x2024332+i) for i in range(8)])]
                for j in JJ:
                    L=r.e[j].L;ev.append((j,'UI',L.r8(0x203f6b0),'F',L.r8(0x203f6b2),'men',L.r8(0x20244b8),'ord',[hex(L.r8(0x203cf00+i))[2:] for i in range(3)],'pi',[L.r16(0x202406e+2*i) for i in range(4)],'cb',hex(L.r32(0x30022c4))[-5:],'sel',L.r8(0x203cee9),'A',[[L.r8(0x2023064+0x200*q+i) for i in range(7)] for q in range(4) if (q+j)%2==0 or j==JJ[-1]],'B',[[L.r8(0x2023864+0x200*q+i) for i in range(5)] for q in range(4)],'scr',hex(L.r32(0x2024214))))
                if ev!=HI[-1:]and(not HI or ev!=HI[-1][1]):HI.append((k,ev));del HI[:-60]
                if bad:
                    print('ORDINE ROVINATO',k,rows)
                    for kk,e_ in HI:
                        print('@',kk);[print('   ',z) for z in e_]
                    esito='ORDINE';break
        for j in JJ:
            if inbat(r.e[j]):vis.add(j)
        if len(vis)==NB and all(r.e[j].L.r32(0x30022c4)&~1==OW for j in JJ):
            fin+=1
            if fin>5:esito='finita';break
        if k%10==0:
            v=[stato(j) for j in JJ]
            if v!=vv:vv=v;ult=k
            elif k-ult>2600:esito='BLOCCO';[r.e[j].L.e_save(('k/blk%d_%d.st'%(SEME,j)).encode()) for j in JJ];break
        if k%int(os.environ.get('OG','600'))==0 and len(r.im)<30:r.foto(str(k))
    print('SEME',SEME,'V',VOCE,'N',N,'in lotta',JJ,'SQ',SQ,'->',esito,'fotogrammi',k,'guidate',guid,'esiti',[r.e[j].L.r8(OUT) for j in JJ],'%.0fs'%(time.time()-T0))
    r.foto('fine')
    if esito!='finita':[dett(j) for j in JJ]
    r.im=r.im[:int(os.environ.get('PI','2'))]+r.im[-10:];r.salva('do_%d.png'%SEME,3 if N==2 else 2)
    if esito=='BLOCCO':
        for j in JJ:
            L=r.e[j].L;print('  G',j,'UI',L.r8(0x203f6b0),L.r8(0x203f6b1),'com',[L.r8(0x2024332+i) for i in range(8)],'bufA',[L.r8(0x2023064+0x200*q) for q in range(4)],'rs',[L.r8(sy_rs+i) for i in range(4)],'pend',L.r16(Z_+0x23b4),'cb2',hex(L.r32(0x30022c4)),'fade',hex(L.r8(0x2037fdb)),'code',L.r16(Z_+8),L.r16(Z_+10),L.r16(Z_+12),L.r16(Z_+14))
