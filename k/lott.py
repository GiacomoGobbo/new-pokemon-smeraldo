# lotta del robot: Pokemon robusto e, se si apre la squadra, sceglie un sostituto valido
def fight(e,ims,cap=16000,kill=True,**_):
    k=0;seen=False;L=e.L
    while k<cap:
        c=L.r32(0x30022c4)&~1;b=c in(0x8038420,0x8038424);seen|=b
        if seen and c==OW:break
        if b and L.r32(0x3005d04)==0x803be79 and k%30==0:
            for q in(1,3):
                if L.r16(BM+0x58*q+0x28)>1:L.w16(BM+0x58*q+0x28,1)
            for q in(0,2):
                o=BM+0x58*q
                if L.r16(o+0x28):L.w16(o+0x28,L.r16(o+0x2c));L.w32(o+0x4c,0) if 0 else None
                for z in(2,4,6,8,10):L.w16(o+z,900)
                for i in range(4):L.w16(o+12+2*i,(129,57,94,89)[(k//90+i)%4]);L.w8(o+0x24+i,20)
        key=1 if k%36<3 else 0
        if seen and not b:
            key=0
            if k%24<3:key=(128,1,1,128,1,2)[k//24%6]
        e.run(1,key);k+=1
    return k,seen,L.r8(OUT)
