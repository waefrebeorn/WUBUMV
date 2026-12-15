// cdp-edge.mjs — drive a user-visible Edge/Chrome over CDP, no dependencies (node >=22 global WebSocket).
//
// Why this exists: the Hermes browser harness runs its own automation profile, so a site account
// the USER signs into in their normal browser is invisible to it. Launch a visible browser on a
// dedicated profile instead, let the user sign in there, and talk to it over CDP:
//
//   "<edge>" --remote-debugging-port=9222 --user-data-dir="C:/Users/<u>/<proj>-edge" --no-first-run \
//            --no-default-browser-check --new-window "https://example.com/login"   (run in background)
//
//   node cdp-edge.mjs tabs
//   node cdp-edge.mjs eval "document.title"
//   node cdp-edge.mjs open "https://example.com/page"
//   node cdp-edge.mjs text "textarea" "full prompt text"     # React-safe value set
//   node cdp-edge.mjs click "^Generate"                       # button text regex or CSS selector
//   node cdp-edge.mjs shot out.png
//   node cdp-edge.mjs videos                                  # list <video> srcs on the page
//
// env: CDP_PORT (default 9222), CDP_MATCH (substring of the tab URL to target, default '' = first page)
import fs from 'node:fs';

const PORT = process.env.CDP_PORT || 9222;
const MATCH = process.env.CDP_MATCH || '';
const sleep = (ms) => new Promise((r) => setTimeout(r, ms));
const list = async () =>
  (await (await fetch(`http://127.0.0.1:${PORT}/json/list`)).json()).filter((t) => t.type === 'page');

async function pick() {
  const pages = await list();
  return (MATCH && pages.find((t) => t.url.includes(MATCH))) || pages.find((t) => !t.url.startsWith('edge://') && !t.url.startsWith('devtools://')) || pages[0];
}

async function connect(tab) {
  const ws = new WebSocket(tab.webSocketDebuggerUrl);
  await new Promise((res, rej) => { ws.onopen = res; ws.onerror = () => rej(new Error('cdp ws failed')); });
  let id = 0; const pend = new Map();
  ws.onmessage = (ev) => { const m = JSON.parse(ev.data); if (m.id && pend.has(m.id)) { pend.get(m.id)(m); pend.delete(m.id); } };
  const send = (method, params = {}) => new Promise((res) => { const i = ++id; pend.set(i, res); ws.send(JSON.stringify({ id: i, method, params })); });
  return { send, close: () => ws.close() };
}

const [cmd, ...rest] = process.argv.slice(2);
const tab = await pick();
if (!tab) { console.error('no page tab; is the browser running with --remote-debugging-port=' + PORT + '?'); process.exit(2); }
const { send, close } = await connect(tab);

const evaluate = async (expression) => {
  const r = await send('Runtime.evaluate', { expression, returnByValue: true, awaitPromise: true });
  if (r.result?.exceptionDetails) return 'EXCEPTION: ' + JSON.stringify(r.result.exceptionDetails.exception?.description || r.result.exceptionDetails.text);
  const v = r.result?.result?.value ?? r.result?.result?.description;
  return typeof v === 'string' ? v : JSON.stringify(v);
};

if (cmd === 'tabs') console.log(JSON.stringify(await list(), null, 1));
else if (cmd === 'open') { await send('Page.navigate', { url: rest[0] }); await sleep(2500); console.log('opened ' + rest[0]); }
else if (cmd === 'eval') console.log(await evaluate(rest.join(' ')));
else if (cmd === 'text') {
  const [sel, ...words] = rest;
  console.log(await evaluate(`(() => {
    const el = document.querySelector(${JSON.stringify(sel)});
    if (!el) return 'no element for selector';
    const proto = el.tagName === 'TEXTAREA' ? HTMLTextAreaElement : HTMLInputElement;
    Object.getOwnPropertyDescriptor(proto.prototype, 'value').set.call(el, ${JSON.stringify(words.join(' '))});
    el.dispatchEvent(new Event('input', { bubbles: true }));
    el.dispatchEvent(new Event('change', { bubbles: true }));
    return 'value length ' + el.value.length;   // frameworks that ignore input events read back 0
  })()`));
} else if (cmd === 'click') {
  const q = rest[0];
  console.log(await evaluate(`(() => {
    const q = ${JSON.stringify(q)};
    let el = null;
    try { el = document.querySelector(q); } catch (e) { el = null; }
    if (!el) { const re = new RegExp(q, 'i'); el = [...document.querySelectorAll('button,a,[role=button]')].find((b) => re.test(b.textContent.trim())); }
    if (!el) return 'not found: ' + q;
    el.click();
    return 'clicked ' + (el.textContent || el.tagName).trim().slice(0, 40);
  })()`));
} else if (cmd === 'shot') {
  const r = await send('Page.captureScreenshot', { format: 'png' });
  const f = rest[0] || 'shot.png';
  fs.writeFileSync(f, Buffer.from(r.result.data, 'base64'));
  console.log('wrote ' + f);
} else if (cmd === 'videos') console.log(await evaluate(`JSON.stringify([...document.querySelectorAll('video')].map(v => ({src: v.currentSrc || v.src, dur: v.duration, w: v.videoWidth, h: v.videoHeight})))`));
else console.error('commands: tabs | open <url> | eval <js> | text <sel> <value> | click <sel|textRegex> | shot [file] | videos');

close();
