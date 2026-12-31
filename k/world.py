CUT=0x8291391;SAILF=62
HID={0x2b,0x2c,0x33,0x92,0x35,0x36,0x37,0x3c,0x3d,0xa1,0x4f,0x5a,0xa3,0xa4,0x62,0x6b,0xa2,0x8c,0x6c,0x6d,0x6e,0x6f,0x75,0x74,0x7b,0x7c,0x7d,0x76,0x91,0x97,0x90,0x94,0x95,0x96,0x99,0x9d,0x9e,0x9f,0xa0,0xae,0x89,0x8e}|{0x2d,0x3e,0x5c,0x79,0x70,0x4e,0x51}
XO={((3,3),60),((3,3),41)}
UN={0x81b8785,0x81a6584,0x81a658a}
def has(s,pred):return s and any(pred(q) for l in walk(F,s).values() for q in l)
hs={k:F.u32(h+8) for k,h in G.items()}
def ms(k):
    s=hs[k];i=0;o={}
    if not F.p(s):return o
    while F.u8(s+5*i):o[F.u8(s+5*i)]=struct.unpack_from('<I',F.d,(s+5*i+1)&0x1ffffff)[0];i+=1
    return o
EMN=0x8271575;NURSES=[]
def nurse(i):return raw([op(0x16,('h',0x800b),('h',i)),op(4,('w',EMN)),op(0x66),op(0x6d),op(0x6c),op(2)])
# porti delle Settipelago
FERRY={}
for k,h in G.items():
    for o in ev(F,h)[0]:
        s=F.u32(o+16)
        if has(s,lambda q:q[1] in(0x6f,0x70,0x71) and q[3][2] in(44,45,46,53,54,55,56,57,58,59,60)) or has(s,lambda q:q[1]==0x25 and q[3][0]==0x174):FERRY.setdefault(k,(F.u8(o),F.s16(o+4),F.s16(o+6)))
print('porti',FERRY)
def col(k,x,y):
    l=F.u32(G[k]);w,h=F.u32(l),F.u32(l+4)
    return 3 if not(0<=x<w and 0<=y<h) else F.u16(F.u32(l+12)+2*(y*w+x))>>10&3
def spot(k,x,y,occ=()):
    for dx,dy in((0,-1),(0,1),(-1,0),(1,0),(0,2),(-2,0),(2,0)):
        if col(k,x+dx,y+dy)==0 and (x+dx,y+dy) not in occ:return x+dx,y+dy
VER=(3,5);VS=(25,29)
def sail(dst,x,y,flag=None):
    g,m=dst;il=[op(0x97,('b',1)),op(0x2f,('h',SONG.get(9,9))),op(0x28,('h',30))] # dissolvenza
    il=[op(0x68)]+([op(0x29,('h',flag))] if flag else [])+[op(0x39,('b',g),('b',m),('b',255),('h',x),('h',y)),op(0x27),op(0x6c),op(2)]
    return raw(il)
def ask(t,yes,no):return raw([op(0x6a),op(0x5a),op(0x0f,('b',0),('w',T(t))),op(9,('b',5)),op(0x21,('h',0x800d),('h',1)),op(6,('b',1),('w',yes)),op(5,('w',no))])
def ask2(t,yes,no):return raw([op(0x0f,('b',0),('w',T(t))),op(9,('b',5)),op(0x21,('h',0x800d),('h',1)),op(6,('b',1),('w',yes)),op(5,('w',no))])
bye0=raw([op(0x6c),op(2)])
bye=raw([op(0x0f,('b',0),('w',T('Torna quando vuoi salpare!'))),op(9,('b',4)),op(0x6c),op(2)])
SLA=(33,41);INIT=0x28f0-0x2000
isl=sorted([k for k in FERRY if k[0]>=31],key=lambda k:F.u8(G[k]+20))
print('isole',[(k,hex(F.u8(G[k]+20))) for k in isl])
FERRY[2,59]=(2,8,6);FERRY[2,58]=(2,8,6);isl+=[(2,59),(2,58)]          # Monte Cordone, Isola Materna
def dest(k):
    i,x,y=FERRY[k];occ={(F.s16(o+4),F.s16(o+6)) for o in ev(F,G[k])[0]};return spot(k,x,y,occ)
def isail(n):k=isl[n];x,y=dest(k);return sail((KB(k[0]),k[1]),x,y)
HOE=(35,41)                                   # posto di arrivo a Porto Selcepoli
FSCR={}
for n,k in enumerate(isl):
    back=ask2('Vuoi tornare ad ARANCIOPOLI?',sail((KB(3),5),VS[0],VS[1]+1),bye)
    nx=isail(0 if n+1>=len(isl)-1 else n+1);FSCR[k]=ask('Questa è la nave delle\nSETTIPELAGO!¶Andiamo al porto successivo?',nx,back)
