# aggiunge ELECTIVIRE (immagini fornite dall'utente) a una ROM gia' modificata: elv.py entrata uscita
import sys,struct
from PIL import Image
src=open('build.py').read();ROM_='rom/Pokemon - Versione Smeraldo (Italy).gba'
IMG=['ev_f','ev_fs','ev_b','ev_bs','mm_f','mm_fs','mm_b','mm_bs']   # sprite/<nome>.png, non inclusi
inp,out=sys.argv[1:3]
r=bytearray(open(inp,'rb').read());base=bytes(r)
from keystone import *
ks=Ks(KS_ARCH_ARM,KS_MODE_THUMB);asm=lambda s,a:bytes(ks.asm(s,a)[0]);h=bytes.fromhex;FREE=0x8e40000
exec(src[src.index("w=lambda o:"):src.index("cur=FREE")])
cur=len(r)
while r[cur-1]==255:cur-=1
cur=(cur+0x40)&~15
exec(src[src.index("def add("):src.index("MZ,RG=")])
exec(src[src.index("M={' ':0"):src.index("# Pok")])
NEW=[(255,390,'ev','ELECTIVIRE',125,50,(75,123,67,95,95,85,13,13,30,243),3<<2,'FOLGORE',18,1386,'Accumula energia nelle due antenne.\nSe le appoggia al nemico, libera\nuna scarica fortissima.'),
 (256,391,'mm','MAGMORTAR',126,50,(75,95,67,83,125,95,10,10,30,243),3<<8,'CANNONE',16,680,'Vive nei crateri dei vulcani. Dalle\nbraccia lancia sfere di fuoco che\nfondono anche la roccia.')]
org=open(ROM_,'rb').read();bw=lambda o:struct.unpack_from('<I',org,o)[0];hw=lambda o:struct.unpack_from('<H',org,o)[0]
# tabella del Pokedex: 393 voci (0-392), l'ultima vuota
ref=[i for i in range(0,0x1db000,4) if 0x8568c80<=bw(i)<0x8568ca0];ND=min(w(i) for i in ref)-0x8000000
t=bytearray(r[ND:ND+32*391]);ign=bytes(t[32*390:]);assert ign.startswith(T('IGNOTO'));t+=ign*2
for sp,n,im,nome_,frm,lv,bs,ev,cat,al_,kg,tx in NEW:
    assert struct.unpack_from('<H',r,0x31d682+2*(sp-1))[0]==n
    print(nome_,species(sp,'sprite/'+im+'_f.png','sprite/'+im+'_fs.png','sprite/'+im+'_b.png','sprite/'+im+'_bs.png',nome_,frm))
    o=0x31fdcc+28*sp;r[o:o+10]=bytes(bs);W(o+10,'H',ev);q=0x324d1c+40*frm;assert w(q)==0;W(q,'HHHH',4,lv,sp,0)
    c=T(cat);t[32*n:32*n+32]=(c+bytes(12-len(c))+struct.pack('<HHIHhHhHH',al_,kg,add(T(tx),1),0,256,0,256,0,0))[:32]
nd=add(bytes(t))-0x8000000
for i in ref:W(i,'I',nd+0x8000000+bw(i)-0x8568c80)
# elenco: 392 posizioni (8 in piu' dell'originale nella struttura)
A0,A1=0xba000,0xc3000;c1=c2=c3=0
for o in range(A0,A1,4):
    v=bw(o)
    if 0x608<=v<=0x65c or v==0x664:
        if any(hw(k)>>11==9 and ((k+4)&~3)+(hw(k)&255)*4==o for k in range(max(A0,o-0x404),o,2)):assert w(o)==v+16;W(o,'I',v+32);c1+=1
    elif v==385:assert w(o)==389;W(o,'I',391);c3+=1
for o in range(A0,A1,2):
    if hw(o)>>11==4:
        rd_=hw(o)>>8&7
        for k in(o+2,o+4):
            c=hw(k);sft=c>>6&31
            if c>>11==0 and sft and c&7==rd_==(c>>3&7):
                v=(hw(o)&255)<<sft
                if 0x608<=v<=0x65c:assert 32>>sft<<sft==32 and (hw(o)&255)+(32>>sft)<256;W(o,'H',hw(o)+(32>>sft));c2+=1
                break
assert struct.unpack_from('<H',r,0xbc942)[0]==0x21c3;W(0xbc942,'H',0x21c4);print('campi',c1,c2,'limiti',c3)
rd=lambda o,n:list(struct.unpack_from('<%dH'%n,r,o))
nat={s:rd(0x31d682+2*(s-1),1)[0] for s in range(1,412)};inv={v:k for k,v in nat.items()}
nome=lambda d:bytes(r[0x317f8c+11*inv[d]:0x317f8c+11*inv[d]+11]);N2=(390,391)
al=[d for d in rd(0x5593e8,411) if d not in N2];assert len(al)==409
for d in N2:k=max(i for i,x in enumerate(al) if x<392 and nome(x)<nome(d));al.insert(k+1,d)
W(0x5593e8,'411H',*al)
hh=lambda d:struct.unpack_from('<HH',r,nd+32*d+12)
for refs,fld in(((0xbcc28,0xbccc4),1),((0xbcd50,0xbce4c),0)):
    l=rd(w(refs[0])-0x8000000,390);assert l.pop()==390
    for d in N2:k=next((i for i,x in enumerate(l) if hh(x)[fld]>hh(d)[fld]),len(l));l.insert(k,d)
    l.append(392);na=add(struct.pack('<392H',*l))
    for q in refs:W(q,'I',na)
# verso: quello di Electabuzz
a=src.index("cr=asm(");e=src.index("put(0x806d514");cs=src[a:e].replace("n: ldr r1,=275","n: cmp r0,#254; bne v; movs r0,#124; b e\n v: cmp r0,#255; bne u; movs r0,#125; b e\n u: ldr r1,=275")
old=w(0x6d518-0+0) if 0 else None
exec(cs.replace("r[FREE-0x8000000+0x200:FREE-0x8000000+0x200+len(cr)]=cr","assert len(cr)<0x200;r[FREE-0x8000000+0x200:FREE-0x8000000+0x200+len(cr)]=cr"))
assert all(x==255 for x in base[FREE-0x8000000+0x200+len(cr):FREE-0x8000000+0x400])
open(out,'wb').write(r);print(out,hex(cur))
