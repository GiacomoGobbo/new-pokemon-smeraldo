# stanze del Settipelago: porte sigillate, botole, ghiaccio sottile, isole leggendarie
APRI={(3,56):0x2d6,(3,61):0x2e3}
ALTRA={(2,34):F.u32(0x8347c6c+4*(0x13f-1)),(31,0):F.u32(0x8347c6c+4*(0x108-1))}
def leg(sp,nm,fl,i):return raw([op(0x6a),op(0x5a),op(0xa1,('h',sp),('h',2)),op(0x0f,('b',0),('w',T('Il triangolo nero vibra...\nQualcosa sta arrivando!' if sp==410 else '%s ti osserva...'%nm))),op(9,('b',4)),op(0xc5),op(0xb6,('h',sp),('b',lv.LEG[sp]),('h',0)),op(0x29,('h',fm(fl))),op(0xb7),op(0x53,('h',i)),op(0x6c),op(2)])
def ogg(i,gx,x,y,s,fl=0,mv=8,z=3):return bytes([i,GM[gx],0,0])+H(x,y)+bytes([z,mv,0,0])+H(0,0)+W(s)+H(fm(fl) if fl else 0,0)
LEGG={(2,37):(250,'HO-OH',0x9c,145,9,10),(2,38):(249,'LUGIA',0x9b,144,10,15)}
EXTRA={k:[ogg(1,t[3],t[4],t[5],leg(t[0],t[1],t[2],1),t[2])] for k,t in LEGG.items()}
def gxt(n):
    for k,h in G.items():
        for o in ev(F,h)[0]:
            if F.u32(o+16) and has(F.u32(o+16),lambda q:q[1]==0x5c and F.u8(0x8237b6c+40*q[3][1]+3)==F.u8(0x8237b6c+40*n+3)):return F.u8(o+1)
def sfida(n,a,b,c):return raw([op(0x5c,('b',0),('h',TR+n),('h',0),('w',T(a)),('w',T(b))),op(0x0f,('b',0),('w',T(c))),op(9,('b',2)),op(2)])
for f,(n,gx) in enumerate(((723,None),(727,None),(724,None),(735,77),(736,79),(737,75),(738,74),(741,72))):
    EXTRA.setdefault((2,f+1),[]).append(ogg(20,gx or gxt(n) or 41,10,12,sfida(n,'Benvenuto al piano %d della\nTORRE ALLENATORI! In guardia!'%(f+1),'Che lotta magnifica!','Prosegui pure: la torre\nha otto piani.' if f<7 else 'Hai conquistato la cima\ndella TORRE ALLENATORI!')))