VSC=ask('Ahoy! La mia nave collega\nKANTO e HOENN.¶Vuoi tornare a PORTO SELCEPOLI?',sail((0,1),*HOE),ask2('Allora ti porto alle\nSETTIPELAGO?',isail(0),bye)) if isl else 0
# preparazione di Kanto al primo viaggio (vedi initflags.json)
IFL=json.load(open('initflags.json')) if __import__('os').path.exists('initflags.json') else {'f':[],'v':{}}
initil=[op(0x29,('h',fm(f))) for f in IFL['f']]+[op(0x16,('h',vm(int(v))),('h',x)) for v,x in IFL['v'].items()]
go=raw(initil+[op(0x68)]+[op(0x39,('b',KB(3)),('b',5),('b',255),('h',VS[0]),('h',VS[1]+1)),op(0x27),op(0x6c),op(2)])
SSC=ask('Ahoy! La mia nave salpa per una\nregione lontana: KANTO!¶Laggiù i POKéMON sono molto\nforti: è una sfida da CAMPIONI!¶Vuoi salire a bordo?',go,bye)
# ascensori
into={}
for k,h in G.items():
    for i,w in enumerate(ev(F,h)[1]):into.setdefault((F.u8(w+7),F.u8(w+6)),[]).append((k,i,F.s16(w),F.s16(w+2)))
ELEV={k for k,h in G.items() if any(F.u8(w+7)==127 for w in ev(F,h)[1])}
print('ascensori',{k:[(a,i,struct.unpack_from('<b',F.d,(G[a]+0x1a)&0x1ffffff)[0]) for a,i,_,_ in into.get(k,[])] for k in ELEV})
def elevator(k):
    if k==(2,11):return torre()
    nx=raw([op(0x6b),op(2)]);l=sorted({a:(a,i) for a,i,_,_ in into[k]}.values(),key=lambda t:struct.unpack_from('<b',F.d,(G[t[0]]+0x1a)&0x1ffffff)[0],reverse=True)
    for a,i in l:
        n=struct.unpack_from('<b',F.d,(G[a]+0x1a)&0x1ffffff)[0];nm=('piano B%d'%-n) if n<0 else 'piano %d'%n if n<100 else 'TETTO'
        y=raw([op(0x3f,('b',KB(a[0])),('b',a[1]),('b',i),('h',0xffff),('h',0xffff)),op(0x0f,('b',0),('w',T('Destinazione: %s.'%nm))),op(9,('b',4)),op(0x6b),op(2)])
        nx=ask2('Vuoi andare al %s?'%nm,y,nx)
    return raw([op(0x69),op(5,('w',nx))])
