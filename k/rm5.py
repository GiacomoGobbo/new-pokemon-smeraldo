from rm4 import *
REC={i:{} for i in range(4)}
def conv(i):
    o=fmap(i);k=fmap(1)[32:40,56:64]           # quadretto di solo mare
    c=np.tile(k,(20,30,1));src=o[16:152].copy()
    src[112:136,192:216]=np.tile(k,(3,3,1))
    c[:136,24:216]=src[:,24:216];c[:136,:24]=src[:,24:25]
    return c
def enc8(c):
    P=[(int(a)//8,int(b)//8,int(d)//8) for a,b,d in {tuple(p) for p in c.reshape(-1,3)}];P.sort();ix={p:n for n,p in enumerate(P)}
    pal=[r|g<<5|b<<10 for r,g,b in P];assert len(P)<=47
    T={};tm=np.zeros((64,64),'u1')
    def t_(q):
        b=bytes(0x71+ix[tuple(int(v)//8 for v in p)] for p in q.reshape(-1,3));return T.setdefault(b,len(T))
    s=t_(c[152:160,0:8]);tm[:]=s
    for y in range(20):
        for x in range(30):tm[y,x]=t_(c[y*8:y*8+8,x*8:x*8+8])
    assert len(T)<=256
    return b''.join(T),tm.tobytes(),[0]+pal+[0]*(47-len(pal))
def lzc(d):
    o=bytearray(struct.pack('<I',0x10|len(d)<<8));i=0;H={}
    while i<len(d):
        f=0;b=bytearray()
        for k in range(8):
            if i>=len(d):break
            best=(0,0)
            for j in reversed(H.get(d[i:i+3],[])[-40:]):
                if i-j>4095 or i-j<2:continue
                n=3
                while n<18 and i+n<len(d) and d[j+n]==d[i+n]:n+=1
                if n>best[0]:best=(n,i-j)
            n=best[0] if best[0]>=3 else 1
            if n>=3:f|=128>>k;v=(n-3)<<12|(best[1]-1);b+=bytes([v>>8,v&255])
            else:b.append(d[i])
            for z in range(i,i+n):H.setdefault(d[z:z+3],[]).append(z)
            i+=n
        o.append(f);o+=b
    return bytes(o)+bytes(-len(o)%4)
if __name__=='__main__':
    I=[conv(i) for i in range(4)]
    for c in I:
        t={c[y:y+8,x:x+8].tobytes() for y in range(0,160,8) for x in range(0,240,8)};print('tile',len(t),'colori',len({tuple(p) for p in c.reshape(-1,3)}))
    Image.fromarray(np.concatenate([np.concatenate(I[:2],1),np.concatenate(I[2:],1)],0)).resize((960,640),0).save('rm5.png')
