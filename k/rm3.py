from sc import *
import numpy as np
from PIL import Image
lo,hi=0x83e1000,0x83e9600
B={}
a=lo
def lzs(R,a):
    n=R.u32(a)>>8;s=a;a+=4;o=bytearray()
    while len(o)<n:
        f=R.u8(a);a+=1
        for i in range(8):
            if len(o)>=n:break
            if f<<i&128:
                x=R.u8(a)<<8|R.u8(a+1);a+=2;d=(x&0xfff)+1
                if d>len(o):return None
                for _ in range((x>>12)+3):o.append(o[-d])
            else:o.append(R.u8(a));a+=1
    return bytes(o[:n]),a-s
while a<hi and __name__=="__main__":
    if F.u8(a)==0x10 and 64<=F.u32(a)>>8<=0x4000 and F.refs(a):
        r=lzs(F,a)
        if r:B[a]=r[0];print(hex(a),'dim',hex(len(r[0])),'refs',[hex(x) for x in F.refs(a)][:5]);a+=(r[1]+3)&~3;continue
    a+=4
if __name__=="__main__":print("altri rif",[(hex(v),hex(x)) for x in range(0x80c0000,0x80c5000,4) for v in [F.u32(x)] if 0x83df000<=v<0x83ea000 and v not in B and v%4==0][:60])
