s=open(__import__('os').environ.get('SMERALDO','.')+'/k/pb.py').read().replace("prese=j%4==0","prese=True").replace("inizio(150,70)","inizio(19,5)").replace("L.w16(BM+0x28,L.r16","0 and L.w16(BM+0x28,L.r16")
exec(s)
