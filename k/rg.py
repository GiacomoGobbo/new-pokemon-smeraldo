# Regigigas e i tre Regi: preme A davanti alla parete vera in situazioni diverse
import os
exec(open(os.environ.get('SMERALDO','.')+'/k/lib3.py').read().replace("ROM='k/uni.gba'","ROM=os.environ.get('ROM','k/uni.gba')"))
G_=struct.unpack_from;D=open(ROM,'rb').read();w=lambda a:G_('<I',D,a&0x1ffffff)[0]
HID=0x3A9
C=os.environ['C'];boot()
g=24;m=72;warp(g,m,10,10);hd=0x2037318;ev_=L.r32(hd+4);n=L.r8(ev_+3);bg=L.r32(ev_+16)
SG=[(L.r16(bg+12*k),L.r16(bg+12*k+2),L.r32(bg+12*k+8)) for k in range(n)]
t=[q for q in SG if D[(q[2]&0x1ffffff):(q[2]&0x1ffffff)+2]==b'\x69\x2b' and D[(q[2]&0x1ffffff)+2:(q[2]&0x1ffffff)+4]==b'\x64\x08']
x_,y_,_=t[0]
fl=lambda f:L.r8(L.r32(0x3005d8c)+0x1270+(f>>3))>>(f&7)&1
def sf(f,v):runscript(e,(b'\x29' if v else b'\x2a')+H(f)+b'\x02');e.run(6)
def dex(k,v):
    a=L.r32(0x3005d90)+0x28+(k-1>>3);b=L.r8(a);L.w8(a,b|1<<(k-1&7) if v else b&~(1<<(k-1&7)))
L.w8(0x20244e9,0);[L.w8(0x20244ec+i,0) for i in range(600)]
mon=lambda s:(runscript(e,b'\x79'+struct.pack('<HBHIIB',s,60,0,0,0,0)+b'\x02'),e.run(8))
sq={'tre':[401,402,403],'sei':[277,401,280,403,300,402],'due':[277,401,402],'nessuno':[277],'uguali':[401,401,402],'perso':[277,401,402],'libero':[277,401,402],'porte':[277],'porteaperte':[277],'senzalega':[401,402,403],'apre':[314,277,381],'preso':[401,402,403]}[C]
for s in sq:mon(s)
sf(0x864,C!='senzalega');sf(0xe4,C not in('porte','apre'));sf(0x39,C=='preso')
if C!='libero':
    for k in(377,378,379):dex(k,0)
for f in(0x1bb,0x1bc,0x1bd):sf(f,0)
if C=='perso':sf(0x1bd,1)
if C=='libero':sf(0x1bc,1);[L.w8(0x20244ec+200+i,0) for i in range(100)];L.w8(0x20244e9,2)
warp(g,m,x_,y_+1);ims=[]
e.run(4,U_ if 'U_' in globals() else 64);e.run(30);print(C,'pos',pos(),'parete',x_,y_,'squadra',L.r8(0x20244e9),end=' ')
lot=0
for i in range(26):
    e.run(4,A);e.run(50);c=L.r32(0x30022c4)&~1
    if i in(0,1,3,5,8,11,16,20,25):ims.append(e.img())
    if c!=OW:lot+=1
sp=L.r32(0x2024084) if 0 else 0
print('in lotta' if lot>8 else 'nessuna lotta','nemico liv/specie',L.r8(0x2024744+0x54) if lot>8 else '-','flag sconfitti',[fl(f) for f in(0x1bb,0x1bc,0x1bd)])
sheet(ims,'k/rg_%s.png'%C,3)

if C=='apre':print('porte aperte:',fl(0xe4))
if C=='perso':
    TM_=int(os.environ.get('TOMBA','0'));ob=lambda:[(L.r8(0x2037350+36*i+5)) for i in range(16) if L.r8(0x2037350+36*i)&1]
    for _ in range(12):e.run(4,B);e.run(50)
    for v in(1,0):
        sf(0x1bd,v);sf(HID,1);warp(24,TM_,8,14);print('Registeel sconfitto' if v else 'tornato','mappa',pos()[:2],'oggetti grafica',ob())
