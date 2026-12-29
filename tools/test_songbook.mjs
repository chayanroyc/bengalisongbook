// Open songbook.html in a hidden copy of Brave, click through every song, and take pictures.
// Run both sizes side by side, because one after the other is slow:
//   node tools/test_songbook.mjs <folder for pictures> laptop & node tools/test_songbook.mjs <same folder> phone & wait
// The file is copied somewhere on its own first, because macOS lets Brave read only the file you open.
import { spawn } from 'node:child_process';
import { copyFileSync, mkdirSync, mkdtempSync, writeFileSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { dirname, join } from 'node:path';
import { fileURLToPath, pathToFileURL } from 'node:url';

const BRAVE = '/Applications/Brave Browser.app/Contents/MacOS/Brave Browser';
const SIZES = { laptop: { width: 1280, height: 900, port: 9377 }, phone: { width: 375, height: 800, port: 9378 } };
const book = join(dirname(fileURLToPath(import.meta.url)), '..', 'songbook.html');
const [pictures, size] = process.argv.slice(2);
if (!pictures || !SIZES[size]) throw new Error('give a folder for the pictures, then laptop or phone');
const { width, height, port: PORT } = SIZES[size];
mkdirSync(pictures, { recursive: true });
const alone = mkdtempSync(join(tmpdir(), 'songbook-'));
copyFileSync(book, join(alone, 'songbook.html'));

const browser = spawn(BRAVE, ['--headless=new', `--remote-debugging-port=${PORT}`,
  `--user-data-dir=${join(alone, 'profile')}`, '--no-first-run', 'about:blank'], { stdio: 'ignore' });
const wait = ms => new Promise(done => setTimeout(done, ms));
let failed = 0;
const check = (name, passed) => { if (!passed) failed++; console.log(passed ? 'ok  ' : 'FAIL', name); };

try {
  let tab;
  for (let i = 0; i < 40 && !tab; i++) {
    await wait(300);
    try { tab = (await (await fetch(`http://127.0.0.1:${PORT}/json`)).json()).find(t => t.type === 'page'); } catch {}
  }
  if (!tab) throw new Error('Brave did not start');
  const socket = new WebSocket(tab.webSocketDebuggerUrl);
  await new Promise(done => { socket.onopen = done; });
  const waiting = {}, errors = [];
  let last = 0;
  socket.onmessage = message => {
    const data = JSON.parse(message.data);
    if (data.id) waiting[data.id](data);
    if (data.method === 'Runtime.exceptionThrown') errors.push(data.params.exceptionDetails.text);
  };
  const send = (method, params = {}) => new Promise(done => { waiting[++last] = done; socket.send(JSON.stringify({ id: last, method, params })); });
  const run = async code => (await send('Runtime.evaluate', { expression: code, awaitPromise: true, returnByValue: true })).result.result.value;
  const picture = async name => { await wait(1200); writeFileSync(join(pictures, `${name}.png`), Buffer.from((await send('Page.captureScreenshot')).result.data, 'base64')); };
  const open = async () => {
    await send('Emulation.setDeviceMetricsOverride', { width, height, deviceScaleFactor: 1, mobile: width < 600 });
    await send('Page.navigate', { url: pathToFileURL(join(alone, 'songbook.html')).href });
    await wait(1800);
  };
  const song = "document.getElementById('reader').contentDocument";

  await send('Page.enable');
  await send('Runtime.enable');
  await open();
  await picture(`${size}-home`);
  check(`${size}: home does not scroll sideways`, await run('document.documentElement.scrollWidth <= innerWidth'));
  const count = await run("document.querySelectorAll('.poet li').length");
  for (let i = 0; i < count; i++) {
    await run(`document.querySelectorAll('.poet a')[${i}].click()`);
    await wait(900);
    const id = await run('location.hash.slice(1)');
    await picture(`${size}-${id}-top`);
    check(`${size} ${id}: every word card stays on the screen`, await run(`(() => { const d = ${song}; return [...d.querySelectorAll('.word')].every(w => { if (w.getAttribute('aria-expanded') !== 'true') w.click(); const r = d.querySelector('.card').getBoundingClientRect(); return r.width > 0 && r.left >= 0 && r.right <= d.defaultView.innerWidth; }); })()`));
    await run(`${song}.dispatchEvent(new KeyboardEvent('keydown', { key: 'Escape' })); ${song}.querySelector('.lyric').click()`);
    check(`${size} ${id}: tapping a line opens it`, await run(`!${song}.querySelector('.meaning').hidden`));
    await run(`${song}.querySelector('.song').scrollIntoView()`);
    await picture(`${size}-${id}-lyrics`);
    await run(`${song}.querySelector('.show-all').click(); ${song}.querySelectorAll('details').forEach(d => { d.open = true; })`);
    check(`${size} ${id}: all lines open, no sideways scroll`, await run(`[...${song}.querySelectorAll('.meaning')].every(m => !m.hidden) && ${song}.documentElement.scrollWidth <= ${song}.defaultView.innerWidth`));
    await run(`${song}.querySelector('.back').click()`);
    await wait(400);
    check(`${size} ${id}: All songs goes home`, await run("!document.getElementById('home').hidden"));
  }
  await run("document.querySelector('.theme').click()");
  check(`${size}: dark mode switches on`, await run("document.documentElement.dataset.theme === 'dark'"));
  await open();
  await run("document.querySelector('.poet a').click()");
  await wait(900);
  check(`${size}: dark mode is remembered inside a song`, await run(`${song}.documentElement.dataset.theme === 'dark'`));
  await picture(`${size}-dark`);
  check(`${size}: no page errors ${errors.join('; ')}`, errors.length === 0);
  socket.close();
} finally {
  browser.kill();
}
process.exit(failed ? 1 : 0);
