# salvataggi in posti diversi, per provare la mappa online nella pagina
import os,sys
S_=os.environ['SMERALDO'];sys.path.insert(0,S_+'/net')
exec(open(S_+'/k/lib3.py').read().replace("ROM='k/uni.gba'","ROM=os.environ['ROM']"));import sy
F_=sy.find('TrySavingData');print([hex(x) for x in F_])
for n,(g,m,x,y) in dict(a=(0,9,10,14),b=(0,34,20,10),c=(37,0,10,10),d=(37,12,12,14),e=(1,3,4,5)).items():
    boot('k/episodio.sav','k/sm_%s.sav'%n);warp(g,m,x,y,400);print(n,pos());
    e.run(4,8);e.run(60)
    for i in range(9):
        if L.r8(0x2037610+L.r8(0x203760e))==4 if 0 else L.r8(0x2037610+L.r8(0x203760e))==5:break
        e.run(4,128);e.run(12)
    for i in range(14):e.run(4,1);e.run(70)
    for i in range(5):e.run(4,2);e.run(40)
    print('  ',hex(L.r32(0x30022c4)));L.e_savdump(('k/sm_%s.sav'%n).encode())
    boot('k/sm_%s.sav'%n);print('   ricaricato',pos())
