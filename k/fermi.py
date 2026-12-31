# personaggi che muovono i passi stando fermi: FET=i/n
import os,json,collections
exec(open(os.environ['SMERALDO']+'/k/lib3.py').read().replace("ROM='k/uni.gba'","ROM=os.environ.get('ROM','k/uni.gba')"))
boot();a_,b_=map(int,os.environ['FET'].split('/'));Q=[tuple(q) for q in json.load(open('k/fermi.json'))][a_::b_]
visti=set();ris=collections.defaultdict(list);tot=0
for g,m,i,gx,mt,x,y in Q:
    if (g,m,i) in visti:continue
    warp(g+34,m,x,y+1,170);st={}
    for f in range(150):
        e.run(1)
        for o in range(16):
            p=0x2037350+36*o
            if not L.r8(p)&1 or L.r8(p+8)>=200:continue
            s=0x2020630+0x44*L.r8(p+4);d=st.setdefault((L.r8(p+8),L.r8(p+5),L.r8(p+6)),[set(),set(),set()]);d[0].add(L.r32(p+16));d[1].add(L.r8(s+0x2a));d[2].add(L.r16(s+4)&0x3ff if 0 else (L.r8(s+0x2a),L.r8(s+0x2b)))
    if L.r32(0x30022c4)&~1!=OW:print('?',g,m,x,y);continue
    for (lid,gg,mm),d in st.items():
        if (g,m,lid) in visti:continue
        visti.add((g,m,lid));tot+=1
        if len(d[0])==1 and len(d[2])>1 and (max(d[1])>3 and any(c==0 for n,c in d[2] if n>3) or len(d[1])==1):ris[gg,mm].append(((g,m,lid),sorted(d[2])[:6]))
print('visti',tot)
for k,v in sorted(ris.items()):print('  gfx %d mov %#x'%k,len(v),v[:4])
