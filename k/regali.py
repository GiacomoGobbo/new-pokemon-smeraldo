# Porto Selcepoli, mercato: il vaso davanti alla bancarella del cuoco (3,44) contiene 10 Caramelle Rare, una volta sola
PRESE=0x3a;CARAMELLA=68;VASO=(3,44)
vuoto=raw(M_('Il vaso è vuoto.')+FI)
pieno_=raw(M_('Lo ZAINO è pieno! Conviene fare un po\' di posto e tornare.')+FI)
vaso=raw([op(0x69),op(0x2b,('h',PRESE)),op(6,('b',1),('w',vuoto))]+M_('In fondo al vaso ci sono 10 CARAMELLE RARE!')+[op(0x1a,('h',0x8000),('h',CARAMELLA)),op(0x1a,('h',0x8001),('h',10)),op(9,('b',0))]+seq(0,pieno_)+[op(0x29,('h',PRESE))]+FI)
_h=E.u32(E.u32(0x84832bc)+4);_e=E.u32(_h+4);_n=E.u8(_e+3);_b=E.u32(_e+16)
assert _n==13 and all((E.u16(_b+12*i),E.u16(_b+12*i+2))!=VASO for i in range(_n)),_n
_nb=add(E.b(_b,12*_n)+H(*VASO)+bytes(4)+W(vaso))
E.d[(_e&0x1ffffff)+3]=_n+1;E.d[(_e&0x1ffffff)+16:(_e&0x1ffffff)+20]=W(_nb)
print('vaso di Porto Selcepoli',hex(vaso))
