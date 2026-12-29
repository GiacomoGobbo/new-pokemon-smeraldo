from sc import *
import numpy as np
from PIL import Image
from rm3 import lzs
def fmap(i,pal=0x83e6596):
    t=np.frombuffer(lzs(F,0x83e68d8)[0],'u1');t=np.stack([t&15,t>>4],1).reshape(-1,8,8)
    p=np.frombuffer(F.b(pal,160),'<u2');c=np.stack([(p&31)*8,(p>>5&31)*8,(p>>10&31)*8],1).astype('u1')
    m=np.frombuffer(lzs(F,[0x83e7b58,0x83e7db8,0x83e7ec8,0x83e7fac][i])[0],'<u2').reshape(20,30);o=np.zeros((160,240,3),'u1')
    for y in range(20):
        for x in range(30):
            e=int(m[y,x]);q=t[(e&1023)%len(t)]
            if e&1024:q=q[:,::-1]
            if e&2048:q=q[::-1]
            o[y*8:y*8+8,x*8:x*8+8]=c[((e>>12)*16+q)%80]
    return o
def emap():
    t=np.frombuffer(lzs(E,0x859c140)[0],'u1').reshape(-1,8,8);m=np.frombuffer(lzs(E,0x859cea4)[0],'u1');print('EM tiles',len(t),'map',len(m),'min/max pix',t.min(),t.max(),'icone tile usati',m.max())
    m=m.reshape(64,64)[:20,:30];p=np.frombuffer(E.b(0x859c100,0x60),'<u2');c=np.zeros((256,3),'u1');c[0x70:0x70+48]=np.stack([(p&31)*8,(p>>5&31)*8,(p>>10&31)*8],1)
    o=np.zeros((160,240,3),'u1')
    for y in range(20):
        for x in range(30):o[y*8:y*8+8,x*8:x*8+8]=c[t[m[y,x]]]
    return o
if __name__=='__main__':
    I=[fmap(i) for i in range(4)]+[emap()]
    o=np.concatenate([np.concatenate(I[:3],1),np.concatenate(I[3:]+[I[4]*0],1)],0);Image.fromarray(o).resize((1440,640),0).save('rm.png')
    print([len({tuple(x) for x in i.reshape(-1,3)}) for i in I])
