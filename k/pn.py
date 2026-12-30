# titolo del PokéNav e della mappa al muro nelle tre regioni
import os,sys
S_=os.environ['SMERALDO'];sys.path.insert(0,S_+'/net')
src=open(S_+'/k/tn2.py').read();exec(src.split("if __name__")[0])
import sy
from PIL import Image
r=Rete(1,rom=os.environ.get('ROM','k/uni_n.gba'),sav='k/episodio.sav');e=r.e[0];L=e.L;NAV=sy.find('CB2_InitPokeNav');print([hex(x) for x in NAV]);ims=[]
f=lambda:ims.append(e.img())
def tocca(k,n=60):e.run(4,k);e.run(n)
for g,m,x,y in[eval(q) for q in os.environ['PP'].split(';')]:
    r.warp(0,g,m,x,y);e.run(400);print(r.pos(0),hex(L.r32(0x30022c4)));f()
    L.w32(0x30022c0+4,NAV[0]|1);L.w8(0x30022c0+0x438,0);e.run(200);f()
    tocca(1,240);f();tocca(1,90);f();tocca(2,200);f();tocca(2,250)
    print('fuori',hex(L.r32(0x30022c4)));r.script(0,b'\x25'+H(int(os.environ['SP']))+b'\x27\x6c\x02');e.run(200);f();tocca(2,200);print(hex(L.r32(0x30022c4)))
im=Image.new('RGB',(240*6,160*(len(ims)//6)))
for i,q in enumerate(ims):im.paste(q,(i%6*240,i//6*160))
im.save(S_+'/k/_x.png')
