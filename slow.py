exec(open('build.py').read())
# il byte +0x1A della struttura per battler e' usato altrove?
hw=lambda o:struct.unpack_from('<H',base,o)[0];us=[]
i=base.find(p(0x20242bc))
while 0<=i<0x1db000:
    for o in range(max(0,i-0x300),i,2):
        if hw(o)>>12==7 and (hw(o)>>6&31) in(0x1a,0x1b):us.append(hex(o))
    i=base.find(p(0x20242bc),i+1)
i=base.find(p(0x20242d6));print('accessi diretti',hex(i) if i<0x1db000 else 'no','possibili accessi',sorted(set(us)))
Z=(cur+3)&~3;ZA=Z+0x8000000
code=f'''
A: push {{r5,r6,r7}}
 adds r5,r0,#0; ldrh r6,[r5,#2]; adds r4,r5,#0; adds r4,#0x20; ldrb r4,[r4]; cmp r4,#76; bne Ago
 ldr r4,[sp,#28]; lsls r4,r4,#24; lsrs r4,r4,#24; movs r7,#28; muls r4,r7,r4; ldr r7,=0x20242d6; ldrb r4,[r7,r4]; cmp r4,#5; bhi Ago
 lsrs r4,r6,#1; strh r4,[r5,#2]
Ago: sub sp,#16
 ldr r4,[sp,#36]; str r4,[sp]; ldr r4,[sp,#40]; str r4,[sp,#4]; ldr r4,[sp,#44]; str r4,[sp,#8]; ldr r4,[sp,#48]; str r4,[sp,#12]
 bl oA; add sp,#16; strh r6,[r5,#2]
ret: pop {{r5,r6,r7}}; pop {{r4}}; pop {{r1}}; bx r1
oA: push {{r4,r5,r6,r7,lr}}; mov r7,sl; mov r6,sb; mov r5,r8; push {{r5,r6,r7}}; sub sp,#0x30; ldr r4,=0x806958d; bx r4
H: lsls r0,r0,#24; lsrs r0,r0,#24; movs r1,#28; muls r1,r0,r1; ldr r2,=0x20242d6; ldrb r3,[r2,r1]; movs r1,#0x58; muls r1,r0,r1; ldr r2,=0x2024084; adds r1,r1,r2
 ldrh r0,[r1,#6]; adds r2,r1,#0; adds r2,#0x20; ldrb r2,[r2]; cmp r2,#76; bne Hx; cmp r3,#5; bhi Hx; lsrs r2,r0,#1; strh r2,[r1,#6]
Hx: bx lr
U: lsls r0,r0,#24; lsrs r0,r0,#24; movs r2,#0x58; muls r0,r2,r0; ldr r2,=0x2024084; adds r0,r0,r2; strh r1,[r0,#6]; bx lr
B: push {{r5,r6,r7}}; push {{r0,r1,r2}}
 bl H; adds r5,r0,#0; ldr r0,[sp,#4]; bl H; adds r6,r0,#0
 ldr r0,[sp]; ldr r1,[sp,#4]; ldr r2,[sp,#8]; bl oB; adds r7,r0,#0
 ldr r0,[sp,#4]; adds r1,r6,#0; bl U; ldr r0,[sp]; adds r1,r5,#0; bl U
 add sp,#12; adds r0,r7,#0; b ret
oB: push {{r4,r5,r6,r7,lr}}; mov r7,sl; mov r6,sb; mov r5,r8; push {{r5,r6,r7}}; sub sp,#0xc; ldr r4,=0x803cf21; bx r4
C: push {{r5,r6,r7}}; lsls r1,r0,#24; bne Cgo; ldr r1,=0x20242d6; movs r2,#4
Cl: ldrb r3,[r1]; cmp r3,#250; bhi Cn; adds r3,#1; strb r3,[r1]
Cn: adds r1,#28; subs r2,#1; bne Cl
Cgo: bl oC; b ret
oC: push {{r4,r5,r6,r7,lr}}; mov r7,sl; mov r6,sb; mov r5,r8; push {{r5,r6,r7}}; lsls r0,r0,#24; ldr r4,=0x803d591; bx r4
.ltorg'''
X=asm(code,ZA);assert add(X)==ZA
def where(lbl):# indirizzo etichetta: assembla un salto di prova
    t=asm(code.replace('.ltorg','.ltorg')+f'\n.word {lbl}',ZA);return struct.unpack('<I',t[-4:])[0]|1
