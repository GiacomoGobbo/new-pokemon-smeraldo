# ================= EPISODIO DEOXYS
import dlc_art as AR,textwrap,numpy as np
CERT,FRAM=348,267
F_MEW,F_CERT,F_BRIEF,F_ZENO,F_FATTO,F_EPI,F_STORIA=0x28b2,0x28b3,0x28b4,0x28b5,0x28b6,0x28b7,0x28c4
RIC=(0x28c0,0x28c1,0x28c2);SX=0x9b
def P(t,w=32):
    """impagina: due righe per finestra; le frasi lunghe scorrono"""
    o=[]
    for p in t.split('¶'):
        l=textwrap.wrap(p.strip(),w);s=l[0]
        for i,x in enumerate(l[1:]):s+=('\n' if i==0 else '|')+x
        o.append(s)
    return '¶'.join(o)
D_=lambda t:msg(P(t))
CH_=[op(0x6c),op(2)]
def se(f,s):return [op(0x2b,('h',f)),op(6,('b',1),('w',s))]
def dom(t,s):return [op(0x0f,('b',0),('w',T(P(t)))),op(9,('b',5)),op(0x21,('h',0x800d),('h',1)),op(6,('b',1),('w',s))]
def dare(i):return [op(0x1a,('h',0x8000),('h',i)),op(0x1a,('h',0x8001),('h',1)),op(9,('b',0))]
SND=lambda n:op(0x2f,('h',n))
WAIT=lambda n:op(0x28,('h',n))
def oggetto(i,nome,desc,ic):
    b=bytearray(E.b(0x858000c+44*355,44));b[:14]=enc(nome).ljust(14,b'\0');b[14:16]=H(i);b[20:24]=W(T(desc))
    a=0x858000c+44*i;assert E.u8(a)==0xac;E.d[a&0x1ffffff:(a&0x1ffffff)+44]=b;a=0x8610fac+8*i;E.d[a&0x1ffffff:(a&0x1ffffff)+8]=E.b(0x8610fac+8*ic,8)
