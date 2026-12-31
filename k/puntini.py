# PokéNav: puntini rossi degli allenatori da risfidare
import os,sys
S_=os.environ['SMERALDO'];sys.path.insert(0,S_+'/net');exec(open(S_+'/k/tn2.py').read());import sy
r=Rete(1,rom=os.environ['ROM'],sav='k/episodio.sav');e=r.e[0];L=e.L;NAV=sy.find('CB2_InitPokeNav');ims=[]
import subprocess;CB=[int(l.split()[0],16)|1 for l in subprocess.check_output(["arm-none-eabi-nm",S_+"/k/net.elf"],text=True).splitlines() if l.endswith(" cb_punto")][0];f=lambda:ims.append(e.img())
def tocca(k,n=60,d=4):e.run(d,k);e.run(n)
SPR=0x2020630;tag=lambda:[(L.r16(SPR+68*i+0x20),L.r16(SPR+68*i+0x22),L.r8(SPR+68*i+0x3e)>>2&1) for i in range(64) if L.r8(SPR+68*i+0x3e)&1 and L.r32(SPR+68*i+0x1c)==CB]
def riv(l):
    s=L.r32(0x3005d8c)
    for i in range(78):L.w8(s+0x9ca+i,1 if i in l else 0)
def apri():
    L.w32(0x30022c0+4,NAV[0]|1);L.w8(0x30022c0+0x438,0);e.run(200)
def giro(nome,l,mappa=(0,9,10,14)):
    r.warp(0,*mappa);e.run(400);riv(l);apri();a=len(tag());tocca(1,240);n=tag();f();print(nome,'allenatori',len(l),'puntini',len(n),'prima della mappa',a,n[:6])
    tocca(1,120);z=tag();f();print('   ingrandita: visibili',sum(not q[2] for q in z),z[:4])
    for k in(16,16,16,64,64,128):e.run(20,k);e.run(30)
    f();print('   scorsa: visibili',sum(not q[2] for q in tag()))
    tocca(1,120);f();b=tag();print('   di nuovo intera uguale',b==n);tocca(2,240);print('   uscita dalla mappa: rimasti',len(tag()));f()
    tocca(1,240);print('   riaperta',len(tag()));tocca(2,240);tocca(2,300);f();print('   in gioco',hex(L.r32(0x30022c4)),r.pos(0));
    for i in range(4):
        if L.r32(0x30022c4)&~1==OW:break
        r.script(0,b'\x27\x6c\x02');e.run(200)
giro('nessuno',[]);giro('tre',[0,1,40]);giro('tutti',list(range(78)));giro('kanto',[0,1,40],(36,3,10,10) if 0 else (37,0,10,10))
W=Image.new('RGB',(240*6,160*(-(-len(ims)//6))))
for i,q in enumerate(ims):W.paste(q,(i%6*240,i//6*160))
W.save(S_+'/k/puntini.png')
