// mappa dei giocatori: 4 persone in posti diversi (Albanova, percorso 119, Biancavilla, Primisola); computer oppure TEL=1 telefono
const h=require('./lib.js');const {zz}=h;const D=process.env.SMERALDO+'/k/sm_';(async()=>{const T=process.env.TEL;
const {b,P}=await h.apri(4,Object.assign({sav:['a','b','c','d'].map(x=>D+x+'.sav')},T?{viewport:process.env.ORI?{width:800,height:370}:{width:393,height:750},hasTouch:true,isMobile:true,deviceScaleFactor:2}:{viewport:{width:900,height:640}}));await Promise.all(P.map(h.campo));
const st=()=>Promise.all(P.map(p=>p.evaluate(()=>({n:$('mappa').hidden,t:$('mappa').querySelector('ul').innerText.replace(/\n/g,' '),g:!MP.d?[]:giocatoriDove().map(g=>[g.i,g.r,g.r>=0?g.x.toFixed(1)+','+g.y.toFixed(1):'',g.luogo].join('/'))}))));
console.log('fuori lobby nascosta',(await st()).map(x=>x.n));
await P[0].evaluate(()=>crea());await zz(3000);const c=await P[0].evaluate(()=>L.codice);for(let i=1;i<4;i++){await P[i].evaluate(c=>{entra(c)},c);await zz(2500)}await zz(2500);
for(const x of await st())console.log(JSON.stringify(x));const n=(T?'mpt':'mp')+(process.env.ORI||'');await h.scatta(P,n+'1.png');
for(const p of P)await p.click('#mappa canvas');await zz(600);for(const x of await st())console.log('grande',x.t);await h.scatta(P,n+'2.png');
await P[0].click('#mappa li:nth-child(4)');await zz(400);await P[0].screenshot({path:n+'3.png'});
await P[1].click('#mappa canvas');const g0=(await st())[0].g[2];await h.k(P[1],'ArrowDown',900,500);await h.k(P[1],'ArrowLeft',700,500);console.log('il 2 cammina: visto da 1',(await st())[0].g.join(' '),'| visto da 2',(await st())[1].g[0]);
await h.k(P[1],'Enter',60,600);await P[1].screenshot({path:n+'4.png'});await h.k(P[1],'z',60,300);
await P[2].click('#bmappa');await zz(400);console.log('spenta',(await st())[2].n);await P[2].click('#bmappa');await zz(400);console.log('riaccesa',!(await st())[2].n);
const f=await P[0].evaluate(async()=>{const a=conta,t=performance.now();await new Promise(r=>setTimeout(r,2000));return((conta-a)/(performance.now()-t)*1000).toFixed(1)});console.log('fps',f);
await P[3].evaluate(()=>lascia());await zz(1500);console.log('esce il 4: visti da 1',(await st())[0].g.length,'nascosta a 4',(await st())[3].n);await b.close()})()