oggetto(CERT,'CERTIFICATO','Permette di volare\nsul razzo del CENTRO\nSPAZIALE.',265)
oggetto(FRAM,'FRAMMENTO','Un pezzo del cuore\ndi DEOXYS. Batte\npiano, senza sosta.',280)
pw(0x859dee8+8*SX+4,T('METEORITE'))
# ---------- filmati
def imm(t):a,b,c=t;return W(add(a),len(a),add(b),len(b),add(c))
def tit(t):a,b=AR.pack4(t);return W(add(a),len(a),add(b),len(b),0)
IM=add(b''.join(imm(AR.pack8(x)) for x in(AR.pad(AR.rampa(),256,256),AR.cielo(),AR.stelle(),AR.stelle(True))))
TI=add(tit(AR.testo([('EPISODIO',18,48),('DEOXYS',34,66)]))+tit(AR.testo([('FINE',34,58)])))
ot,opl,RZ,RZP=AR.sprites();sy_=dict(img=IM,tit=TI,ot=add(ot),op=add(opl))
al(16);bs=kb.cur
subprocess.check_call(['arm-none-eabi-gcc','-mthumb','-mcpu=arm7tdmi','-O2','-ffreestanding','-fno-builtin','-nostdlib','-Wl,-Ttext=%#x'%bs,'-Wl,-e,f_lancio','-Wl,--no-warn-rwx-segments']+['-Wl,--defsym=%s=%#x'%t for t in sy_.items()]+['dlc.c','-o','dlc.elf',subprocess.check_output(['arm-none-eabi-gcc','-mthumb','-mcpu=arm7tdmi','-print-libgcc-file-name'],text=True).strip()])
subprocess.check_call(['arm-none-eabi-objcopy','-O','binary','-j','.text','-j','.rodata','dlc.elf','dlc.bin']);assert add(open('dlc.bin','rb').read())==bs
SYD={l.split()[2]:int(l.split()[0],16) for l in subprocess.check_output(['arm-none-eabi-nm','dlc.elf'],text=True).splitlines() if len(l.split())==3}
def film(n,mus,extra,g,m,x,y):return [op(0x97,('b',1)),op(0x33,('h',mus),('b',0)),WAIT(12),op(0x23,('w',SYD[n]|1))]+extra+[op(0x39,('b',g),('b',m),('b',255),('h',x),('h',y)),op(0x27)]+CH_
# ---------- mappe
def mappa(cells,pal,razzo,comp):
    im=AR.draw(cells)+1;h,w=len(cells),len(cells[0]);tl={b'\0'*32:0};L=[b'\0'*32];MT={};ML=[];AT=[];bl=[]
    def tile(t,p):
        for f in range(4):
            q=t[::-1] if f&2 else t;q=q[:,::-1] if f&1 else q;b=AR.tiles4(q)
            if b in tl:return tl[b]|(f<<10)|p<<12
        b=AR.tiles4(t);tl[b]=len(L);L.append(b);return tl[b]|p<<12
    for y in range(h):
        for x in range(w):
            g=im[16*y:16*y+16,16*x:16*x+16];q=[tile(g[a:a+8,b:b+8],0) for a in(0,8) for b in(0,8)];r=[0]*4;ly=1;c=cells[y][x];co=0 if c=='#' else 1
            if razzo and razzo[0]<=x<razzo[0]+2 and razzo[1]<=y<razzo[1]+6:
                dx,dy=x-razzo[0],y-razzo[1];g=RZ2[16*dy:16*dy+16,16*dx:16*dx+16];r=[tile(g[a:a+8,b:b+8],1) for a in(0,8) for b in(0,8)];ly=0 if dy<4 else 1;co=co if dy<4 else 1
            k=(tuple(q+r),ly,comp if co==0 else 0)
            if k not in MT:MT[k]=len(ML);ML.append(H(*k[0]));AT.append(k[2]|ly<<12)
            bl.append(MT[k]|co<<10|(3 if c!='.' else 0)<<12)
    print('mappa',w,h,'tessere',len(L),'blocchi',len(ML));assert len(L)<=1024 and len(ML)<=1024
    t=b''.join(L).ljust(1024*32,b'\0');m=b''.join(ML).ljust(1024*16,b'\0');AT+=[0]*(1024-len(AT));pl=AR.pal16(pal)+AR.pal16([tuple(x) for x in RZP]);pl=pl.ljust(512,b'\0')
    p=add(bytes(4)+W(add(t[:512*32]),add(pl),add(m[:512*16]),add(H(*AT[:512])),0));s=add(bytes([0,1,0,0])+W(add(t[512*32:]),add(pl),add(m[512*16:]),add(H(*AT[512:])),0))
    bo=add(H(*[bl[0]&0x3ff|0x400,bl[1]&0x3ff|0x400,bl[w]&0x3ff|0x400,bl[w+1]&0x3ff|0x400]));la=add(W(w,h,bo,add(H(*bl)),p,s));lays.append(la);return la,441+len(lays)
RZ2=np.zeros((96,32),int);RZ2[8:]=RZ[:88]
RX,RY=14,19;L1=mappa(AR.SUP,AR.PALR,(RX,RY),8);L2=mappa(AR.NUC,AR.PALN,None,0)
G7=77
# ---------- scritte e avvenimenti sul meteorite
RT=['Appoggi la mano sul cristallo. Una voce ti attraversa la mente...¶Buio. Freddo. Non avevo occhi, né nome.¶Dormivo dentro una pietra che non aveva casa. Ho dormito per milioni di anni.¶È il primo ricordo di DEOXYS.',
 'Il cristallo batte sotto le tue dita...¶Una luce! Mi ha colpito come un grido. Ogni parte di me si è spezzata e si è riscritta.¶Allora ho aperto gli occhi. Le stelle erano bellissime, ma nessuna mi rispondeva.¶È il secondo ricordo di DEOXYS.',
 'Il cristallo trema, come se avesse paura...¶Un mondo azzurro. Un ragazzo con gli occhi pieni di meraviglia. Era ORFEO!¶Volevo imparare a parlare. Ma gli altri gridavano, e un drago verde è sceso dal cielo.¶Sono fuggito. Da allora cerco quegli occhi.¶È il terzo ricordo di DEOXYS.']
tuttiR=[op(5,('w',raw(CH_)))]
def ric(i):
    fine_=raw([SND(140)]+D_('Tutti i cristalli brillano insieme! Il cratere a nord pulsa di luce.')+CH_)
    dopo_=[]
    a=raw([op(5,('w',fine_))])
    for j in range(3):
        if j!=i:a=raw([op(0x2b,('h',RIC[j])),op(6,('b',1),('w',a)),*CH_])
    n=raw([op(0x69),*se(RIC[i],raw(D_(RT[i])+CH_)),SND(195)]+D_(RT[i])+[op(0x29,('h',RIC[i])),op(5,('w',a))])
    return n
