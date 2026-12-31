# dove si trova ogni punto del gioco sulle mappe delle regioni (0 Hoenn, 1-4 Kanto e isole), in pixel della mappa 240x160.
# Serve ai puntini rossi degli allenatori da risfidare (PokéNav) e alla mappa online della pagina (mappe.json)
import io,base64
from PIL import Image
SECT=0x859dee8
SPEC={E.u16(0x859e590+4*i):E.u16(0x859e592+4*i) for i in range(23)};assert SPEC[0xce]==0x14 and SPEC[0x3d]==0x17 and len(SPEC)==23;print('sezioni speciali',len(SPEC))
MAPPA={(g,m):E.u32(old[g]+4*m) for g in range(34) for m in range(GE[g])};MAPPA.update({(g+34,m):h for (g,m),h in HDR.items()})
def reg_(c):
    if 0x58<=c<0xc5:return sr[c]
    x,y,w,h=E.b(SECT+8*c,4);return 0 if c<0xd5 and (x or y) else -1
def fuori(h):
    t=E.u8(h+0x17);c=SPEC.get(E.u8(h+20),E.u8(h+20));return t in(1,2,3,5,6) and reg_(c)>=0 and c or None
def punto(k,x=None,y=None):                  # (regione, x, y) in pixel; None se fuori dalle mappe
    h=MAPPA[k];c=fuori(h);l=E.u32(h);W_,H_=E.u32(l),E.u32(l+4)
    if c is not None:
        sx,sy,sw,sh=E.b(SECT+8*c,4);f=lambda v,n,d:min(max(v,0)+.5,n)/n*d*8
        return reg_(c),8*(sx+1)+f(W_//2 if x is None else x,W_,sw),8*(sy+2)+f(H_//2 if y is None else y,H_,sh)
    visti={k};coda=[k]                        # al chiuso: il punto dell'uscita piu' vicina
    for q in coda:
        e=E.u32(MAPPA[q]+4);n=E.u8(e+1);w=E.u32(e+8)
        for i in range(n):
            wi,m,g=E.u8(w+8*i+5),E.u8(w+8*i+6),E.u8(w+8*i+7);d=(g,m)
            if d not in MAPPA or d in visti:continue
            if fuori(MAPPA[d]) is not None:
                e2=E.u32(MAPPA[d]+4);w2=E.u32(e2+8)
                if wi<E.u8(e2+1):return punto(d,E.u16(w2+8*wi),E.u16(w2+8*wi+2))
            visti.add(d);coda.append(d)
    c=E.u8(h+20);c=SPEC.get(c,c)
    if reg_(c)<0:return None
    sx,sy,sw,sh=E.b(SECT+8*c,4);return reg_(c),8*(sx+1)+4*sw,8*(sy+2)+4*sh
# ---- allenatori che richiedono la rivincita: 78 righe {5 id, gruppo, mappa}
RIV=0x854cde8;db_=b'';senza=[]
for i in range(78):
    ids=[E.u16(RIV+16*i+2*j) for j in range(5)];k=(E.u16(RIV+16*i+10),E.u16(RIV+16*i+12));pos=None
    e=E.u32(MAPPA[k]+4);o=E.u32(e+4)
    for j in range(E.u8(e)):
        s=E.u32(o+24*j+16)
        if not E.p(s):continue
        b=E.b(s,160);t=[q for q in range(158) if b[q]==0x5c and b[q+1]<12 and b[q+2]|b[q+3]<<8==ids[0]]
        if t:pos=(E.u16(o+24*j+4),E.u16(o+24*j+6));break
    if not pos:senza.append((i,ids[0],k))
    p=punto(k,*(pos or ()));assert p and p[0]==0,(i,ids,k,p);db_+=bytes([round(p[1]),round(p[2])])
RIVPOS=add(db_);print('rivincite',len(db_)//2,'senza posizione precisa',senza)
# ---- dati per la pagina: immagini delle cinque mappe, sezioni e posto di ogni mappa
def _img(t,m,p,z):
    t,m=(lz(E,t),lz(E,m));pal=bytearray(768)
    for i in range(48):
        c=E.u16(p+2*i)
        for j in range(3):pal[3*(i+0x70)+j]=(c>>5*j&31)*255//31
    im=Image.new('P',(240,160));im.putpalette(bytes(pal));px=im.load()
    for y in range(160):
        for x in range(240):px[x,y]=t[64*m[y//8*64+x//8]+y%8*8+x%8]
    f=io.BytesIO();im.save(f,'PNG',optimize=True);return 'data:image/png;base64,'+base64.b64encode(f.getvalue()).decode()
_t=lambda i:[E.u32(sy['tabs']+16*i+4*j) for j in range(3)]
ME={}
for k in MAPPA:
    h=MAPPA[k];c=fuori(h);l=E.u32(h);n=E.u8(h+20)
    if c is not None:ME['%d.%d'%k]=[n,E.u32(l),E.u32(l+4),c,1]
    else:
        p=punto(k);ME['%d.%d'%k]=[n]+([p[0],round(p[1],1),round(p[2],1)] if p else [])
def _nome(c):
    a=E.u32(SECT+8*c+4);return ' '.join(txt(E,a,24).split()) if E.p(a) else ''
json.dump(dict(img=[_img(0x859c140,0x859cea4,0x859c100,0)]+[_img(*_t(i),0) for i in range(1,5)],
 sez=[[reg_(c),*E.b(SECT+8*c,4),_nome(c)] for c in range(0xd5)],map=ME),open('mappe.json','w'),ensure_ascii=False,separators=(',',':'))
print('mappe.json',len(ME),'mappe, senza posto',sum(len(v)==1 for v in ME.values()))
