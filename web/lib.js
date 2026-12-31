const {chromium}=require('playwright');const fs=require('fs');
const F='file://'+encodeURI(process.env.HT||'/tmp/claude-0/s/068323857659/scratchpad/web/New Pokemon Smeraldo Online.html');
const SAV=process.env.SV||'/home/user/smeraldo/New Pokemon Smeraldo.sav';
const zz=t=>new Promise(r=>setTimeout(r,t));
async function apri(n,o={}){const b=await chromium.launch({args:o.args||['--autoplay-policy=no-user-gesture-required']});const P=[];
 for(let i=0;i<n;i++){const c=await b.newContext({viewport:{width:760,height:600},...o});const p=await c.newPage();p.on('pageerror',e=>console.log('ERR'+i,e.message));p.on('console',m=>{if(m.type()=='error')console.log('con'+i,m.text())});if(process.env.INIT)await p.addInitScript(process.env.INIT);if(o.init)await p.addInitScript(o.init);await p.goto(o.file&&o.file[i]?o.file[i]:F);await p.waitForFunction(()=>!document.getElementById('gioca').disabled,null,{timeout:30000});
  await p.setInputFiles('#file0',(o.sav&&o.sav[i])||SAV);await zz(300);await p.click('#gioca');P.push(p)}
 return {b,P}}
const cb=p=>p.evaluate(()=>m._r32(0x30022c4)&~1);
async function k(p,t,d=80,g=250){await p.keyboard.down(t);await zz(d);await p.keyboard.up(t);await zz(g)}
async function campo(p){for(let i=0;i<60;i++){if(await cb(p)==0x8085e5c||await cb(p)==0x8085e70)break;await k(p,i%2?'x':'Enter',60,300)}await zz(600);for(let i=0;i<4;i++)await k(p,'z',60,500)}
async function online(p){await k(p,'Enter',60,500);for(let i=0;i<9;i++){if(await p.evaluate(()=>m._r8(0x2037610+m._r8(0x203760e)))==13)break;await k(p,'ArrowDown',60,120)}await k(p,'x',60,3300)}
async function scatta(P,f){for(let i=0;i<P.length;i++)await P[i].screenshot({path:`/tmp/_${process.pid}_${i}.png`});require('child_process').execSync(`convert ${P.map((_,i)=>`/tmp/_${process.pid}_${i}.png`).join(' ')} +append ${f}`)}
async function crea(p){await online(p);await k(p,'x',60,2500);for(let i=0;i<40&&!(await p.evaluate(()=>L.dentro));i++)await zz(300);const c=await p.evaluate(()=>L.dentro&&L.codice);await zz(1500);for(let i=0;i<5;i++)await k(p,'z',60,900);return c}
async function scrivi(p,c){const R=['ABCDEF','GHIJKL','MNOPQRS','TUVWXYZ'];/* griglia della tastiera */
 let r=0,q=0;for(const l of c){let y=R.findIndex(s=>s.includes(l)),x=R[y].indexOf(l);while(r<y){await k(p,'ArrowDown',50,90);r++}while(r>y){await k(p,'ArrowUp',50,90);r--}q=await p.evaluate(()=>0)||q;while(q<x){await k(p,'ArrowRight',50,90);q++}while(q>x){await k(p,'ArrowLeft',50,90);q--}await k(p,'x',50,150)}}
async function entra(p,c){await online(p);await k(p,'ArrowDown',60,200);await k(p,'x',60,3000);await scrivi(p,c)}
module.exports={apri,campo,online,crea,entra,scrivi,scatta,k,zz,cb};