cr=[(8,5),(18,5),(18,19)]
def bg(x,y,s):return H(x,y)+bytes([0,0,0,0])+W(s)
giu=raw([op(0x69)]+dom('Il cratere pulsa come un cuore. Vuoi scendere nel nucleo?',raw([op(0x68),SND(43),op(0x39,('b',G7),('b',1),('b',255),('h',11),('h',23)),op(0x27)]+CH_))+CH_)
chiuso=raw([op(0x69)]+D_('Una barriera di luce chiude il cratere.¶Sul bordo brillano tre segni... Come i cristalli sparsi sul meteorite!')+CH_)
for f in RIC:pass
crat=raw([op(0x69),op(0x2b,('h',F_FATTO)),op(6,('b',1),('w',raw([op(0x69)]+D_('Il cratere è spento e freddo. Non c\'è più nessuno, laggiù.')+CH_)))]+[q for f in RIC for q in(op(0x2b,('h',f)),op(6,('b',0),('w',chiuso)))]+[op(5,('w',giu))])
casa=raw(film('f_ritorno',455,[op(0x29,('h',F_EPI))],14,9,9,6))
via=raw([op(0x68),op(0x39,('b',14),('b',9),('b',255),('h',9),('h',6)),op(0x27)]+CH_)
razzoS=raw([op(0x69),op(0x2b,('h',F_FATTO)),op(6,('b',1),('w',raw(D_('Il meteorite sta per spaccarsi! Presto, a bordo!')+[op(5,('w',casa))])))]+dom('Il razzo è pronto. Vuoi tornare sulla Terra?',via)+CH_)
bgs=b''.join(bg(x,y,ric(i)) for i,(x,y) in enumerate(cr))+b''.join(bg(x,y,crat) for x in(12,13) for y in(4,5))+b''.join(bg(x,y,razzoS) for x in(RX,RX+1) for y in(RY+4,RY+5))
ev1=add(bytes([0,0,0,11])+W(0,0,0,add(bgs)))
# scossa mentre il meteorite cede
tr1=raw([op(0x2b,('h',F_FATTO)),op(6,('b',1),('w',raw([SND(234),op(2)]))),op(2)])
ms1=add(b'\x05'+W(tr1)+b'\0',1)
TF1,TF2=0x11,0x12                                 # flag temporanei: triangolo, Deoxys
su=raw([op(0x69),op(0x68),SND(43),op(0x39,('b',G7),('b',0),('b',255),('h',12),('h',6)),op(0x27),op(0x6b),op(2)])
def tre(n):return [q for _ in range(n) for q in(SND(140),WAIT(22))]
preso=raw([op(0x29,('h',F_FATTO)),op(0x53,('h',2))]+D_('Nella tua mente, una voce che non trema più:¶Casa.¶...¶Il nucleo si spegne! Il meteorite comincia a cedere: corri al razzo!')+[SND(234)]+CH_)
fug=raw([op(0x53,('h',2))]+D_('DEOXYS si è dissolto nella luce...¶Il suo cuore batte ancora: se esci e ritorni, forse ti darà un\'altra possibilità.')+CH_)
trg=raw([op(0x69),op(0x5a)]+D_('Un triangolo nero galleggia nel silenzio. Non riflette nessuna luce.¶Il FRAMMENTO batte forte nella tua BORSA. Il triangolo batte allo stesso ritmo!')+tre(3)+D_('Sei tornato? No... Non sei quel ragazzo. Eppure mi guardi come lui.¶Tutti hanno avuto paura di me. Se vuoi portarmi a casa, mostrami che tu non ne hai!')
 +[op(0x97,('b',3)),op(0x53,('h',1)),op(0x2a,('h',TF2)),op(0x55,('h',2)),op(0x97,('b',2)),op(0x30),op(0xa1,('h',410),('h',2)),WAIT(40),op(0xc5),op(0x16,('h',0x8004),('h',410)),op(0x16,('h',0x8005),('h',80)),op(0x16,('h',0x8006),('h',0)),op(0x25,('h',482)),op(0x29,('h',2241)),op(0x25,('h',314)),op(0x27),op(0x2a,('h',2241)),op(0x26,('h',0x800d),('h',183)),op(0x21,('h',0x800d),('h',7)),op(6,('b',1),('w',preso)),op(5,('w',fug))])
