// LOCAL 9222 panel driver: prototype files-set (proven to stick) -> prompt -> click Generate -> poll result URL.
// Usage: node local9222_panel.mjs <chunks_json> <out_prefix> "<prompt>"
import fs from 'node:fs';
const [chunksPath, outPrefix, prompt] = process.argv.slice(2);
const PORT = 9222;
const list = async () => (await (await fetch(`http://127.0.0.1:${PORT}/json/list`)).json()).filter(t => t.type === 'page');
let tab = (await list()).find(t => t.url.includes('ai-image-to-image'));
if (!tab) { console.error('NO_TAB'); process.exit(2); }
const ws = new WebSocket(tab.webSocketDebuggerUrl);
await new Promise((res, rej) => { ws.onopen = res; ws.onerror = rej; });
let id = 0; const pend = new Map();
ws.onmessage = (ev) => { const m = JSON.parse(ev.data); if (m.id && pend.has(m.id)) { pend.get(m.id)(m); pend.delete(m.id); } };
const send = (method, params = {}) => new Promise((res) => { const i = ++id; pend.set(i, res); ws.send(JSON.stringify({ id: i, method, params })); });
const ev = async (expr) => { const r = await send('Runtime.evaluate', { expression: expr, returnByValue: true, awaitPromise: true }); return r.result?.result?.value ?? ('ERR:' + JSON.stringify(r.result?.result?.description || r.error)); };
const sleep = (ms) => new Promise(r => setTimeout(r, ms));
// navigate fresh
await send('Page.navigate', { url: 'https://ai-image-to-image.io/' });
await sleep(5000);
const chunks = JSON.parse(fs.readFileSync(chunksPath, 'utf8'));
await ev(`window.__u=[]`);
for (const c of chunks) await ev(`window.__u.push(${JSON.stringify(c)})`);
console.log('UPLOAD:', await ev(`(()=>{
  const b64=window.__u.join(''); const bin=atob(b64); const u8=new Uint8Array(bin.length);
  for(let i=0;i<bin.length;i++)u8[i]=bin.charCodeAt(i);
  const f=new File([u8],'src.jpg',{type:'image/jpeg'});
  const inp=document.querySelector('#studio-source-image'); if(!inp)return 'no-input';
  const setter=Object.getOwnPropertyDescriptor(window.HTMLInputElement.prototype,'files').set;
  const dt=new DataTransfer(); dt.items.add(f); setter.call(inp, dt.files);
  inp.dispatchEvent(new Event('input',{bubbles:true}));
  inp.dispatchEvent(new Event('change',{bubbles:true}));
  return 'files='+inp.files.length;
})()`));
await sleep(3000);
console.log('STATE1:', await ev(`(()=>{const imgs=Array.from(document.images).filter(i=>i.src.startsWith('blob:')); const b=document.querySelector('button.generate-button'); return JSON.stringify({blobs:imgs.map(i=>i.naturalWidth), cls:b?b.className:'none'})})()`));
// prompt via native setter + input event (React)
console.log('PROMPT:', await ev(`(()=>{
  const t=document.querySelector("textarea[placeholder='Say what to change, and what to keep.']"); if(!t)return 'no-ta';
  const setter=Object.getOwnPropertyDescriptor(window.HTMLTextAreaElement.prototype,'value').set;
  setter.call(t, ${JSON.stringify(prompt)});
  t.dispatchEvent(new Event('input',{bubbles:true})); t.dispatchEvent(new Event('change',{bubbles:true}));
  return 'len='+t.value.length;
})()`));
await sleep(1500);
console.log('STATE2:', await ev(`document.querySelector('button.generate-button')?.className`));
console.log('CLICK:', await ev(`(()=>{const b=[...document.querySelectorAll('button')].find(x=>x.innerText.trim()==='Generate'); if(!b)return 'no-btn'; b.scrollIntoView({block:'center'}); b.click(); return 'clicked cls='+b.className})()`));
for (let i = 0; i < 10; i++) {
  await sleep(6000);
  const st = await ev(`document.body.innerText.includes('Creating')`);
  const url = await ev(`(Array.from(document.images).find(i=>i.src.includes('/y4c/ai-')&&!i.src.endsWith('.svg'))||{}).src||''`);
  console.log('poll', i, 'creating=', st, 'url=', url);
  if (url) { fs.writeFileSync(outPrefix + '_url.txt', url); console.log('RESULT_URL_SAVED', url); break; }
  if (st === false && i > 2) { /* may have finished without Creating text */ }
}
ws.close();
