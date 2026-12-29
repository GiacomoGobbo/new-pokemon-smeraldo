import os,sys;os.chdir(__import__('os').environ.get('SMERALDO','.')+'/');sys.argv=['x','no'];os.environ['SO']='./libe2.so'
sys.path.insert(0,'.')
exec(open('lib2.py').read());import pickle
sys.path.insert(0,'k')
ROM='k/uni.gba';OW=0x8085e5d&~1
x=Emu(ROM);x.L.e_load(b'ow.st');x.run(5);OW=x.L.r32(0x30022c4)&~1
def boot(sav='evento.sav',n='k/r%d.sav'%os.getpid()):
    global e,L,OW
    open(n,'wb').write(open(sav,'rb').read());e=Emu(ROM);L=e.L;L.e_sav(n.encode());L.e_reset()
    for i in range(70):
        e.run(3,A if i>20 else ST);e.run(25)
        c=L.r32(0x30022c4)&~1
        if c==OW:break
    e.run(200)
    for _ in range(3):e.run(4,B);e.run(60)
def pos():s=L.r32(0x3005d8c);return L.r8(s+4),L.r8(s+5),L.r16(s),L.r16(s+2)
def warp(g,m,x,y,n=300):
    fisso()
    runscript(e,b'\x39'+bytes([g,m,255])+H(x)+H(y)+b'\x27\x6c\x02');e.run(n)
def fisso():
    s=L.r32(0x3005d90);L.w8(s+0x15,L.r8(s+0x15)|6)
