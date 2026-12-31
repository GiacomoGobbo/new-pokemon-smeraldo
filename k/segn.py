# dialoghi di Kanto che usano $1 $2 $3 senza che lo script li abbia preparati
from kb import *
exec(open('spec.py').read().split("print('special')")[0].split('src=')[0])
G={(g,m):h for g,m,h in maps(F)}
src=open('build.py').read();import re
SP={int(x,16) if 'x' in x else int(x) for x in re.findall(r'(0x\w+|\d+):',re.search(r'^SP=\{(.*?)\}',src,re.M).group(1))}
exec(open('spec.py').read()[open('spec.py').read().index('def scr'):open('spec.py').read().index('for k,h in')])
def tx(a):
    o=set();s=[];i=0
    while i<900:
        c=F.u8(a+i)
        if c==255:break
        if c==0xfd:o.add(F.u8(a+i+1));i+=2;s.append('$');continue
        if c==0xfc:i+=2;continue
        s.append(DEC.get(c,'?'));i+=1
    return o&{2,3,4},''.join(s)
DEC={}
for ch in 'ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789 .,!?èéàìòù\'':
    try:DEC.setdefault(enc(ch)[0],ch)
    except Exception:pass
DEC.update({0xfe:'/',0xfa:'/',0xfb:'|'})
BUF={0x7c,0x7d,0x7e,0x7f,0x80,0x81,0x82,0x83,0x84,0x85,0xd4,0xc6}
n=0
for k,h in G.items():
    if k[0]==0:continue
    for nm,s in scr(h,k):
        W_=walk(F,s);got=set();use={}
        for l in W_.values():
            for q in l:
                if q[1] in BUF:got.add(q[3][0]+2)
                if q[1] in(0x25,0x26) :pass
                for x in q[3]:
                    if isinstance(x,int) and F.p(x) and q[1] in(0x0f,0x67,0x5c,0x9b):
                        o,t=tx(x)
                        for z in o:use.setdefault(z,t[:60])
        std=any(q[1]==9 and q[3][0] in(0,1,7,8,9) for l in W_.values() for q in l)
        miss={z:t for z,t in use.items() if z not in got}
        if miss:print((k[0]+34,k[1]),nm,hex(s),'std' if std else '',{z-1:t for z,t in miss.items()});n+=1
print(n)
