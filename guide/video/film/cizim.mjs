/* Filmin karelerini başsız tarayıcıda çizer.
   node cizim.mjs --hedef ../renders/2d [--bas 0 --bit 30] [--yan 4] [--olcek 1]      bütün kareler (JPEG)
   node cizim.mjs --hedef preview --an 3.2,12.5                                        tek tek anlar (önizleme)
   node cizim.mjs --hedef ../renders/2d --sahne isabet,onarim                         yalnız bu sahneler
   node cizim.mjs --hedef ../renders/2d --aralik 27-29.5,60-62                        yalnız bu saniyeler
   --dil en: başka dildeki sürüm (zaman_en.json, soz_en.json)
   Ortam: PLAYWRIGHT (playwright-core klasörü), TARAYICI (chrome-headless-shell yolu). */
import http from 'node:http'; import fs from 'node:fs'; import path from 'node:path'; import { createRequire } from 'node:module'; import { fileURLToPath } from 'node:url';
const KOK = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const A = Object.fromEntries(process.argv.slice(2).join(' ').split('--').filter(Boolean).map(s => { const [k, ...v] = s.trim().split(' '); return [k, v.join(' ') || '1']; }));
const { chromium } = createRequire(import.meta.url)(process.env.PLAYWRIGHT || 'playwright-core');
const TUR = { '.html': 'text/html; charset=utf-8', '.js': 'text/javascript; charset=utf-8', '.json': 'application/json', '.png': 'image/png', '.jpg': 'image/jpeg', '.ttf': 'font/ttf' };
let eksik = 0;
function bul(u) {  // önizlemede eksik 3B kare yerine renders/preview altındaki en yakın kare verilir
  const p = path.join(KOK, u); if (fs.existsSync(p)) return p;
  const m = u.match(/^\/?renders\/3d\/(\w+)\/(\d+)\.png$/); if (!m) return null;
  eksik++;
  const d = path.join(KOK, 'renders/preview', m[1]); if (!fs.existsSync(d)) return null;
  const L = fs.readdirSync(d).filter(f => /^\d+\.png$/.test(f)).map(f => parseInt(f)); if (!L.length) return null;
  return path.join(d, String(L.reduce((a, b) => Math.abs(b - m[2]) < Math.abs(a - m[2]) ? b : a)).padStart(5, '0') + '.png');
}
const sunucu = http.createServer((q, r) => { const u = decodeURIComponent(q.url.split('?')[0]), p = bul(u); if (!p || !p.startsWith(KOK)) { r.writeHead(404); return r.end(); } r.writeHead(200, { 'content-type': TUR[path.extname(p)] || 'application/octet-stream' }); fs.createReadStream(p).pipe(r); });
await new Promise(r => sunucu.listen(0, '127.0.0.1', r));
const adres = `http://127.0.0.1:${sunucu.address().port}/film/film.html${A.dil ? '?dil=' + A.dil : ''}`, hedef = path.resolve(A.hedef || 'on'); fs.mkdirSync(hedef, { recursive: true });
const Z = JSON.parse(fs.readFileSync(path.join(KOK, A.dil ? `zaman_${A.dil}.json` : 'zaman.json')));
let isler;
if (A.an) isler = A.an.split(',').map(s => { const [ad, x] = s.includes(':') ? s.split(':') : [null, s], k = ad && Z.kesit.find(k => k.ad === ad); return { t: k ? k.bas + (k.bit - k.bas) * parseFloat(x) : parseFloat(x), ad: (ad ? `${ad}_${x}` : parseFloat(x).toFixed(2).padStart(7, '0')) + '.jpg' }; });
else {
  const L = A.sahne ? A.sahne.split(',').map(ad => { const i = Z.kesit.findIndex(k => k.ad === ad), k = Z.kesit[i]; return [k.bas - 0.45, k.bit + 0.45]; }) : A.aralik ? A.aralik.split(',').map(x => x.split('-').map(parseFloat)) : [[parseFloat(A.bas || 0), Math.min(Z.sure, parseFloat(A.bit || Z.sure))]], s = new Set();
  for (const [a, b] of L) for (let i = Math.max(0, Math.round(a * 30)); i < Math.min(Math.round(Z.sure * 30), Math.round(b * 30)); i++) s.add(i);
  isler = [...s].map(i => ({ t: i / 30, ad: String(i).padStart(5, '0') + '.jpg' })).filter(k => A.yeni || A.sahne || A.aralik || !fs.existsSync(path.join(hedef, k.ad)));
}
const yan = Math.min(parseInt(A.yan || 1), Math.max(1, isler.length)), t0 = Date.now(); let biten = 0, hata = 0;
await Promise.all([...Array(yan).keys()].map(async w => {
  const L = isler.slice(Math.floor(w * isler.length / yan), Math.floor((w + 1) * isler.length / yan));
  // tarayıcı geçici resimleri (blob) uzun işte bırakmıyor; her 300 karede yenisi açılır
  let b, p;
  const ac = async () => {
    await b?.close().catch(() => {});
    b = await chromium.launch({ executablePath: process.env.TARAYICI, args: ['--disable-gpu-vsync', '--force-color-profile=srgb'] });
    p = await b.newPage({ viewport: { width: 1920, height: 1080 } });
    p.on('pageerror', e => { hata++; console.log('HATA', e.message.slice(0, 300)); });
    await p.goto(adres); await p.evaluate(o => kur(o), parseFloat(A.olcek || 1));
  };
  await ac();
  for (const [n, k] of L.entries()) {
    if (n && n % 300 === 0) await ac();
    for (let deneme = 1; ; deneme++) {
      try { fs.writeFileSync(path.join(hedef, k.ad), Buffer.from(await p.evaluate(([t, q]) => kareJpeg(t, q), [k.t, A.an ? 0.9 : 0.98]), 'base64')); break; }
      catch (e) { if (deneme < 3) { await ac(); continue; } hata++; console.log('HATA', k.ad, String(e.message).slice(0, 300)); if (hata > 8) process.exit(1); break; }
    }
    if (++biten % 500 === 0) console.log(`${biten}/${isler.length} kare, ${((Date.now() - t0) / 1000).toFixed(0)} sn`);
  }
  await b.close();
}));
console.log(`BITTI ${biten} kare, ${((Date.now() - t0) / 1000).toFixed(1)} sn, hata ${hata}, eksik 3B kare ${eksik}`);
sunucu.close();
