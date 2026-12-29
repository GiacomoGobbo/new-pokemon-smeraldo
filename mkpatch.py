import struct
from keystone import *
ROM='rom/Pokemon - Versione Smeraldo (Italy).gba'
r=bytearray(open(ROM,'rb').read());ks=Ks(KS_ARCH_ARM,KS_MODE_THUMB)
def asm(s,a):return bytes(ks.asm(s,a)[0])
def put(a,old,new):
    o=a-0x8000000;assert r[o:o+len(old)]==old,(hex(a),r[o:o+len(old)].hex());r[o:o+len(new)]=new
h=bytes.fromhex
FREE=0x8e40000;assert all(b==255 for b in r[FREE-0x8000000:FREE-0x8000000+0x400])
# 1 lampeggi prima della lotta: 3 -> 1, dissolvenza piu' rapida
put(0x8145d0a,h('0220'),h('0420'));put(0x8145d12,h('0322'),h('0122'));put(0x8145d14,h('0223'),h('0423'))
# 2 effetto di transizione: un passo in piu' per fotogramma
B=asm('''lsls r0,r0,#24; lsrs r0,r0,#24; cmp r0,#0xff; beq done
 lsls r1,r0,#2; adds r1,r1,r0; lsls r1,r1,#3; ldr r2,=0x3005e00; ldr r1,[r1,r2]; bl call; b out
 done: movs r0,#1; strh r0,[r4,#0x26]
 out: ldr r1,=0x8145cdd; bx r1
 call: bx r1
 .ltorg''',FREE)
r[FREE-0x8000000:FREE-0x8000000+len(B)]=B
put(0x8145cd0,h('0006000e'),h('00490847')+struct.pack('<I',FREE|1))
# 3 lotta: scorrimento iniziale e animazioni a velocita' doppia
F2=FREE+0x100
C=asm('''ldr r0,=0x20383fd; ldrb r0,[r0]; cmp r0,#0; bne fast
 ldr r0,=0x3005d04; ldr r0,[r0]; ldr r1,=0x803af85; cmp r0,r1; beq fast
 ldr r0,=0x20243fc; ldrb r0,[r0]; lsls r0,r0,#31; beq norm
 fast: ldr r0,=0x80069c1; bl call; ldr r0,=0x80a9121; bl call
 norm: ldr r0,=0x80069c1; bl call; ldr r0,=0x8006a0d; bl call
 ldr r0,=0x8038431; bx r0
 call: bx r0
 .ltorg''',F2)
r[F2-0x8000000:F2-0x8000000+len(C)]=C
put(0x8038428,bytes(r[0x38428:0x38430]),h('00480047')+struct.pack('<I',F2|1))
# 4 attese negli script delle animazioni dimezzate: lsrs r0,#1; strb r0,[r3]
put(0x80a3f6a,h('18700006'),h('40081870'))
# 5 pause fra i colpi dimezzate
put(0x804b5be,h('0130'),h('0230'))
open('fast.gba','wb').write(r);print('ok',len(B),len(C))
