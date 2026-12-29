import subprocess
def animazioni():
    # tabella, tessere in VRAM, byte, periodo, fase, fotogrammi (da Rosso Fuoco)
    L=[(0x83a487c,0x6003a00,0x240,8,0,8),(0x83a365c,0x6003400,0x600,16,1,8),(0x83a0668,0x6003f80,0x80,16,2,5),
       (0x83a4dbc,0x6005d00,0x100,12,0,5),(0x83a51f0,0x6007a00,0x100,10,0,4),(0x83a5600,0x6007000,0x100,16,0,4),(0x83a57d0,0x6006e00,0xe0,2,0,2),(0x83a5958,0x6005c60,0x80,16,0,4)]
    b=b'';C={}
    for t,d,z,p,f,n in L:
        fr=[]
        for i in range(n):
            a=F.u32(t+4*i);assert F.p(a),(hex(t),i)
            fr.append(C.setdefault((a,z),0) or add(F.b(a,z)));C[a,z]=fr[-1]
        b+=W(add(W(*fr)),d)+H(z)+bytes([p,f,n,0,0,0])
    at=add(b);al(16);base=kb.cur
    subprocess.check_call(['arm-none-eabi-gcc','-mthumb','-mcpu=arm7tdmi','-O2','-ffreestanding','-nostdlib','-Wl,-Ttext=%#x'%base,'-Wl,-e,i0','-Wl,--no-warn-rwx-segments','-Wl,--defsym=anim=%#x'%at,'acqua.c','-o','acqua.elf'])
    subprocess.check_call(['arm-none-eabi-objcopy','-O','binary','-j','.text','-j','.rodata','acqua.elf','acqua.bin']);assert add(open('acqua.bin','rb').read())==base
    s={l.split()[2]:int(l.split()[0],16) for l in subprocess.check_output(['arm-none-eabi-nm','acqua.elf'],text=True).splitlines()}
    CB={0x80700a5:'i0',0x8070129:'i3',0x80701a1:'i4',0x8070205:'i5',0x807026d:'i6',0x80702d1:'i7'};n=0
    for k,a in kb.TS.items():
        c=F.u32((k[1] if isinstance(k,tuple) else k)+0x10)
        if c:pw(a+20,s[CB[c]]|1);n+=1
    print('animazioni su',n,'set di tessere')
