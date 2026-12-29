import struct
class Rom:
    def __init__(s,f):s.d=bytearray(open(f,'rb').read());s.n=len(s.d)
    def u32(s,a):return struct.unpack_from('<I',s.d,a&0x1ffffff)[0]
    def u16(s,a):return struct.unpack_from('<H',s.d,a&0x1ffffff)[0]
    def s16(s,a):return struct.unpack_from('<h',s.d,a&0x1ffffff)[0]
    def u8(s,a):return s.d[a&0x1ffffff]
    def b(s,a,n):a&=0x1ffffff;return bytes(s.d[a:a+n])
    def p(s,v):return 0x8000000<=v<0x8000000+s.n
    def refs(s,v):
        q=struct.pack('<I',v);o=[];i=s.d.find(q)
        while i>=0:
            if i%4==0:o.append(i+0x8000000)
            i=s.d.find(q,i+1)
        return o
import os as _o
_k=_o.path.dirname(_o.path.abspath(__file__))+'/';F=Rom(_k+'fr.gba');E=Rom(_k+'em.gba')
# MODIFICHE alle mappe di Kanto/Settipelago
def _mod():
    def mp(g,m):
        l=F.u32(_hdr(g,m));return F.u32(l+12),F.u32(l)
    def st(g,m,x,y,v):a,w=mp(g,m);struct.pack_into('<H',F.d,(a+2*(y*w+x))&0x1ffffff,v)
    def gt(g,m,x,y):a,w=mp(g,m);return F.u16(a+2*(y*w+x))
    for f in range(1,9):st(2,f,12,7,0x400|0x34e);st(2,f,12,8,0x400|0x356)      # porta dell'ascensore ai piani
    st(2,10,17,10,0x3000|0x287)                                                # tornello dell'atrio aperto
    for y in range(4):
        for x in range(5):v=gt(3,17,10+x,6+y);st(3,17,2+x,y,v|0x400 if y==0 else v)
    st(3,17,3,3,0x400|0x396)                                                   # porta chiusa a chiave
    for x in range(2,7):st(3,17,x,4,0x3010+(x&1))
CH={1:'À',5:'È',9:'Ì',0x1e:'ì',0x22:'ò',0x26:'ù',0:' ',0xab:'!',0xac:'?',0xad:'.',0xae:'-',0xb8:',',0xb4:"'",0xfe:'/',0xfa:'|',0xfb:'¶',0x1b:'é',0x16:'à',0x1a:'è',0xb0:'…',0xba:'/',0xf0:':'}
for i in range(26):CH[0xbb+i]=chr(65+i);CH[0xd5+i]=chr(97+i)
for i in range(10):CH[0xa1+i]=str(i)
def txt(R,a,n=200):
    o=''
    for i in range(n):
        c=R.u8(a+i)
        if c==255:break
        o+=CH.get(c,'<%02x>'%c)
    return o
def enc(s):
    inv={v:k for k,v in CH.items()};inv["/"]=0xba;return bytes(inv[c] if c not in'\n¶' else(0xfe if c=='\n' else 0xfb) for c in s)+b'\xff'

_H={}
def _hdr(g,m):return _H[g,m]