exec(open('stanze.py').read())
groups=[];HDR={};nob=0;drop=[]
# servizi: a Kanto le routine di Rosso Fuoco non ci sono, si usano gli stessi personaggi di Hoenn (la Pensione e' in comune)
SERV={((8,4),1):0x8209565,((11,9),1):0x821e7dd,((33,1),1):0x8201008,((3,15),1):0x829284b,((35,0),1):0x8292944,((17,0),1):0x8292944}
# proprietario della Torre Allenatori: il premio non veniva mai preparato e il gioco si bloccava
_fine=raw([op(0x6c),op(2)])
_gia=raw(msg('La brezza carezzevole...\nTorna quando vuoi!')+[op(5,('w',_fine))])
_pieno=raw(msg('La tua BORSA è piena!\nTorna a prenderlo più tardi.')+[op(5,('w',_fine))])
PADRONE=raw([op(0x6a),op(0x5a),op(0x2b,('h',0x28c8)),op(6,('b',1),('w',_gia))]+msg('Sono il proprietario della\nTORRE ALLENATORI.¶Il tuo stile di lotta è perfetto\ncome il cielo quassù...¶Ecco, questo è per te.')+[op(0x1a,('h',0x8000),('h',197)),op(0x1a,('h',0x8001),('h',1)),op(9,('b',0)),op(0x21,('h',0x800d),('h',0)),op(6,('b',1),('w',_pieno)),op(0x29,('h',0x28c8)),op(5,('w',_gia))])
for f_ in range(2,10):SERV[(2,f_),1]=PADRONE
# l'uomo delle medaglie: l'elenco non esiste e il discorso ripartiva all'infinito
SERV[(7,0),1]=raw([op(0x6a),op(0x5a)]+[q for t in (0x819070f,0x81907de,0x8190840,0x81908d9,0x819093c,0x81909d4,0x8190a35,0x8190ad4,0x8190b53,0x81907c0) for q in(op(0x0f,('b',0),('w',text(t))),op(9,('b',4)))]+[op(0x6c),op(2)])
for g,n in enumerate(GF):
    row=[]
    for m in range(n):
        k=(g,m);h=G[k];O,Wp,C,B=ev(F,h);ob=b'';cnt=0
        for o in O:
            gx=F.u8(o+1);fl=F.u16(o+20);s=F.u32(o+16);i=F.u8(o)
            if F.u8(o+2)==255:drop.append((k,i,'clone'));continue
            if g==0 or k in LEGG or k in((31,1),(2,56)) or fl in HID or gx>=152 or gx in(0,7) or s in UN or (k,gx) in XO:drop.append((k,i,hex(fl),gx));continue
            if fl==0x3f:fl=0
            if gx==96:ns=0x829146e
            elif gx==109 and fl in(0x54,0x80):ns=raw([op(0x6a),op(0x0f,('b',0),('w',T('Un enorme SNORLAX dorme e\nblocca la strada!¶Vuoi svegliarlo?'))),op(9,('b',5)),op(0x21,('h',0x800d),('h',0)),op(6,('b',1),('w',bye0)),op(0x68),op(0xa1,('h',143),('h',2)),op(0xc5),op(0xb6,('h',143),('b',60),('h',0)),op(0x29,('h',fm(fl))),op(0xb7),op(0x53,('h',i)),op(0x6c),op(2)])
            elif k==(3,12) and i==1:ns=raw([op(0x6a),op(0x5a),op(0x0f,('b',0),('w',T('Ciao, sono BILL!\nBenvenuto a PRIMISOLA!¶Il SETTIPELAGO è pieno di POKéMON\nche non si vedono altrove.¶La nave ti porta da un\'isola\nall\'altra: esplorale tutte!'))),op(9,('b',4)),op(0x6c),op(2)])
            elif gx==97:ns=0x829157e
            elif gx==95:ns=CUT
            elif FERRY.get(k,(0,))[0]==i and k in FSCR:ns=FSCR[k]
            elif has(s,lambda q:q[1]==0x25 and q[3][0]==0) and 3 in ms(k) and has(ms(k)[3],lambda q:q[1]==0x9f) and gx==64:ns=nurse(i);NURSES.append(k)
            elif k==(1,79) and i==1:ns=CAMPIONE
            elif (k,i) in SERV:ns=SERV[k,i]
            else:ns=script(s)
            f2=fl if fl==0 else fm(fl)
            b=bytearray(F.b(o,24));b[1]=GM[gx];b[2]=0;b[9]=2 if b[9]==0x50 else b[9]     # 0x50: "passeggia piano" a Kanto, "marcia sul posto" a Hoenn
            b[16:20]=W(ns);b[20:22]=H(f2);ob+=b;cnt+=1
        if k==VER:
            ob+=bytes([len(O)+1,49 if False else GM[SAILF],0,0])+H(VS[0],VS[1])+bytes([3,8,0,0])+H(0,0)+W(VSC)+H(0,0);cnt+=1
        for x_ in EXTRA.get(k,[]):ob+=x_;cnt+=1
        nob+=cnt;assert cnt<=64
        wb=b''
        for w in Wp:
            b=bytearray(F.b(w,8))
            if b[7]!=127:b[7]=KB(b[7]) if b[7]<43 else b[7]
            if k in PORTA and w==Wp[PORTA[k]]:b[0:4]=H(12,8)
            if k==(1,79) and b[5]==1:b[4]=0       # stanza del Campione: l'uscita aveva una quota diversa dal pavimento, non si tornava indietro
            wb+=b
        for q in EXW.get(k,[]):wb+=q
        bb=b'';nb=0
        for q in B:
            t=F.u8(q+5)
            if t<5:
                a=F.u32(q+8);bb+=F.b(q,8)+W(elevator(k) if k in ELEV and into.get(k) else script(a) if F.p(a) else 0);nb+=1
            elif t==7:
                v=F.u32(q+8);it=v&0xffff;f=0x3e8+(v>>16&0xff)
                if it:bb+=F.b(q,8)+H(it,fm(f)-0x1f4);nb+=1
        for q in EXB.get(k,[]):bb+=q;nb+=1
        tb,nt=trig(k)
        e=add(bytes([cnt,len(wb)//8,nt,nb])+W(add(ob) if cnt else 0,add(wb) if wb else 0,tb,add(bb) if nb else 0))
        sc=ms(k);tbs=b''
        if k==(3,17):assert 1 not in sc;tbs+=b'\x01'+W(CASA)
        if 1 in sc:tbs+=b'\x01'+W(raw([op(0x29,('h',fm(APRI[k]))),op(4,('w',script(sc[1]))),op(2)]) if k in APRI else script(sc[1]))
        if 3 in sc and has(sc[3],lambda q:q[1]==0x9f):
            r=[q[3][0] for l in walk(F,sc[3]).values() for q in l if q[1]==0x9f][0];tbs+=b'\x03'+W(raw([op(0x29,('h',0x2890+r-1))]+native_heal(r)+[op(4,('w',0x8271535)),op(2)]))+b'\x05'+W(raw([op(0x25,('h',0x1a4)),op(2)]))
        vi=[i for i,t in enumerate(heal) if t[:2]==k and i not in(11,12)]
        if vi and 3 not in sc:tbs+=b'\x03'+W(raw([op(0x29,('h',0x2890+vi[0])),op(2)]))
        elif vi:tbs+=b'\x03'+W(raw([op(0x29,('h',0x2890+vi[0])),op(2)]))
        c=F.u32(h+12);cn=0
        if c and F.u32(c):
            n_=F.u32(c);p=F.u32(c+4);cb=b''
            for i in range(n_):
                x=bytearray(F.b(p+12*i,12));x[8]=KB(x[8]);cb+=x
            cn=add(W(n_,add(cb)))
        la,lid=layout(ALTRA.get(k,F.u32(h)));mu=F.u16(h+16);fg=F.u8(h+0x19)
        bike=F.u8(h+0x18);flags=(bike&1)|(fg&1)<<1|(fg>>1&1)<<2|(1 if fg>>2 else 0)<<3
        hb=W(la,e,add(tbs+b'\0',1),cn)+H(SONG.get(mu,mu),lid)+F.b(h+20,4)+bytes([0,0,flags,F.u8(h+0x1b)])
        HDR[k]=add(hb);row.append(HDR[k])
    groups.append(add(W(*row)))
old=[E.u32(0x84832bc+4*i) for i in range(34)]
groups.append(add(W(*DLCH)));HDR[43,0],HDR[43,1]=DLCH
for k_,o_ in DLCN:                             # personaggi nuovi nelle mappe di Hoenn
    sh_=E.u32(old[k_[0]]+4*k_[1]);se_=E.u32(sh_+4);n_=E.u8(se_)
    pw(sh_+4,add(bytes([n_+1])+E.b(se_+1,3)+W(add(E.b(E.u32(se_+4),24*n_)+bytes([n_+1])+o_[1:]))+E.b(se_+8,12)))
# marinaio a Porto Selcepoli
sh=E.u32(old[0]+4);se=E.u32(sh+4);n=E.u8(se)
ob=E.b(E.u32(se+4),24*n)+bytes([n+1,49,0,0])+H(*SLA)+bytes([3,8,0,0])+H(0,0)+W(SSC)+H(0,0)
ne=add(bytes([n+1])+E.b(se+1,3)+W(add(ob))+E.b(se+8,12));pw(sh+4,ne)
repoint(0x84832bc,add(W(*old,*groups)),1)
repoint(0x847eb18,add(E.b(0x847eb18,441*4)+W(*lays)),2,st=4)
# Pokemon selvatici
wl=E.b(0x854fa8c,20*124)
assert E.u16(0x854fa8c+20*124)==0xffff,hex(E.u16(0x854fa8c+20*124))
wl=wl[:20*124];CN={0:12,1:5,2:5,3:10};info={}
seen=set()
for i in range(132):
    o=0x83c2cc0+20*i;g,m=F.u8(o),F.u8(o+1)
    if g==255:break
    if (g,m) in seen:continue
    seen.add((g,m));q=[]
    for j in range(4):
        a=F.u32(o+4+4*j)
        q.append(add(F.b(a,4)+W(add(rari((g,m),j,lv.wild(F.b(F.u32(a+4),4*CN[j])))))) if a else 0)
    wl+=bytes([KB(g),m,0,0])+W(*q)
wl+=DLCW
wl+=b'\xff\xff'+bytes(18);r=[x for x in E.refs(0x854fa8c) if x<0x81e0000];nw=add(wl)
for off in(0,2,4,8,12,16):
    for x in E.refs(0x854fa8c+off):
        if x<0x81e0000:pw(x,nw+off)
print('oggetti',nob,'tolti',len(drop),'infermiere',len(NURSES),'script',len(DONE),'layout',len(lays),'fine',hex(kb.cur),'%.1f MB'%((kb.cur-0x9000000)/1e6))
pickle.dump((HDR,DONE,drop,FERRY,isl,GM),open('w.pk','wb'))
exec(open('volo.py').read())
scambi()
exec(open('acqua.py').read());animazioni()
exec(open('mappe.py').read())
exec(open('net.py').read())
exec(open('regali.py').read())
exec(open('salva.py').read())
open(__import__('os').environ.get('OUT','uni.gba'),'wb').write(E.d)
d=json.load(open('dlc.sym'));d['VIAGGIO']=go;open('dlc.sym','w').write(json.dumps(d))
