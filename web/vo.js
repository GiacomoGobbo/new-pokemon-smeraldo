const h=require('./lib.js');const {zz}=h;const C=process.env.C;const FK=['--use-fake-device-for-media-stream','--use-fake-ui-for-media-stream'];
(async()=>{const N=C=='tre'?3:2;const o={args:C=='nega'?['--use-fake-device-for-media-stream','--deny-permission-prompts']:FK};if(C=='vecchio')o.file=[null,'file://'+__dirname+'/v5/v5.html'];
if(C=='nomic')o.init=()=>{Object.defineProperty(navigator,'mediaDevices',{value:undefined})};
const {b,P}=await h.apri(N,o);await Promise.all(P.map(h.campo));
// cosa si sente: livello massimo di ciascuna voce ricevuta in 1,5 s
const ode=async j=>P[j].evaluate(async()=>{const R={};const A=[...V.cl.values()].map(v=>{if(!v.audio)return [v.i,null];const s=ac.createMediaStreamSource(v.audio.srcObject),a=ac.createAnalyser();a.fftSize=2048;s.connect(a);return [v.i,a]});for(let k=0;k<30;k++){await new Promise(r=>setTimeout(r,50));for(const[i,a]of A){if(!a){R[i]='-';continue}const d=new Float32Array(2048);a.getFloatTimeDomainData(d);R[i]=Math.max(R[i]||0,...d.map(Math.abs))}}for(const i in R)if(R[i]!=='-')R[i]=+R[i].toFixed(3);return JSON.stringify(R)+' riprod '+[...V.cl.values()].map(v=>v.audio?!v.audio.paused&&!v.audio.muted:'-')});
const tutti=async t=>console.log(C,t,(await Promise.all(P.map((_,j)=>j&&C=='vecchio'?'v5':ode(j)))).join('  |  '));
await P[0].evaluate(()=>crea());await zz(3000);const c=await P[0].evaluate(()=>L.codice);for(let j=1;j<N;j++){await P[j].evaluate(c=>{entra(c)},c);for(let i=0;i<40&&!(await P[j].evaluate(()=>L.dentro));i++)await zz(200)}
await zz(5000);console.log(C,'dentro',await Promise.all(P.map(p=>p.evaluate(()=>[L.dentro,L.id,giocatori()].join()))));await tutti('microfoni spenti');
await P[0].click('#mic');await zz(2500);console.log(C,'tasto',await P[0].textContent('#mic'),'|',await P[0].textContent('#avviso'));await tutti('parla 0');
if(C=='tre'){console.log('chi parla visto da 2:',await P[2].evaluate(()=>[...document.querySelectorAll('.voce')].map(n=>n.className+'='+n.textContent)));await P[2].screenshot({path:'vo2.png'});await P[0].screenshot({path:'vo0.png'});
 await P[2].click('#mic');await zz(2000);await tutti('parlano 0 e 2');await P[1].click('.voce');await tutti('1 zittisce 0');await P[0].click('#mic');await zz(1500);await tutti('0 spento');
 console.log('fps',await P[0].evaluate(async()=>{const a=conta,t=performance.now();await new Promise(r=>setTimeout(r,2000));return ((conta-a)/(performance.now()-t)*1000).toFixed(1)}));
 await P[2].evaluate(()=>lascia());await zz(2500);console.log('2 esce: microfono',await P[2].textContent('#mic'),'voci',await Promise.all(P.map(p=>p.evaluate(()=>V.cl.size))));
 await P[2].evaluate(c=>{entra(c)},c);await zz(7000);await P[2].click('#mic');await zz(2000);await tutti('2 rientra e parla')}
await b.close()})().catch(e=>console.log(C,'ERR',e.message))
