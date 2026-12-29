const h=require('./lib.js');(async()=>{const {b,P}=await h.apri(5);await Promise.all(P.map(h.campo));const A=P[0];await A.evaluate(()=>crea());await h.zz(2500);const c=await A.evaluate(()=>L.codice);
for(let i=1;i<4;i++){await P[i].evaluate(c=>entra(c),c);await h.zz(2500)}await P[4].evaluate(c=>{window.E=[];const f=esito;esito=(a,b)=>{E.push([a,b]);f(a,b)};entra(c)},c);await h.zz(4000);
console.log('quinto',await P[4].evaluate(()=>[E,L.modo]));await P[4].evaluate(()=>{E=[];entra('AAAAAA')});await h.zz(7000);console.log('codice sbagliato',await P[4].evaluate(()=>[E,L.modo]));
for(let i=0;i<4;i++)console.log(i,await P[i].evaluate(()=>[L.id,giocatori(),[0,1,2,3].map(q=>m._r8(0x203d000+0x2010+0xa8*q+0x83))]));
await h.k(P[1],'ArrowLeft',700,100);await h.k(P[2],'ArrowLeft',400,100);await h.k(P[2],'ArrowDown',300,100);await h.k(P[3],'ArrowLeft',300,100);await h.zz(1500);await h.scatta(P.slice(0,4),'b5.png');await b.close()})()
