import struct,sys
from emu import *
S=int(open('S.txt').read(),16);H=lambda v:struct.pack('<H',v)
def start(rom,sc):
    e=Emu(rom);e.L.e_load(b'ow.st')
    for i,x in enumerate(sc):e.L.w8(0x203fe00+i,x)
    e.L.e_call(0x8098f0c,0x80008b0,0x80008d2,0x203fe00,0,0,0);return e
mon=lambda s,l:b'\x79'+struct.pack('<HBHIIB',s,l,197,0,0,0)
MF=0x3005d04;BM=0x2024084
def tomenu(e,ims=None):
    k=0
    while not(e.L.r32(MF)==0x803be79 and e.L.r32(0x2024068)&1) and k<3500:
        e.run(1,A if k%40<3 else 0);k+=1
        if ims is not None and k%60==0 and len(ims)<30:ims.append(e.img())
    e.run(120)
if sys.argv[1]=='evo':
    e=start('full.gba',mon(int(sys.argv[2]),39)+b'\xb6'+H(242)+b'\x64'+H(0)+b'\xb7\x02');tomenu(e);ims=[e.img()]
    e.L.w16(BM+0x58+0x28,1);e.L.w16(BM+12,69)
    for i in range(3600):
        e.run(1,A if i%50<3 else 0)
        if i%75==0:ims.append(e.img())
    P0=0x20244ec
    print('livello party',e.L.r8(P0+0x54));sheet(ims,'evo%s.png'%sys.argv[2],8)
elif sys.argv[1]=='reg':
    e=start('full.gba',mon(252,70)+b'\x44'+H(1)+H(5)+b'\x29'+H(0x864)+b'\x29'+H(0xe4)+b'\x05'+struct.pack('<I',S));ims=[]
    tomenu(e,ims);ims.append(e.img())
    def t(k,g=40):e.run(4,k);e.run(g);ims.append(e.img())
    t(R);t(A,120);t(R,60);t(A);t(A)
    for i in range(2600):
        e.run(1,B if i%50<3 else 0)
        if i%90==0:ims.append(e.img())
    print('Regigigas in squadra: n.',e.L.r8(0x20244e9));sheet(ims,'reg.png',8)
else:
    ims=[]
    for a,b in((252,253),(253,254),(254,252)):
        e=start('shinytest.gba',mon(a,50)+b'\xb6'+H(b)+b'\x32'+H(0)+b'\xb7\x02');tomenu(e);ims.append(e.img())
    sheet(ims,'shi.png',2)
