import os
exec(open(os.path.dirname(os.path.abspath(__file__))+'/lib3.py').read())
if os.environ.get('ROM'):ROM=os.environ['ROM']
import hashlib
boot(n='k/r_sa%d.sav'%os.getpid())
e.run(3,ST);e.run(30)
for i in range(9):
    if L.r8(0x2037610+L.r8(0x203760e))==5:break
    e.run(3,D);e.run(10)
f0=e.f;e.run(3,A)
ims=[];ph=None;pf=None;last=0;tr=[]
dump=lambda:(L.e_savdump(b'k/sa.tmp'),hashlib.md5(open('k/sa.tmp','rb').read()).hexdigest())[1]
s0=dump();tcam=[]
for i in range(900):
    e.run(1,A if i%16<3 and L.r32(0x30022c4) else 0)
    if i%4==0:
        h=dump()
        if h!=s0:s0=h;tcam.append(e.f-f0)
    if i%30==0:ims.append(e.img())
    if i>60 and not L.r32(0x3000e40) and 0:break
print('salvataggio scritto fra i fotogrammi',tcam[0],tcam[-1],'cambi',len(tcam));sheet(ims[:24],'k/sa.png',6)
