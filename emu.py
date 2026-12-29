import ctypes as C
from PIL import Image
class Emu:
    def __init__(s,rom):
        import shutil,os,tempfile
        d=tempfile.mkdtemp(dir=__import__('os').environ.get('SMERALDO','.')+'/');s.L=L=C.CDLL('./libe.so' if not os.environ.get('SO') else os.environ['SO']);f=d+'/g.gba';os.symlink(os.path.abspath(rom),f);L.e_fb.restype=C.c_void_p
        for n in('r8','r16','r32','e_pc'):getattr(L,n).restype=C.c_uint
        s.sz=L.e_open(f.encode());s.f=0
    def run(s,n,k=0):s.L.e_run(n,k);s.f+=n
    def tap(s,k,n=1,g=8):
        for _ in range(n):s.run(3,k);s.run(g)
    def img(s):
        b=C.string_at(s.L.e_fb(),240*160*s.sz)
        return Image.frombytes('RGBX',(240,160),b).convert('RGB') if s.sz==4 else Image.frombytes('RGB',(240,160),b,'raw','BGR;16')
A,B,SEL,ST,R,LF,U,D=1,2,4,8,16,32,64,128
def sheet(ims,p,c=6):
    o=Image.new('RGB',(c*244,((len(ims)+c-1)//c)*164))
    for i,m in enumerate(ims):o.paste(m,(i%c*244,i//c*164))
    o.save(p)
