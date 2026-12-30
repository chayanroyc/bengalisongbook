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
  // Every page gets one short opening movement that stops by itself. Finish it afterwards, so that pictures show the page at rest.
  const moving = where => run(`(() => { const all = ${where}.getAnimations(); const ends = all.map(a => a.effect.getComputedTiming().endTime); all.forEach(a => a.finish()); return all.length > 0 && ends.every(e => e <= 5000); })()`);

  await send('Page.enable');
  await send('Runtime.enable');
  await open();
  await picture(`${size}-home`);
  check(`${size}: home does not scroll sideways`, await run('document.documentElement.scrollWidth <= innerWidth'));
  const poets = await run("[...document.querySelectorAll('.poet')].map(p => p.dataset.poet)");
  check(`${size}: home shows every poet and no songs`, await run("[...document.querySelectorAll('.poet')].every(p => p.offsetHeight > 0) && [...document.querySelectorAll('.poet li')].every(l => l.offsetHeight === 0)"));
  check(`${size}: nothing moves on the home page`, await run('document.getAnimations().length === 0'));
  check(`${size}: every picture fits inside its band`, await run("[...document.querySelectorAll('.poet')].every(p => p.querySelector('.art').getBoundingClientRect().bottom <= p.getBoundingClientRect().bottom + 1)"));
  check(`${size}: the bands reach the bottom of the screen`, await run("document.querySelector('.hall').getBoundingClientRect().bottom >= innerHeight - 1"));
  for (const poet of poets) {
    await run(`document.querySelector('.poet.${poet} h2 a').click()`);
    await wait(300);
    check(`${size} ${poet}: the page opens with one short movement`, await moving('document'));
    await picture(`${size}-poet-${poet}`);
    check(`${size} ${poet}: opens a page with only this poet's songs`, await run(`location.hash === '#${poet}' && [...document.querySelectorAll('.poet')].every(p => (p.offsetHeight > 0) === (p.dataset.poet === '${poet}')) && [...document.querySelectorAll('.poet.${poet} li')].every(l => l.offsetHeight > 0)`));
    check(`${size} ${poet}: does not scroll sideways`, await run('document.documentElement.scrollWidth <= innerWidth'));
    await run("document.querySelector('.cover .back').click()");
    await wait(200);
    check(`${size} ${poet}: All poets goes home`, await run("[...document.querySelectorAll('.poet')].every(p => p.offsetHeight > 0)"));
  }
  const count = await run("document.querySelectorAll('.poet li').length");
  for (let i = 0; i < count; i++) {
    const poet = await run(`document.querySelectorAll('.poet li')[${i}].closest('.poet').dataset.poet`);
    await run(`document.querySelector('.poet.${poet} h2 a').click()`);
    await wait(200);
    await run(`document.querySelectorAll('.poet li a')[${i}].click()`);
    await wait(900);
    const id = await run('location.hash.slice(1)');
    check(`${size} ${id}: the page opens with one short movement`, await moving(song));
    await picture(`${size}-${id}-top`);
    check(`${size} ${id}: nothing from the home page shows on top of the song`, await run("(() => { const home = document.getElementById('home'); home.inert = false; const on = [[40, 30], [innerWidth / 2, 30], [innerWidth - 60, 30]].every(([x, y]) => document.elementFromPoint(x, y).id === 'reader'); home.inert = true; return on; })()")); // elementFromPoint skips inert elements
    check(`${size} ${id}: every word card stays on the screen`, await run(`(() => { const d = ${song}; return [...d.querySelectorAll('.word')].every(w => { if (w.getAttribute('aria-expanded') !== 'true') w.click(); const r = d.querySelector('.card').getBoundingClientRect(); return r.width > 0 && r.left >= 0 && r.right <= d.defaultView.innerWidth; }); })()`));
    await run(`${song}.dispatchEvent(new KeyboardEvent('keydown', { key: 'Escape' })); ${song}.querySelector('.lyric').click()`);
    check(`${size} ${id}: tapping a line opens it`, await run(`!${song}.querySelector('.meaning').hidden`));
    await run(`${song}.querySelector('.song').scrollIntoView()`);
    await picture(`${size}-${id}-lyrics`);
    await run(`${song}.querySelector('.show-all').click(); ${song}.querySelectorAll('details').forEach(d => { d.open = true; })`);
    check(`${size} ${id}: all lines open, no sideways scroll`, await run(`[...${song}.querySelectorAll('.meaning')].every(m => !m.hidden) && ${song}.documentElement.scrollWidth <= ${song}.defaultView.innerWidth`));
    await run(`${song}.querySelector('.back').click()`);
    await wait(400);
    check(`${size} ${id}: the button goes back to the poet's page`, await run(`location.hash === '#${poet}' && document.getElementById('reader').hidden && document.querySelector('.poet.${poet}').classList.contains('open')`));
    await run('history.back()');
    await wait(500);
    check(`${size} ${id}: the browser's back button returns to the song`, await run(`location.hash === '#${id}' && !document.getElementById('reader').hidden`));
    await run('history.back()');
    await wait(500);
    check(`${size} ${id}: and one more step to the poet's page`, await run(`location.hash === '#${poet}' && document.getElementById('reader').hidden`));
  }
  await run("document.querySelector('.theme').click()");
  check(`${size}: dark mode switches on`, await run("document.documentElement.dataset.theme === 'dark'"));
  await open();
  await run("document.querySelector('.poet li a').click()");
  await wait(900);
  check(`${size}: dark mode is remembered inside a song`, await run(`${song}.documentElement.dataset.theme === 'dark'`));
  await picture(`${size}-dark`);
  await send('Emulation.setEmulatedMedia', { features: [{ name: 'prefers-reduced-motion', value: 'reduce' }] });
  const still = [];
  for (let i = 0; i < count; i++) {
    await run(`location.hash = document.querySelectorAll('.poet li a')[${i}].hash`);
    await wait(500);
    still.push(await run(`document.getAnimations().length + ${song}.getAnimations().length === 0`));
  }
  check(`${size}: nothing moves for readers who turned motion off`, still.length === count && still.every(Boolean));
  check(`${size}: no page errors ${errors.join('; ')}`, errors.length === 0);
  socket.close();
} finally {
  browser.kill();
}
process.exit(failed ? 1 : 0);
