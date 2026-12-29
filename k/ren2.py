from kb import *
from PIL import Image,ImageDraw
EG={(g,m):h for g,m,h in maps(E)}
SPAL=6
def tsd(R,t):
    n=512;tl=R.u32(t+4);d=lz(R,tl) if R.u8(t) else R.b(tl,n*32);d=(d+bytes(n*32))[:n*32]
    return d,R.b(R.u32(t+8),512),R.b(R.u32(t+12),512*16)
def picE(k,box=None):
    R=E;l=R.u32(EG[k]);w,h,_,mp,p,s=[R.u32(l+4*i) for i in range(6)];d,pl,m=tsd(R,p);d2,pl2,m2=tsd(R,s)
    T_=d+d2;P=pl[:6*32]+pl2[6*32:];MT=m+m2;im=Image.new('RGB',(16*w,16*h));px=im.load()
    pal=[tuple(((c>>q)&31)*8 for q in(0,5,10)) for c in struct.unpack('<256H',(P+bytes(512))[:512])]
    for y in range(h):
        for x in range(w):
            i=R.u16(mp+2*(y*w+x))&1023
            for q in range(8):
                t=MT[16*i+2*q]|MT[16*i+2*q+1]<<8;n=t&1023
                for yy in range(8):
                    for xx in range(8):
                        v=T_[n*32+4*yy+xx//2]>>4*(xx&1)&15
                        if v:
                            X=7-xx if t&1024 else xx;Y=7-yy if t&2048 else yy
                            px[16*x+8*(q&1)+X,16*y+8*(q>>1&1)+Y]=pal[((t>>12)*16+v)&255]
    dr=ImageDraw.Draw(im)
    for i,t in enumerate(ev(R,EG[k])[1]):x,y=R.s16(t),R.s16(t+2);dr.rectangle([16*x,16*y,16*x+15,16*y+15],outline='red');dr.text((16*x+2,16*y),str(i),fill='red')
    for t in ev(R,EG[k])[0]:x,y=R.s16(t+4),R.s16(t+6);dr.rectangle([16*x,16*y,16*x+15,16*y+15],outline='blue');dr.text((16*x+2,16*y),str(R.u8(t)),fill='blue')
    return im
if __name__=='__main__':
    nm=lambda k:txt(E,E.u32(0x859dee8+8*E.u8(EG[k]+20)+4),20)
    for k in EG:
        if any(s in nm(k) for s in('VERDEAZ','METEORA','MATERNA')):
            l=E.u32(EG[k]);print(k,nm(k),E.u32(l),E.u32(l+4),'warp',[(E.s16(w),E.s16(w+2),E.u8(w+7),E.u8(w+6)) for w in ev(E,EG[k])[1]][:14],'obj',len(ev(E,EG[k])[0]))
    picE((0,6)).save('m0.png')