def oe(i,gx,x,y,s,f):return bytes([i,gx,0,0])+H(x,y)+bytes([3,8,0,0])+H(0,0)+W(s)+H(f,0)
ev2=add(bytes([2,0,4,0])+W(add(oe(1,233,11,5,trg,TF1)+oe(2,232,11,5,0,TF2)),0,add(b''.join(H(x,25)+bytes([0,0])+H(0x400f,0,0)+W(su) for x in range(10,14))),0))
ms2=add(b'\x03'+W(raw([op(0x29,('h',TF2)),op(0x2b,('h',F_FATTO)),op(6,('b',1),('w',raw([op(0x29,('h',TF1)),op(2)]))),op(2)]))+b'\0',1)
def testata(l,e_,m_,mus):return add(W(l[0],e_,m_,0)+H(mus,l[1])+bytes([SX,0,0,4,0,0,0,0]))
DLCH=[testata(L1,ev1,ms1,438),testata(L2,ev2,ms2,386)]
SELV=[(348,72),(349,72),(36,70),(348,74),(349,74),(121,71),(36,73),(399,70),(121,74),(82,72),(399,73),(376 if 0 else 82,74)]
DLCW=bytes([G7,0,0,0])+W(add(W(7)+W(add(b''.join(bytes([l,l+1])+H(s) for s,l in SELV)))),0,0,0)
# ---------- STELLA, comandante del razzo (Centro Spaziale)
parti=raw(D_('Allacciati la cintura. Tre, due, uno...')+film('f_lancio',442,[],G7,0,14,25)[0:])
riparti=dom('Il razzo segue il battito del FRAMMENTO. Sali a bordo?',parti)+D_('Quando te la senti, io sono qui.')+CH_
S_fine=raw(D_('Hai visto il cielo? Mille stelle cadenti, e nessuna ha fatto male a nessuno.¶Quando DEOXYS ha lasciato il nucleo, la roccia si è sciolta in luce.¶Il nonno ti aspetta su SETTIMISOLA. Raccontagli tutto!')+CH_)
S_cielo=raw(D_('Il nucleo si è spento! Vieni, guarda il cielo!')+[op(5,('w',casa))])
S_pronto=raw(D_('Il FRAMMENTO! Senti? Batte a tempo con il segnale dallo spazio.')+riparti)
S_brief2=raw(D_('Ci serve il FRAMMENTO. Lo custodisce ZENO, alle CASCATE METEORA. Fai presto!')+CH_)
S_brief=raw(D_('Un CERTIFICATO di volo! E questa firma... ORFEO! È mio nonno!¶Io sono STELLA, comandante di questo razzo. Allora la sua storia era vera...¶Guarda lo schermo: un meteorite punta dritto su HOENN. E non è roccia morta: pulsa come un cuore.¶Il razzo può raggiungerlo, ma tra i detriti gli strumenti impazziscono.¶Ci serve una bussola che batta allo stesso ritmo: il pezzo di cristallo caduto cinquant\'anni fa.¶Lo custodisce ZENO, un DRACONIDE, dentro le CASCATE METEORA. Portami quel FRAMMENTO!')+[op(0x29,('h',F_BRIEF))]+CH_)
S_no=raw(D_('Questo razzo è pronto a partire, ma sale a bordo solo chi ha un CERTIFICATO di volo.¶Ne esiste uno solo, e lo ha mio nonno. Vive molto lontano da qui...')+CH_)
STELLA=raw([op(0x6a),op(0x5a),*se(F_EPI,S_fine),*se(F_FATTO,S_cielo),*se(F_ZENO,S_pronto),*se(F_BRIEF,S_brief2),op(0x47,('h',CERT),('h',1)),op(0x21,('h',0x800d),('h',1)),op(6,('b',1),('w',S_brief)),op(5,('w',S_no))])
# ---------- ZENO, custode del frammento (Cascate Meteora)
Z_f=raw(D_('Stanotte i draghi guardano il cielo senza ringhiare. È la prima volta.')+CH_)
Z_d=raw(D_('Porta il FRAMMENTO a STELLA, al CENTRO SPAZIALE. E restituiscilo a chi lo ha perduto.')+CH_)
Z_v=raw([op(0x6a)]+D_('I miei draghi si inchinano. Allora ascolta.¶Quella notte mio padre era qui. Vide RAYQUAZA lottare con DEOXYS fino all\'alba.¶Un colpo spezzò il cristallo che DEOXYS ha nel petto. Un pezzo cadde in queste cascate.¶Lo custodiamo da cinquant\'anni. Non per tenerlo: per restituirlo.')+dare(FRAM)+[op(0x29,('h',F_ZENO))]+D_('È un pezzo del suo cuore. Portalo a STELLA!')+CH_)
Z_l=raw([op(0x5c,('b',1),('h',TR+744),('h',0),('w',T(P('Cerchi il FRAMMENTO? Ha già attirato troppi ladri.¶Se i miei draghi ti riconosceranno, sarà tuo. In guardia!'))),('w',T(P('I draghi hanno scelto...'))),('w',Z_v)),op(5,('w',Z_v))])
ZENO=raw([op(0x6a),op(0x5a),*se(F_EPI,Z_f),*se(F_ZENO,Z_d),*se(F_BRIEF,Z_l)]+D_('Io sono ZENO. La mia famiglia custodisce qui qualcosa caduto dal cielo.¶Non chiedermi altro, viandante.')+CH_)
DLCN=[((14,9),oe(0,47,9,5,STELLA,0)),((24,0),oe(0,66,13,21,ZENO,0))]
# ---------- indizio nel BOSCO PETALO: una pagina strappata dal diario di Orfeo
CH[0xb1]='“';CH[0xb2]='”'
FO=['................','................','................','...77777777.....','...7eeeeeee77...','..7ee666e6ee7...','..7eeeeeeeee7...','..7e66e666ee57..','..7eeeeeeeee57..','.7ee666e66ee7...','.7eeeeeeeeee7...','.7ee6e666ee57...','.7eeeeee5e57....','..77e57e7577....','....77.7.7......','................']
im_=add(AR.tiles4(np.array([[0 if c=='.' else int(c,16) for c in q] for q in FO])));g_=bytearray(E.b(E.u32(0x8502364+4*59),36));g_[28:32]=W(add(W(im_,128)))
pw(0x8502364+4*76,add(bytes(g_)))              # 76: pupazzo mai usato nel gioco
FOGLIO=raw([op(0x69)]+D_('È un foglio strappato, ingiallito dal tempo. Si legge ancora qualcosa...¶“La pietra caduta dal cielo batteva come un cuore.¶Dentro c\'era qualcuno. Ha cambiato forma davanti ai miei occhi, quattro volte.¶Non era di questo mondo. Eppure ci guardava, e aveva paura come noi.¶Gli ho dato un nome: DEO...”¶Il foglio è strappato proprio qui.')+[op(0x6b),op(2)])
DLCN.append(((24,11),oe(0,76,18,33,FOGLIO,0)))
# ---------- ORFEO racconta le origini di Deoxys
STORIA='Prima dei POKéMON, prima di HOENN e di KANTO, una roccia vagava nel buio tra le stelle.¶Dentro la roccia dormiva un virus. Un seme senza un mondo in cui nascere.¶Viaggiò per milioni di anni. Poi un raggio di luce lo colpì.¶Il virus tremò, cambiò... e aprì gli occhi. Era nato DEOXYS.¶Al posto del cuore aveva un cristallo che batte.¶Cinquant\'anni fa la sua roccia sfiorò il nostro mondo, e lui scese alle CASCATE METEORA.¶Io ero lì. Ero giovane, ed ero già CAMPIONE.¶Non attaccava. Ci guardava. Voleva solo capire chi fossimo.¶Quando lo ferimmo, diventò lama. Quando ebbe paura, diventò scudo. Quando volle fuggire, diventò vento.¶Quattro forme, e in tutte la stessa domanda: chi sono io?¶Ma il cielo ha un guardiano. RAYQUAZA scese dalle nuvole e lo credette un nemico.¶Lottarono fino all\'alba. Poi DEOXYS, ferito, tornò nel buio.¶Io avevo la squadra più forte del mondo, e non mossi un dito. È la sola lotta che ho perso davvero.¶Scrissi tutto nel mio diario, ma il vento mi rubò una pagina in un bosco di HOENN.'
OGGI='Ora quella roccia sta tornando. Cade verso HOENN, e lui è ancora là dentro.¶Non vuole distruggerci: cerca l\'unico posto in cui qualcuno lo ha guardato senza paura.¶Ma se la roccia cade, sarà la fine per tutti.'
MEWT='Che lotta! Nessuno mi aveva mai battuto con questa squadra.¶Guarda: MEWTWO non ti toglie gli occhi di dosso. Con me non lo ha mai fatto.¶Un POKéMON come lui non si cattura e non si regala: sceglie. E ha riconosciuto il tuo valore.¶Vuole venire con te. Io non posso che lasciarlo andare.'
LEGA='Ora capisci MEWTWO? Lui sente quella voce ogni notte.¶Uno è nato da un raggio di luce, l\'altro in un laboratorio. Nessuno dei due ha chiesto di nascere.¶Io sono troppo vecchio per le stelle. Va\' tu, e porta MEWTWO da suo fratello.'
CERTT='Prendi anche questo. Lo ebbi da CAMPIONE, e non ho mai avuto il coraggio di usarlo.'
DOVE='Con il CERTIFICATO puoi salire sul razzo del CENTRO SPAZIALE, a VERDEAZZUPOLI.¶Lì comanda mia nipote STELLA. Dille che ti manda ORFEO.'
fin=raw(D_('Ho visto le stelle cadenti dalla finestra. Allora ce l\'hai fatta.¶Io avevo la squadra più forte del mondo e lo lasciai solo. Tu gli hai teso la mano.¶Ora il tuo POKéDEX ha la pagina che mancava, e DEOXYS ha una risposta alla sua domanda.¶Non è un\'arma, non è un mostro. È uno di voi. Abbine cura, CAMPIONE.')+CH_)
SI_=(D_('Ci sono tutti! Il tuo POKéDEX di KANTO e di JOHTO è completo!¶Eppure, in realtà, c\'è ancora un POKéMON che ti manca: DEOXYS!¶Allora sei tu la persona che aspetto da cinquant\'anni.¶Siediti. Ti racconto da dove viene.'))
ancora=raw(D_(STORIA)+D_(DOVE)+CH_)
o_dopo=raw(D_(DOVE)+dom('Vuoi risentire la storia di DEOXYS?',ancora)+D_('Buon viaggio, CAMPIONE.')+CH_)
o_cert=raw(D_(LEGA)+D_(CERTT)+dare(CERT)+[op(0x29,('h',F_CERT))]+D_(DOVE)+CH_)
o_uno=raw(D_(STORIA)+D_(OGGI)+[op(0x29,('h',F_STORIA)),op(5,('w',o_cert))])
si=raw(SI_+[op(0x29,('h',DLC)),op(5,('w',o_uno))])
mostra=raw([SND(SONG.get(5,5))]+msg('$0 mostra il POKéDEX\na ORFEO!')+D_('Vediamo, vediamo...')+[WAIT(40),op(0x23,('w',CONTA|1)),op(0x21,('h',0x8004),('h',0)),op(6,('b',1),('w',si)),op(5,('w',manca))])
domanda=raw(D_('C\'è una storia che racconto solo a chi conosce davvero i POKéMON.')+[op(0x0f,('b',0),('w',T('Hai completato il POKéDEX\ndi KANTO e quello di JOHTO?'))),op(9,('b',5)),op(0x21,('h',0x800d),('h',1)),op(6,('b',1),('w',mostra)),op(5,('w',no))])
avanti=raw([*se(F_EPI,fin),*se(F_CERT,o_dopo),op(5,('w',domanda))])
o_pieno=raw(D_('Ma non hai posto per MEWTWO, né in squadra né nei BOX! Libera un posto e torna da me.')+[op(5,('w',avanti))])
mosse=raw([op(0x7b,('b',255),('b',i),('h',m)) for i,m in enumerate((94,58,85,105))]+[op(3)])
o_mew=raw(D_(MEWT)+[op(0x79,('h',150),('b',100),('h',0),('w',0),('w',0),('b',0)),op(0x21,('h',0x800d),('h',2)),op(6,('b',1),('w',o_pieno)),op(0x21,('h',0x800d),('h',0)),op(7,('b',1),('w',mosse)),op(0x29,('h',F_MEW)),op(0x0f,('b',0),('w',T('MEWTWO si è unito a te!'))),op(0x31,('h',370)),op(0x32),op(9,('b',4)),op(5,('w',avanti))])
parla=raw([op(0x6a),op(0x5a),*se(F_MEW,avanti),op(5,('w',o_mew))])
EXC=raw([op(0x5c,('b',1),('h',TR+743),('h',0),('w',T('Dunque hai la chiave...\nHai vinto due LEGHE!¶Io sono ORFEO. Un tempo ero\nCAMPIONE in molte regioni.¶Mostrami quanto vali contro la\nsquadra più forte di tutte!')),('w',T('Magnifico! Che forza!')),('w',parla)),op(5,('w',parla))])
EXTRA[31,5]=[oggE(1,21,3,3,EXC)]
import json;open('dlc.sym','w').write(json.dumps(dict(PARTI=parti,CASA=casa,STELLA=STELLA,ZENO=ZENO,ORFEO=EXC,TRG=trg)))
