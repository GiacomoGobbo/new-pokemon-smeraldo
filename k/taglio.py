import os
exec(open(os.environ['SMERALDO']+'/k/lib3.py').read().replace("ROM='k/uni.gba'","ROM=os.environ['ROM']"));sys.path.insert(0,'net');import sy
boot();ims=[]
runscript(e,b'\x79'+H(133)+bytes([30])+H(0)+bytes(9)+b'\x7b\x00\x00\x0f\x00\x02');e.run(30)
HY=[int(l.split()[0],16) for l in open('sym/pokeemerald.sym') if l.split()[-1]=='sHyperCutTiles'][0];FC=sy.find('FldEff_CutGrass')[0]
for q in os.environ['PP'].split(';'):
    g,m,x,y=eval(q);warp(g,m,x,y,330);ims.append(e.img());[L.w8(HY+z,1) for z in range(25)]
    L.e_call(sy.find('FieldEffectStart')[0],0x80008b0,0x80008d2,int(os.environ.get('FE','58')),0,0,0);e.run(90);ims.append(e.img())
sheet(ims,os.environ['OUTP'],6)
