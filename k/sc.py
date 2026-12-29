from c import *
from collections import Counter,defaultdict
A={}
def D(s):
    for l in s.split():
        k,v=l.split(':');A[int(k,16)]=v
# b byte h half w word s script t testo m movimento
D('''00: 01: 02: 03: 04:s 05:s 06:bs 07:bs 08:b 09:b 0a:bb 0b:bb 0c: 0d: 0e:b 0f:bw 10:bb 11:bw 12:bw 13:bw 14:bb 15:ww 16:hh 17:hh 18:hh 19:hh 1a:hh 1b:bb 1c:bb 1d:bw 1e:wb 1f:wb 20:ww 21:hh 22:hh 23:w 24:w 25:h 26:hh 27: 28:h 29:h 2a:h 2b:h 2c:hh 2d: 2e: 2f:h 30: 31:h 32: 33:hb 34:h 35: 36:h 37:b 38:b 39:bbbhh 3a:bbbhh 3b:bbbhh 3c:bb 3d:bbbhh 3e:bbbhh 3f:bbbhh 40:bbbhh 41:bbbhh 42:hh 43: 44:hh 45:hh 46:hh 47:hh 48:h 49:hh 4a:hh 4b:h 4c:h 4d:h 4e:h 4f:hm 50:hmbb 51:h 52:hbb 53:h 54:hbb 55:h 56:hbb 57:hhh 58:hbb 59:hbb 5a: 5b:hb 5d: 5e: 5f: 60:h 61:h 62:h 63:hhh 64:h 65:hb 66: 67:t 68: 69: 6a: 6b: 6c: 6d: 6e:bb 6f:bbbb 70:bbbbb 71:bbbbb 72: 73:bbbb 74:bbbb 75:hbb 76: 77:b 78:t 79:hbhwwb 7a:h 7b:bbh 7c:h 7d:bh 7e:b 7f:bh 80:bh 81:bh 82:bh 83:bh 84:bh 85:bt 86:w 87:w 88:w 89:h 8a:bbb 8b: 8c: 8d: 8e: 8f:h 90:wb 91:wb 92:wb 93:bbb 94:bb 95:bbb 96:h 97:b 98:bb 99:h 9a:b 9b:t 9c:h 9d:bh 9e:h 9f:h a0: a1:hh a2:hhhh a3: a4:h a5: a6:b a7:h a8:hbbb a9:hbb aa:bbhhbb ab:bb ac:hh ad:hh ae: af:hh b0:hh b1:bhhh b2: b3:h b4:h b5:h b6:hbh b7: b8:w b9:w ba:w bb:bw bc:bw bd:w be:w bf:bw c0:bb c1:bb c2:bb c3:b c4:bbbhh c5: c6:bh c7:b c8:w c9: ca: cb: cc:bw cd:h ce:h cf: d0:h d1:bbbhh d2:hb d3:w d4:bhh''')
SZ={'b':1,'h':2,'w':4,'s':4,'t':4,'m':4}
TB={0:'hhtt',1:'hhtts',2:'hhtts',3:'hht',4:'hhttt',5:'hhtt',6:'hhttts',7:'hhttt',8:'hhttts',9:'hhtt'}
def dis(R,a):
    o=[]
    for _ in range(3000):
        s=a;c=R.u8(a);a+=1
        if c==0x5c:t=R.u8(a);f='b'+TB[t]
        elif c in A:f=A[c]
        else:return o+[(s,-1,c,[],'')]
        v=[]
        for x in f:
            z=SZ[x];v.append(R.u8(a) if z==1 else R.u16(a) if z==2 else R.u32(a));a+=z
        o.append((s,c,a-s,v,f))
        if c in(2,3,5,8,0xc,0xd,0x24,0x5e,0x5f):break
    return o
def walk(R,a,seen=None):
    seen={} if seen is None else seen;st=[a]
    while st:
        x=st.pop()
        if x in seen or not R.p(x):continue
        seen[x]=l=dis(R,x)
        for q in l:
            for f,v in zip(q[4],q[3]):
                if f=='s':st.append(v)
    return seen
GF=[5,123,60,66,4,6,8,10,6,8,20,10,8,2,10,4,2,2,2,1,1,2,2,3,2,3,2,1,1,1,1,7,5,5,8,8,5,5,1,1,1,2,1]
GE=[57,5,5,6,7,8,9,7,7,14,8,17,10,23,13,15,15,2,2,2,3,1,1,1,108,61,89,2,1,13,1,1,3,1]
def maps(R):
    G,L=((0x834b788,GF) if R is F else (0x84832bc,GE))
    for g,n in enumerate(L):
        for m in range(n):yield g,m,R.u32(R.u32(G+4*g)+4*m)
def ev(R,h):
    e=R.u32(h+4);n=R.b(e,4);p=[R.u32(e+4+4*i) for i in range(4)]
    return [[p[k]+z*i for i in range(n[k])] for k,z in enumerate((24,8,16,12))]

import c as _c
if not _c._H:_c._H.update({(g,m):h for g,m,h in maps(F)});_c._mod()
