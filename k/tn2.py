# due (o piu') copie del gioco collegate: un "finto Internet" con ritardo sposta i messaggi
import os,sys,shutil;exec(open(__import__('os').environ.get('SMERALDO','.')+'/k/lib3.py').read())
from PIL import Image,ImageDraw
import json,random
Z_=0x203d000
def nuovo(rom,sav,j):
    # libreria separata per ogni copia (lo stato dell'emulatore e' globale)
    so=__import__('os').environ.get('SMERALDO','.')+'/libn%d_%d.so'%(os.getpid(),j);shutil.copy('libe2.so',so);os.environ['SO']=so
    import importlib,emu
    importlib.reload(emu);x=emu.Emu(rom);f='k/n%d_%d.sav'%(os.getpid(),j);open(f,'wb').write(open(sav,'rb').read());x.L.e_sav(f.encode());x.L.e_reset();os.remove(so);return x
class Rete:
    def __init__(s,n,rom='k/uni.gba',sav='k/episodio.sav',rit=6,savs=None):
        s.e=[nuovo(rom,(savs or [sav]*n)[j],j) for j in range(n)];s.q=[];s.t=0;s.rit=rit;s.n=n;s.on=False;s.im=[];s.bytes=0;s.buf=[b'']*n;s.deb={};s.kk={};s.sv={}
        for x in s.e:
            x.fr=0
            for i in range(70):
                x.run(3,A if i>20 else ST);x.run(25)
                if x.L.r32(0x30022c4)&~1==OW:break
            x.run(200)
            for _ in range(3):x.run(4,B);x.run(60)
            q=x.L.r32(0x3005d90);x.L.w8(q+0x15,x.L.r8(q+0x15)|6)
    def collega(s):
        s.on=True
        for j,x in enumerate(s.e):x.L.w8(Z_+5,j);x.L.w8(Z_+4,1)
    def passo(s,keys=None,n=1):
        R=int(os.environ.get('RAFF','0'))
        if not R or not s.on:return s.passo1(keys,n)
        # a raffica: ogni copia va avanti a scatti (scheda in secondo piano, rete irregolare) e riceve tutto insieme
        for _ in range(n):
            s.t+=1
            for j in range(s.n):
                s.deb[j]=s.deb.get(j,0)+1;s.kk[j]=s.kk.get(j,0)|(keys or {}).get(j,0)
                if s.t>=s.sv.get(j,0):
                    d=s.deb[j];s.deb[j]=0;k=s.kk[j];s.kk[j]=0;s.sv[j]=s.t+random.choice([1,1,random.randint(1,R)])
                    for i in range(d):s.consegna();s.e[j].run(1,k if d-i<=4 or i<4 else 0);s.raccogli(j)
    def raccogli(s,j):
        L=s.e[j].L
        if not L.r8(Z_+4):return
        w,r=L.r16(Z_+8),L.r16(Z_+10)
        if w!=r:
            b=bytes(L.r8(Z_+0x10+((r+i)&4095)) for i in range((w-r)&0xffff));L.w16(Z_+10,w)
            for k in range(s.n):
                if k!=j:s.q.append((s.t+s.rit+random.randrange(3),k,j,b))
    def consegna(s):
        rest=[];bloc=set()
        for m in s.q:
            t,k,j,b=m;L=s.e[k].L;w,r=L.r16(Z_+12),L.r16(Z_+14)
            if t<=s.t and (k,j) not in bloc and L.r8(Z_+4) and 4096-((w-r)&0xffff)>len(b)+8:
                for i,c in enumerate(b):L.w8(Z_+0x1010+((w+i)&4095),c)
                L.w16(Z_+12,(w+len(b))&0xffff)
            else:rest.append(m);bloc.add((k,j))
        s.q=rest
    def passo1(s,keys=None,n=1):
        for _ in range(n):
            s.t+=1
            for j,x in enumerate(s.e):
                x.run(1,(keys or {}).get(j,0))
                if s.on and x.L.r8(Z_+4):
                    L=x.L;w,r=L.r16(Z_+8),L.r16(Z_+10)
                    if w!=r:
                        b=bytes(L.r8(Z_+0x10+((r+i)&4095)) for i in range((w-r)&0xffff));L.w16(Z_+10,w);s.bytes+=len(b)
                        for k in range(s.n):
                            if k!=j:s.q.append((s.t+s.rit+random.randrange(3),k,j,b))
            # ordine garantito per mittente
            rest=[];bloc=set()
            for m in s.q:
                t,k,j,b=m
                L=s.e[k].L;w,r=L.r16(Z_+12),L.r16(Z_+14)
                if t<=s.t and (k,j) not in bloc and L.r8(Z_+4) and 4096-((w-r)&0xffff)>len(b)+8:
                    for i,c in enumerate(b):L.w8(Z_+0x1010+((w+i)&4095),c)
                    L.w16(Z_+12,(w+len(b))&0xffff)
                else:rest.append(m);bloc.add((k,j))
            s.q=rest
    def foto(s,t=''):
        W=Image.new('RGB',(240*s.n,160))
        for j,x in enumerate(s.e):W.paste(x.img().convert('RGB').resize((240,160)),(240*j,0))
        ImageDraw.Draw(W).text((2,2),t,fill=(255,0,255));s.im.append(W)
    def salva(s,f,c=3):
        r=-(-len(s.im)//c);w,h=s.im[0].size;W=Image.new('RGB',(w*c,h*r))
        for i,m in enumerate(s.im):W.paste(m,(w*(i%c),h*(i//c)))
        W.save('k/'+f)
    def pos(s,j):L=s.e[j].L;q=L.r32(0x3005d8c);return L.r8(q+4),L.r8(q+5),L.r16(q),L.r16(q+2)
    def script(s,j,b):runscript(s.e[j],b)
    def warp(s,j,g,m,x,y):s.script(j,b'\x39'+bytes([g,m,255])+H(x)+H(y)+b'\x27\x6c\x02')
    def st(s,j):
        L=s.e[j].L;return dict(conn=L.r8(Z_+4),ow=L.r16(Z_+8),on=[L.r8(Z_+0x2010+PSZ*i+PON) for i in range(4)],cb=hex(L.r32(0x30022c4)))
PSZ=0xa8;PON=0x83
