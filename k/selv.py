from kb import *
import struct
d=open('../'+__import__('os').environ['ROM'],'rb').read();import pickle
E.d=bytearray(d);a=None
for x in range(0,1):pass
r=E.u32  # tabella: dal codice (era 0x854fa8c)
import sys;sys.path.insert(0,'../net')
o=open('uni_19.gba','rb').read();b=open('../base.gba','rb').read() if 0 else None
# cerca la tabella: sequenza (34+,m,0,0)
import re
n=0;bad=[]
i=0x1000000
for m in re.finditer(b'\\x25\\x29\\0\\0',o[i:]):
    p=i+m.start()
    if all(v==0 or 0x9000000<=v<0xa000000 for v in struct.unpack_from('<4I',o,p+4)):
        while o[p-20]>=34 and o[p-20]<80 and o[p-18:p-16]==b'\0\0':p-=20
        print('prima mappa',o[p],o[p+1])
        while not(o[p]==0xff and o[p+1]==0xff):
            for j,c in enumerate((12,5,5,10)):
                q=struct.unpack_from('<I',o,p+4+4*j)[0]
                if q:
                    q&=0x1ffffff;rt=o[q];l=struct.unpack_from('<I',o,q+4)[0]&0x1ffffff
                    for z in range(c):
                        lo,hi,sp=struct.unpack_from('<BBH',o,l+4*z);n+=1
                        if not(0<lo<=hi<=100 and 0<sp<412 and not 252<=sp<=276) or rt>200 or rt==0:bad.append((o[p],o[p+1],j,z,lo,hi,sp,rt))
            p+=20
        break
print('incontri controllati',n,'sbagliati',bad[:20],len(bad))
