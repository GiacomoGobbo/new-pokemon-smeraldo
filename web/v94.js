// 2 contro 2 dal menu, in una lobby da quattro (come v9.js)
const h=require('./lib.js');const {zz}=h;(async()=>{const N=4;const {b,P}=await h.apri(N);await Promise.all(P.map(h.campo));
const fps=async()=>(await Promise.all(P.map(p=>p.evaluate(async()=>{const a=conta,t=performance.now();await new Promise(r=>setTimeout(r,2000));return Math.round((conta-a)/(performance.now()-t)*1000)})))).join(' ');
await P[0].evaluate(()=>crea());await zz(3000);const c=await P[0].evaluate(()=>L.codice);await P[1].evaluate(c=>{entra(c)},c);await zz(3500);
await P[1].click('#vel button[data-v="2"]');console.log('ospite tocca x2:',await P[1].textContent('#avviso'),'| fps',await fps());
await P[0].click('#vel button[data-v="3"]');await zz(500);console.log('chi ospita x3 fps',await fps(),'|',await P[1].textContent('#avviso'));
await P[2].evaluate(c=>{entra(c)},c);await zz(1500);await P[3].evaluate(c=>{entra(c)},c);await zz(4000);console.log('terzo entra dopo, fps',await fps(),'vel nel gioco',await Promise.all(P.map(p=>p.evaluate(()=>m._r8(0x203f740)))));await P[2].screenshot({path:'v9_4a.png'});
await P[0].click('#vel button[data-v="2"]');await zz(500);console.log('x2',await fps());
// 2 contro 1 vero, a x2, dal menu: squadre del salvataggio
await h.k(P[1],'ArrowLeft',250,200);await h.k(P[0],'ArrowLeft',150,400);
const nb=()=>Promise.all(P.map(p=>p.evaluate(()=>m._r8(0x203d000+0x23b6))));
await h.k(P[0],'x',60,1200);await h.scatta(P,'v9_4b.png');for(let i=0;i<6;i++)await h.k(P[0],'ArrowDown',40,120);await h.k(P[0],'x',60,1200);for(let i=0;i<14&&!(await nb()).every(x=>x);i++){await h.k(P[1],'x',60,250);await h.k(P[2],'x',60,250);await h.k(P[3],'x',60,250)}
await zz(2500);console.log('in lotta',await nb());await h.scatta(P,'v9_4c.png');
const T=['x','x','x','x','x','ArrowDown','z','ArrowRight'];let t0=Date.now(),mo=new Set();while(Date.now()-t0<+(process.env.MS||35000)){await Promise.all(P.map(p=>h.k(p,T[Math.random()*T.length|0],50,90)));mo.add(await P[0].evaluate(()=>r32(0x2024214)))}
await h.scatta(P,'v9_4d.png');console.log('ancora in lotta',await nb(),'istruzioni diverse viste',mo.size);await P[1].evaluate(()=>lascia());await zz(3000);console.log('1 esce: lotta annullata',await nb());await P[1].click('#vel button[data-v="3"]');await zz(300);console.log('fuori lobby',await fps());await b.close()})().catch(e=>console.log('ERR',e.message))
