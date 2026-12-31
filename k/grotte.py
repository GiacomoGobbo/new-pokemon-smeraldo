# nelle grotte di Kanto e Settipelago: Fune di fuga, sconfitta, salvataggio e ricarica
import os
exec(open(os.environ['SMERALDO']+'/k/lib3.py').read().replace("ROM='k/uni.gba'","ROM=os.environ['ROM']"));sys.path.insert(0,'net');import sy
ROM_=ROM;boot();ims=[];ST_=('k/_g%d.st'%os.getpid()).encode();L.e_save(ST_)
def perid(g,m,i,n=300):fisso();runscript(e,b'\x39'+bytes([g,m,i])+H(0xffff)+H(0xffff)+b'\x27\x6c\x02');e.run(n)
def cammina(d,n):
    for _ in range(n):e.run(17,d);e.run(8)
# entra a piedi dall'esterno (la fune riporta all'ultimo ingresso esterno)
ING=[(37,20,'Diglett nord'),(37,29,'Diglett sud'),(37,22,'M.te Luna'),(37,28,'Tunnel Roccioso'),(37,39,'Schiuma'),(37,38,'Schiuma2')]
import pickle
HDR,*_=pickle.load(open('k/w.pk','rb'));R0=open(ROM,'rb').read();u32=lambda a:struct.unpack_from('<I',R0,a&0x1ffffff)[0];u8=lambda a:R0[a&0x1ffffff];s16=lambda a:struct.unpack_from('<h',R0,a&0x1ffffff)[0]
for (g,m),h in sorted(HDR.items()):
    if g!=3:continue
    v=u32(h+4);w=u32(v+8);fatti=set()
    for i in range(u8(v+1)):
        q=w+8*i;tg,tm,ti=u8(q+7),u8(q+6),u8(q+5)
        if tg not in(35,36) or tm in fatti:continue
        fl=u8(HDR[tg-34,tm]+0x1a);ty=u8(HDR[tg-34,tm]+0x17)
        if ty!=4:continue
        fatti.add(tm);L.e_load(ST_);perid(g+34,m,i,250);p0=pos();e.run(40,64);e.run(300);p1=pos()
        if p1[:2]!=(tg,tm):print('non entra',(g+34,m),i,p0,p1);continue
        # fune: oggetto 85 nella borsa, uso diretto dal gioco
        L.e_save(b'k/_g2.st')
        f=sy.find('CanUseDigOrEscapeRopeOnCurMap')[0];
        # sconfitta
        runscript(e,b'\x02');e.run(5)
        t=sy.find('SetWarpDestinationToEscapeWarp')[0];L.e_call(t,0x80008b0,0x80008d2,0,0,0,0);d_=[L.r8(0x20322e4+z) for z in(0,1,2)]+[L.r16(0x20322e8),L.r16(0x20322ea)]
        ok=d_[0]==g+34 and d_[1]==m and abs(d_[3]-p0[2])+abs(d_[4]-p0[3])<=2
        # salvataggio e ricarica nella grotta
        print('OK ' if ok else '???',(g+34,m),i,'->',(tg,tm),'fune porta a',d_,'da',p0[2:],'permesso flag',u8(HDR[tg-34,tm]+0x1a),flush=True)
