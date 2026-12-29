# livelli di Kanto e Settipelago: sfida dopo la Lega di Hoenn (c.F, c.E = rom)
import struct
from c import E,F
def wl(l):return min(75,round(42+l*0.42))
def tl(l):return min(100,round(46+l*0.62))
LEG={144:70,145:70,146:70,150:85,151:80,243:75,244:75,245:75,249:80,250:80,410:80}
def sl(s,l):return LEG.get(s,max(wl(l),l))
BS,EV,LT,MV=0x831fdcc,0x8324d1c,0x8328d7c,0x831c298
def evo(s,l):
    for _ in range(3):
        for i in range(5):
            m,p,t=struct.unpack('<3H',E.b(EV+40*s+8*i,6))
            if t and ((m==4 or 8<=m<=13) and l>=p or m in(5,6) and l>=60):s=t;break
        else:break
    return s
def learn(s,l):
    a=E.u32(LT+4*s);r=[]
    while E.u16(a)!=0xffff:
        v=E.u16(a);a+=2
        if v>>9<=l and v&511 not in r:r.append(v&511)
    return r
BAD={7,8,26,27,38,39,40,41,75,80,81,92,99,126,130,144,145,148,151,155,158,170,171,190,196}
def pick(s,l,old):
    b=E.b(BS+28*s,28);ty={b[6],b[7]};phys,spe=b[1],b[4];c=[]
    for m in dict.fromkeys(list(old)+learn(s,l)):
        if not m:continue
        ef,pw_,t,ac=E.b(MV+12*m,4)
        if pw_>1:
            k=pw_*(ac or 100)/100*(1.5 if t in ty else 1)*(spe if t>=10 else phys)*(.45 if ef in BAD else 1)*(1.1 if m in old else 1);c.append((k,m,t))
    c.sort(reverse=True);r=[];ts={}
    st=[m for m in old if m and E.u8(MV+12*m+1)<=1][-1:]
    for k,m,t in c:
        if t not in ts and len(r)<4-len(st):r.append(m);ts[t]=1
    for k,m,t in c:
        if len(r)<4-len(st) and m not in r:r.append(m)
    r+=st
    for m in old:
        if m and m not in r and len(r)<4:r.append(m)
    return (r+[0]*4)[:4]
def party(p,f,n):
    z=16 if f&1 else 8;o=b''
    for i in range(n):
        q=bytearray(p[z*i:z*i+z]);l=tl(q[2]);s=evo(q[4]|q[5]<<8,l);q[2]=l;q[4:6]=struct.pack('<H',s)
        if f&1:
            k=8 if f&2 else 6;q[k:k+8]=struct.pack('<4H',*pick(s,l,struct.unpack('<4H',q[k:k+8])))
        o+=bytes(q)
    return o
def wild(b):
    return b''.join(bytes([wl(b[i]),wl(b[i+1])])+b[i+2:i+4] for i in range(0,len(b),4))
