const {chromium,devices}=require('playwright');const zz=t=>new Promise(r=>setTimeout(r,t));
(async()=>{const b=await chromium.launch();const c=await b.newContext({...devices['iPhone 13']});const p=await c.newPage();p.on('pageerror',e=>console.log('ERR',e.message));
await p.addInitScript(()=>{const st=AudioBufferSourceNode.prototype.start;window.PK=0;window.N=0;AudioBufferSourceNode.prototype.start=function(t){N++;for(const v of this.buffer.getChannelData(0))PK=Math.max(PK,Math.abs(v));return st.call(this,t)}});
await p.goto('file://'+encodeURI(__dirname+'/New Pokemon Smeraldo Online.html'));await p.waitForFunction(()=>!document.getElementById('gioca').disabled);
await p.setInputFiles('#file0',__dirname+'/../k/episodio.sav');await zz(300);await p.tap('#gioca');
const S=async(n,k=6)=>{for(let i=0;i<k;i++){await zz(600);console.log(n,await p.evaluate(()=>{const r=[ac.state,'pausa '+sil.paused,'t '+sil.currentTime.toFixed(2),'buf '+N,'picco '+PK.toFixed(2),'muto '+muto];PK=0;N=0;return r.join(' | ')}))}};
const tap=async n=>{const q=await p.evaluate(n=>{const d=[...document.querySelectorAll('#tocco div')].find(x=>x.textContent==n).getBoundingClientRect();return[d.x+d.width/2,d.y+d.height/2]},n);await p.touchscreen.tap(...q)};
await S('avvio',3);for(let i=0;i<8;i++){await tap(i%2?'A':'START');await zz(900)}await S('gioco');await p.tap('#muto');await S('muto',2);await p.tap('#muto');await S('riacceso',10);await p.screenshot({path:'ios.png'});await b.close()})()
