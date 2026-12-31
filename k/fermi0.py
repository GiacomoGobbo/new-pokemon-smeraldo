from kb import *
import json
G={(g,m):h for g,m,h in maps(F)};l=[]
for k,h in G.items():
    e=F.u32(h+4);o=F.u32(e+4)
    for i in range(F.u8(e)):
        q=o+24*i;l.append((*k,i+1,F.u8(q+1),F.u8(q+9),F.u16(q+4),F.u16(q+6)))
print(len(l));json.dump([x for x in l if x[5]<1000 and x[6]<1000 and x[0]>0],open('fermi.json','w'))