import re
def off(lbl):
    head=code[:code.index('\n'+lbl+':')+1];return ZA+len(asm(head.replace('=0x','=0x') if 0 else re.sub(r'bl? ?\w+$','',head) ,ZA)) if 0 else None
# etichette: cerco i prologhi noti in ordine
pat=h('e0b4');L3=[i for i in range(0,len(X),2) if X[i:i+2]==pat];assert len(L3)==6,L3;L3=L3[0::2]
for tgt,l in zip((0x8069580,0x803cf14,0x803d584),L3):
    put(tgt,h('f0b557464e464546e0b4'),h('10b5014c2047c046')+p(ZA+l|1))
a=0x31b0db+13*76;n=T('LENTOINIZIO');r[a:a+13]=n+bytes(13-len(n))
M['5']=0xA6;W(0x31b4d4+4*76,'I',add(T('Parte lento per 5 turni.'),1))
o=B_+28*RG;r[o+22:o+24]=bytes([76,0])
# ---- Pokédex: elenco da 386 a 390 posizioni
A0,A1=0xba000,0xc3000;nl=nm=n5=0
bw=lambda o:struct.unpack_from('<I',base,o)[0]
for o in range(A0,A1,4):
    v=bw(o)
    if 0x608<=v<=0x65c or v==0x664:
        used=any(hw(k)>>11==9 and ((k+4)&~3)+(hw(k)&255)*4==o for k in range(max(A0,o-0x404),o,2))
        if used:W(o,'I',v+16);nl+=1
    elif v==385:W(o,'I',389);n5+=1
for o in range(A0,A1,2):
    if hw(o)>>11==4:
        rd=hw(o)>>8&7
        for k in(o+2,o+4):
            c=hw(k);sft=c>>6&31
            if c>>11==0 and sft and c&7==rd==(c>>3&7):
                v=(hw(o)&255)<<sft
                if 0x608<=v<=0x65c:
                    assert 16>>sft<<sft==16;W(o,'H',hw(o)+(16>>sft));nm+=1
                break
assert hw(0xbc942)==0x21c1;W(0xbc942,'H',0x21c3)
print('campi spostati',nl,nm,'limiti',n5)
rd16=lambda o,n:list(struct.unpack_from('<%dH'%n,base,o))
nat={sp:struct.unpack_from('<H',base,0x31d682+2*(sp-1))[0] for sp in range(1,412)};inv={v:k for k,v in nat.items()}
nome=lambda d:bytes(r[0x317f8c+11*inv[d]:0x317f8c+11*inv[d]+11])
al=[d for d in rd16(0x5593e8,411) if d not in(387,388,389)]
for d in(387,388,389):
    k=max(i for i,x in enumerate(al) if x<387 and nome(x)<nome(d));al.insert(k+1,d)
W(0x5593e8,'411H',*al)
nd=ND-0x8000000;hh=lambda d:struct.unpack_from('<HH',r,nd+32*d+12)
for tb,fld,refs in((0x55971e,1,(0xbcc28,0xbccc4)),(0x559a22,0,(0xbcd50,0xbce4c))):
    l=rd16(tb,386)
    for d in(387,388,389):
        k=next((i for i,x in enumerate(l) if hh(x)[fld]>hh(d)[fld]),len(l));l.insert(k,d)
    l.append(390);na=add(struct.pack('<390H',*l))
    for q in refs:assert bw(q)==tb+0x8000000;W(q,'I',na)
r[B_+28*RG+25]=r[B_+28*RG+25]&0x80|8 # colore: bianco
print('codice',hex(ZA),len(X),'fine',hex(cur));open('slow.gba','wb').write(r)
