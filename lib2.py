src=open('t_ev.py').read();exec(src[:src.index("if sys.argv[1]=='evo'")])
OUT=0x202433a;CT=0x20242d6;FRE=0x203fe00
def runscript(e,sc):
    for i,x in enumerate(sc):e.L.w8(FRE+i,x)
    e.L.e_call(0x8098f0c,0x80008b0,0x80008d2,FRE,0,0,0)
def flag(e,f):return e.L.r8(e.L.r32(0x3005d8c)+0x1270+f//8)>>(f%8)&1
def inbat(e):return e.L.r32(0x30022c0+4)&~1 in(0x8038420,0x8038424)
def fight(e,ims,cap=16000,kill=True,shots=20,every=350,key=A,moves=(129,89)):
    # vince premendo A: porta a 1 PS gli avversari quando tocca al giocatore
    k=0;seen=False;L=e.L
    while k<cap:
        c=L.r32(0x30022c4)&~1
        b=c in(0x8038420,0x8038424)
        if b:seen=True
        if seen and not b and k%20==0 and L.r32(0x30022c0)!=0x8039ef5 and c not in(0,) and L.r8(OUT) and L.r32(0x3005d04)==0x803be79 or (seen and OW and c==OW):break
        if b and kill and L.r32(0x3005d04)==0x803be79 and k%30==0:
            for q in(1,3):
                if L.r16(BM+0x58*q+0x28)>1:L.w16(BM+0x58*q+0x28,1)
            for q in(0,2):
                for i in range(4):L.w16(BM+0x58*q+12+2*i,moves[0]);L.w8(BM+0x58*q+0x24+i,20)
        e.run(1,key if k%36<3 else 0);k+=1
        if ims is not None and k%every==0 and len(ims)<shots:ims.append(e.img())
    return k,seen,L.r8(OUT)
OW=None
