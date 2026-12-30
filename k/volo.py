import subprocess,rm5
RL=[0x83e974c,0x83e99e0,0x83e9c74,0x83e9f08];sr=bytearray(256);tabs=W(0,0,0,0);SEC=Counter()
for i in range(4):
    lay=bytearray(b'\xd5'*420)
    for l in(1,0):
        for y in range(15):
            for x in range(22):
                c=F.u8(RL[i]+330*l+22*y+x)
                if c!=0xc5:
                    sr[c]=i+1
                    lay[28*y+x+3]=c
    t,m,p=rm5.enc8(rm5.conv(i));tabs+=W(add(rm5.lzc(t)),add(rm5.lzc(m)),add(H(*p)),add(bytes(lay)))
for c in range(0x58,0xc5):
    if not sr[c]:sr[c]=1 if c<0x8f else 2
    x,y,w_,h_=[F.u16(a+4*(c-0x58)+2*j) for a in(0x83e911c,0x83e9434) for j in(0,1)]
    if x<22 and y<15 and E.u32(0x859dee8+8*c)&0xffff==0:E.d[(0x859dee8+8*c)&0x1ffffff:][:0];E.d[0x59dee8+8*c:0x59dee8+8*c+4]=bytes([x+3,y,max(1,w_),max(1,h_)])
fi=bytearray(256);db=b''
RD={11:0x63,12:0x64}
for i,(g,m,x,y) in enumerate(heal):
    c=RD.get(i,F.u8(G[g,m]+20));fi[c]=i+1;db+=bytes([KB(g),m])+H(x,y)+bytes([c,sr[c]])
print('volo',[(txt(E,E.u32(0x859dee8+8*b[6]+4),16),b[7],tuple(E.b(0x859dee8+8*b[6],2))) for b in(db[8*i:8*i+8] for i in range(20))])
exec(open('nomi.py').read())
sy=dict(nomi=NOMI,tabs=add(tabs),secreg=add(bytes(sr)),flyidx=add(bytes(fi)),dst=add(db),ndst=add(bytes([20])),hoenn_lay=0x859d330)
al(16);base=kb.cur
subprocess.check_call(['arm-none-eabi-gcc','-mthumb','-mcpu=arm7tdmi','-O2','-ffreestanding','-fno-builtin','-fno-tree-loop-distribute-patterns','-nostdlib','-Wl,-Ttext=%#x'%base,'-Wl,-e,h_load','-Wl,--no-warn-rwx-segments']+['-Wl,--defsym=%s=%#x'%t for t in sy.items()]+['fly.c','-o','fly.elf'])
subprocess.check_call(['arm-none-eabi-objcopy','-O','binary','-j','.text','-j','.rodata','fly.elf','fly.bin']);assert add(open('fly.bin','rb').read())==base
S_={l.split()[2]:int(l.split()[0],16) for l in subprocess.check_output(['arm-none-eabi-nm','fly.elf'],text=True).splitlines()}
def hook(a,n,r=3):
    assert a%4==0;E.d[a&0x1ffffff:(a&0x1ffffff)+8]=H(0x4800|r<<8,0x4700|r<<3)+W(S_[n]|1)
for a,n in((0x81229c0,'h_load'),(0x8123968,'h_type'),(0x812347c,'c_sec'),(0x8123aac,'c_dexsec'),(0x8122998,'c_dexinit'),(0x81246e4,'h_icons'),(0x81247f4,'h_out'),(0x8124974,'h_input'),(0x8124a68,'h_go'),(0x81c9acc,'h_opz'),(0x81c7960,'h_testa')):hook(a,n)
q=[x for x in E.refs(0x85e547c) if 0x8124400<x<0x8124500];print('testo',txt(E,0x85e547c,40),[hex(x) for x in q]);pw(q[0],T('SELECT: regione'))
