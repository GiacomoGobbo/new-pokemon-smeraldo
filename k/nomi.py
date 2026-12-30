# "MAPPA KANTO" e "MAPPA ISOLE" al posto di "MAPPA HOENN", composte con le lettere che il gioco ha gia'
def _lz(a):
    d=E.d;a&=0x1ffffff;n=int.from_bytes(d[a+1:a+4],'little');a+=4;o=bytearray()
    while len(o)<n:
        f=d[a];a+=1
        for i in range(8):
            if len(o)>=n:break
            if f&(128>>i):
                k=(d[a]>>4)+3;q=((d[a]&15)<<8|d[a+1])+1;a+=2
                for _ in range(k):o.append(o[-q])
            else:o.append(d[a]);a+=1
    return o
def _g(b,t,x,y):return b[32*t+4*y+x//2]>>(4*(x&1))&15
def _s(b,t,x,y,v):q=32*t+4*y+x//2;b[q]=b[q]&(15 if x&1 else 240)|v<<(4*(x&1))
_op,_hd=_lz(E.u32(0x861cce8)),_lz(E.u32(0x861c5b0))
_tl=lambda i,x,y:(32*i+8*(x//32)+4*(y//8)+x%32//8,x%8,y%8)     # voce i del menu, 128x16
def _let(i,x):return[[(lambda v:v if v<3 else 0)(_g(_op,*_tl(i,x+c,4+r))) for c in range(6)] for r in range(10)]
LET=dict(A=_let(0,22),O=_let(0,55),E=_let(0,61),N=_let(0,67),S=_let(4,16),I=_let(1,22),T=_let(1,34),L=_let(7,14))
LET['K']=[[int(c) for c in r] for r in'120012 120122 121220 112200 112000 121200 120120 120012 120012 220022'.split()]
def _nome(w):
    o,h=bytearray(_op),bytearray(_hd)
    def testa(k,x,y,v):     # intestazione: due sprite da 64x32, il secondo parte da x=56; k=1 ZOOM
        if x<64 and not k:_s(h,8*(y//8)+x//8,x%8,y%8,v)
        if x>=56:X=x-56;_s(h,32+32*k+8*(y//8)+X//8,X%8,y%8,v)
    for n,c in enumerate(w):
        for r in range(10):
            for q in range(6):
                v=LET[c][r][q];_s(o,*_tl(0,49+6*n+q,4+r),v or 4)
                for k in(0,1):testa(k,37+6*n+q,7+r,v or 8)
    return add(rm5.lzc(bytes(o))),add(rm5.lzc(bytes(h)))
_d=txt(E,E.u32(0x861cdf8),60);print('nav',_d)
_tab=W(E.u32(0x861cce8),E.u32(0x861c5b0));NOMI=b''
_nm=[(E.u32(0x861cce8),E.u32(0x861c5b0))]+[_nome(w) for w in('KANTO','ISOLE')]
for (a,b),de,ti in zip(_nm,('di HOENN','di KANTO','del SETTIPELAGO'),('HOENN','KANTO','ISOLE')):
    assert 'di HOENN' in _d
    NOMI+=W(a,b,add(enc(_d.replace('di HOENN',de))+b'\xff'*70),add(enc(ti)+b'\xff'*12))
NOMI=add(NOMI);pw(0x861cdf8,0x203f770)
_q=[]
for x in range(0x816fee0,0x8170080,4):
        p=E.u32(x)
        if 0x8500000<p<0x8700000 and E.b(p,6)==enc('HOENN')[:5]+b'\xff':_q.append(x)
print('titolo mappa',[hex(x) for x in _q]);assert _q
for x in _q:pw(x,0x203f760)
