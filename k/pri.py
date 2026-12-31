# Primisola: scalini senza bolle e BILL che parla
import os
exec(open(os.environ['SMERALDO']+'/k/lib3.py').read().replace("ROM='k/uni.gba'","ROM=os.environ.get('ROM','k/uni.gba')"))
boot();ims=[]
warp(37,12,12,14);sp=lambda:sum(L.r8(0x2020630+0x44*i+0x3e)&1 for i in range(64))
v=[]
for k in(64,128)*2:
    for i in range(18):e.run(3,k);v.append(sp());ims.append(e.img()) if i in(4,8,12) else 0
print('sprite sugli scalini',min(v),max(v),pos())
warp(37,12,12,15);e.run(4,128);e.run(20);e.run(4,A);e.run(90);ims.append(e.img())
for _ in range(6):e.run(4,A);e.run(100);ims.append(e.img())
p=pos();e.run(60,64);print('si muove dopo BILL',p,pos());sheet(ims,'k/pri_%s.png'%os.path.basename(ROM)[:-4],4)