EXTRA[31,1]=[ogg(1,72,6,4,sfida(739,'Questa è la stanza delle sfide.\nMisuriamoci ancora una volta!','Sei davvero forte!','Torna quando vuoi: questa\nstanza è sempre aperta.'))]
FALL=[op(0x2f,('h',43)),op(0x28,('h',30))]
def trig(k):
    l=F.u32(G[k]);w,h_,_,mp,p,s=[F.u32(l+4*i) for i in range(6)];b=b'';n=0
    at=lambda i:F.u32(F.u32((p if i<640 else s)+20)+4*(i if i<640 else i-640))&0x1ff
    for t in ev(F,G[k])[1]:
        x,y=F.s16(t),F.s16(t+2)
        if 0<=x<w and 0<=y<h_ and at(F.u16(mp+2*(y*w+x))&1023)==0x66:
            sc=raw([op(0x69)]+FALL+[op(0x39,('b',KB(F.u8(t+7))),('b',F.u8(t+6)),('b',F.u8(t+5)),('h',0xffff),('h',0xffff)),op(0x27),op(0x6b),op(2)])
            b+=H(x,y)+bytes([0,0])+H(0x400f,0,0)+W(sc);n+=1
    if k==(1,111):
        c=[(i%w,i//w) for i in range(w*h_) if at(F.u16(mp+2*i)&1023)==0x26]
        for j,(x,y) in enumerate(c):
            v=0x4001+j;D_=op(0x25,('h',0x8e))
            a1=raw([op(0x69),op(0x16,('h',v),('h',1)),op(0xa2,('h',x),('h',y),('h',0x35a),('h',0)),D_,op(0x2f,('h',35)),op(0x6b),op(2)])
            a2=raw([op(0x69),op(0xa2,('h',x),('h',y),('h',0x35b),('h',0)),D_,op(0x2f,('h',37)),op(0x28,('h',20))]+FALL+[op(0x3c,('b',KB(1)),('b',112)),op(0x27),op(0x6b),op(2)])
            b+=H(x,y)+bytes([0,0])+H(v,0,0)+W(a1)+H(x,y)+bytes([0,0])+H(v,1,0)+W(a2);n+=2
    return (add(b) if n else 0),n

# ---------- ascensore della torre
PORTA={(2,f):2 for f in range(2,9)}
def wp(x,y,i,g,m):return H(x,y)+bytes([0,i,m,KB(g)])
def torre():
    l=[(2,10)]+[(2,f) for f in range(1,9)]+[(2,9)];ix={10:2,9:0}
    il=[op(0x69),op(0x0f,('b',0),('w',T('A quale piano vuoi andare?'))),op(0x66),op(0x71,('b',10 if 0 else 11),('b',0),('b',179),('b',2),('b',0)),op(0x68)]
    for i,(g,m) in enumerate(l):
        y=raw([op(0x3f,('b',KB(g)),('b',m),('b',ix.get(m,2)),('h',0xffff),('h',0xffff)),op(0x2f,('h',SONG.get(73,73))),op(0x28,('h',30)),op(0x0f,('b',0),('w',T('Destinazione: %s.\nEsci pure!'%PIANI[i]))),op(9,('b',4)),op(0x6b),op(2)])
        il+=[op(0x21,('h',0x800d),('h',i)),op(6,('b',1),('w',y))]
    return raw(il+[op(0x6b),op(2)])
# ---------- casa chiusa, chiave ed ex campione
KEY=347;APERTA=0x28b0;DLC=0x28b1;DONO=0x28b8
b=bytearray(E.b(0x858000c+44*355,44));b[:14]=enc('CHIAVE ANTICA').ljust(14,b'\0');b[14:16]=H(KEY);b[20:24]=W(T('Apre la casa chiusa\nsu SETTIMISOLA. Un dono\ndel CAMPIONE di KANTO.'.replace('\ndel','|del') if 0 else 'Apre la casa chiusa\nsu SETTIMISOLA.'))
E.d[0x58000c+44*KEY:0x58000c+44*KEY+44]=b;E.d[0x610fac+8*KEY:0x610fac+8*KEY+8]=E.b(0x8610fac+8*271,8)
ts=F.u32(F.u32(G[3,17])+20);assert not any(k[1]==ts for k in kb.TS if isinstance(k,tuple))
d_,p_,m_,a_=kb.tdata(ts);q=0x30c-640;n=0x396-640;m_=m_[:16*n]+m_[16*q:16*q+16]+m_[16*n+16:];a_=list(a_);a_[n]=a_[q]&0xf000;kb.TILE[ts]=(d_,p_,m_,a_)
def msg(t,std=4):return [op(0x0f,('b',0),('w',TV(t))),op(9,('b',std))]
def TV(t):
    o=b''
    for i,p in enumerate(t.split('$')):
        o+=(bytes([0xfd,1+int(p[0])])+enc(p[1:])[:-1]) if i else enc(p)[:-1]
    return add(o+b'\xff',1)
APRI_=[op(0xa2,('h',3),('h',3),('h',0x30c),('h',1))]
CASA=raw([op(0x2b,('h',APERTA)),op(6,('b',0),('w',raw([op(2)])))]+APRI_+[op(2)])
usa=raw(msg('Hai usato la CHIAVE ANTICA!\nLa porta si apre!')+[op(0x29,('h',APERTA))]+APRI_+[op(0x25,('h',0x8e)),op(0x2f,('h',SONG.get(8,8))),op(0x6b),op(2)])
aperta=raw([op(0x6b),op(2)])
porta=raw([op(0x69),op(0x2b,('h',APERTA)),op(6,('b',1),('w',aperta)),op(0x47,('h',KEY),('h',1)),op(0x21,('h',0x800d),('h',1)),op(6,('b',1),('w',usa))]+msg('La porta è chiusa a chiave.¶Un biglietto dice:\n"Solo chi vince due LEGHE'.replace('"','')+'\npotrà bussare".'.replace('"',''))+[op(0x6b),op(2)]) if 0 else raw([op(0x69),op(0x2b,('h',APERTA)),op(6,('b',1),('w',aperta)),op(0x47,('h',KEY),('h',1)),op(0x21,('h',0x800d),('h',1)),op(6,('b',1),('w',usa))]+msg('La porta è chiusa a chiave.¶C\'è un biglietto: entrerà solo\nchi ha vinto due LEGHE.')+[op(0x6b),op(2)])
EXW={(2,1):[wp(12,8,0,2,11)],(3,17):[wp(3,3,0,31,5)],(31,5):[wp(3,7,4,3,17)]}
EXB={(3,17):[H(3,3)+bytes([0,0,0,0])+W(porta)]}
# campione di Kanto: consegna la chiave (anche a chi lo aveva gia' battuto)
fine=raw([op(0x6c),op(2)])
dai=raw([op(0x47,('h',KEY),('h',1)),op(0x21,('h',0x800d),('h',1)),op(6,('b',1),('w',fine)),op(0x2b,('h',APERTA)),op(6,('b',1),('w',fine))]+msg('Hai vinto la LEGA di HOENN\ne quella di KANTO!¶Allora questa è per te.')+[op(0x1a,('h',0x8000),('h',KEY)),op(0x1a,('h',0x8001),('h',1)),op(9,('b',0))]+msg('Apre la casa chiusa\nsu SETTIMISOLA.¶Là vive un anziano che fu\nCAMPIONE in molte regioni.¶Nessuno lo ha mai battuto...')+[op(0x6c),op(2)])
dopo=raw([op(0x6a)]+msg('Sei il nuovo CAMPIONE di KANTO!')+[op(5,('w',dai))])
CAMPIONE=raw([op(0x5c,('b',1),('h',TR+438),('h',0),('w',T('Così sei arrivato fin qui\nda HOENN! Io sono il CAMPIONE|di KANTO. Fatti sotto!')),('w',T('Incredibile! Hai vinto!')),('w',dopo)),op(5,('w',dopo))])
# ex campione
import subprocess
al(4);ca=kb.cur;subprocess.check_call(['arm-none-eabi-gcc','-mthumb','-mcpu=arm7tdmi','-O2','-ffreestanding','-nostdlib','-c','ex.c','-o','ex.o']);subprocess.check_call(['arm-none-eabi-objcopy','-O','binary','-j','.text','ex.o','ex.bin']);add(open('ex.bin','rb').read())
CONTA=asm(f"push {{lr}}; ldr r0,={SV(4)}; ldr r1,={SV(5)}; ldr r2,={ca|1}; bl z; pop {{r0}}; bx r0\n z: bx r2\n .ltorg")
si=raw(msg('Lo sapevo: il tuo POKéDEX di\nKANTO e JOHTO è completo!¶Eppure, in realtà, c\'è ancora\nun POKéMON che ti manca...¶DEOXYS!¶Da dove viene? Come trovarlo?¶È una storia lunga, e non è\nancora tempo di raccontarla.¶Continua nel prossimo DLC!')+[op(0x29,('h',DLC)),op(0x6c),op(2)])
manca=raw([op(0x83,('b',0),('h',0x8004)),op(0x7d,('b',1),('h',0x8005))]+msg('Mmh... Il tuo POKéDEX non\ndice così!¶Te ne mancano ancora $1.\nPer esempio $2.¶MEW e CELEBI non contano:\nsono soltanto leggende.')+[op(0x6c),op(2)])
no=raw(msg('Allora viaggia ancora!\nTorna quando li avrai tutti.')+[op(0x6c),op(2)])
chiede=raw([op(0x23,('w',CONTA|1)),op(0x21,('h',0x8004),('h',0)),op(6,('b',1),('w',si)),op(5,('w',manca))])
parla=raw([op(0x6a),op(0x5a)]+msg('Che lotta! Nessuno mi aveva\nmai battuto con questa squadra.¶Dimmi una cosa...')+[op(0x0f,('b',0),('w',T('Hai completato il POKéDEX\ndi KANTO e quello di JOHTO?'))),op(9,('b',5)),op(0x21,('h',0x800d),('h',1)),op(6,('b',1),('w',chiede)),op(5,('w',no))])
EXC=raw([op(0x5c,('b',1),('h',TR+743),('h',0),('w',T('Dunque hai la chiave...\nHai vinto due LEGHE!¶Io sono ORFEO. Un tempo ero\nCAMPIONE in molte regioni.¶Mostrami quanto vali contro la\nsquadra più forte di tutte!')),('w',T('Magnifico! Che forza!')),('w',parla)),op(5,('w',parla))])
def oggE(i,gx,x,y,s):return bytes([i,gx,0,0])+H(x,y)+bytes([3,8,0,0])+H(0,0)+W(s)+H(0,0)
EXTRA[31,5]=[oggE(1,21,3,3,EXC)]
exec(open('dlc.py').read())
# doni nel laboratorio di Oak: iniziali e fossili, uno per volta
nx=raw(msg('Li hai già ricevuti tutti!\nAbbine cura.')+[op(0x6c),op(2)])
pieno=raw(msg('Non hai più posto! Libera un\nposto e torna da me.')+[op(0x6c),op(2)])
for j,(sp,nome) in reversed(list(enumerate(((1,'BULBASAUR'),(4,'CHARMANDER'),(7,'SQUIRTLE'),(152,'CHIKORITA'),(155,'CYNDAQUIL'),(158,'TOTODILE'),(138,'OMANYTE'),(140,'KABUTO'))))):
    d1=raw([op(0x2b,('h',DONO+j)),op(6,('b',1),('w',nx)),op(0x79,('h',sp),('b',5),('h',0),('w',0),('w',0),('b',0)),op(0x21,('h',0x800d),('h',2)),op(6,('b',1),('w',pieno)),op(0x29,('h',DONO+j)),op(0x0f,('b',0),('w',T('Hai ricevuto %s!'%nome))),op(0x31,('h',370)),op(0x32),op(9,('b',4))]+msg('Parlami ancora: ne ho altri!' if j<7 else 'Era l\'ultimo. Buona fortuna!')+[op(0x6c),op(2)]);nx=d1
donoS=raw([op(0x6a),op(0x5a)]+msg('Il PROF. OAK vuole aiutare chi\ncompleta il POKéDEX.¶Ecco un POKéMON raro per te!')+[op(5,('w',nx))])
EXTRA[4,3]=[ogg(20,55,4,10,donoS)]
# ---------- Pokemon che prima non si potevano ottenere: (mappa, tipo, posto) -> specie, livello
RARI={}
for k,s in(((3,43),4),((3,44),4),((3,23),4),((3,24),4)):RARI[k,0,s]=(69,0)
for k,s in(((3,24),1),((3,41),1),((3,44),1),((1,72),0)):RARI[k,1,s]=(79,0)
RARI[(1,83),0,2]=(79,0);RARI[(1,87),1,4]=(80,0);RARI[(1,97),0,9]=(126,0)
for m in range(13,23):RARI[(2,m),0,9]=(200,0)
for m in(111,112):RARI[(1,m),0,9]=(215,0)
for m in(54,55,65):RARI[(3,m),1,3]=(226,0)
for s in(10,11):RARI[(1,95),0,s]=(243,75);RARI[(1,97),0,s]=(244,75);RARI[(1,113),0,s]=(245,75)
RARI[(1,95),0,8]=(239,25);RARI[(1,97),0,8]=(240,25)          # Elekid e Magby
RUSATI=set()
def rari(k,j,b):
    b=bytearray(b)
    for (q,t,s),(sp,l) in RARI.items():
        if q==k and t==j:
            b[4*s+2:4*s+4]=H(sp);RUSATI.add((q,t,s))
            if l:b[4*s]=b[4*s+1]=l
    return bytes(b)
# ---------- evoluzioni: niente scambi
def scambi():
    assert RUSATI==set(RARI),set(RARI)-RUSATI
    L={61:40,64:40,67:40,75:40,93:40,95:40,117:40,123:40,137:40}
    for s in range(1,412):
        for i in range(5):
            a=0x8324d1c+40*s+8*i;m,p,t=struct.unpack('<3H',E.b(a,6))
            if t and m in(5,6):
                if s==79:continue
                if s==373:ph(a,11 if t==374 else 12,35)
                else:ph(a,4,L[s])
    a=0x8324d1c+40*79;ph(a,11,37);ph(a+8,12,37)
    print('scambi rimasti',[s for s in range(1,412) for i in range(5) if E.u16(0x8324d1c+40*s+8*i) in(5,6)])
