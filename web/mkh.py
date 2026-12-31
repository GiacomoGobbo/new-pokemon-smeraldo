import gzip,base64,sys
s=open('pagina.html').read();js=open('mgba.js').read().replace('</script','<\\/script')
s=s.replace('/*MGBA*/',js,1).replace('/*ROM*/',base64.b64encode(gzip.compress(open(__import__('os').environ.get('ROM','../k/uni.gba'),'rb').read(),9,mtime=0)).decode(),1)
s=s.replace('/*PEER*/',open('pj/node_modules/peerjs/dist/peerjs.min.js').read().replace('</script','<\\/script').replace('//# sourceMappingURL','//'),1)
s=s.replace('/*MAPPE*/',open('../k/mappe.json').read().replace('<','\\u003c'),1)
open('New Pokemon Smeraldo Online.html','w').write(s);print(len(s)/1e6,'MB')
