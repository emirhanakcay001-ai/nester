/* Filmin 2B motoru. Her kare yalnız zamanın işlevidir: ciz(t) aynı t için hep aynı resmi verir.
   Sahneler sahneler.js içindedir; 3B çekimlerin kareleri renders/3d altından okunur. */
'use strict';
const EN = 1920, BOY = 1080, KARE = 30;
const ALTIN = 0.6180339887;
const R = { gece: '#070B18', lacivert: '#0D1734', mavi: '#4FA3FF', buz: '#CFE4FF', mercan: '#FF5A45', altin: '#FFC05A', nane: '#3FE0BE', mor: '#9A7BFF', kemik: '#EDF1FA', kayisi: '#FF9E4A', gri: '#8FA0C4', soluk: '#5C6C93' };
const DIL = { tr: R.kayisi, hu: R.nane, en: R.mavi, es: R.mor, fi: R.altin };

let Z, V, OLCEK = 1;
const tuval = document.getElementById('t'), C = tuval.getContext('2d', { alpha: false });
const yedek = [0, 1].map(() => { const k = document.createElement('canvas'); return { k, c: k.getContext('2d') }; });

/* ------------------------------------------------------------ zaman */
const kis = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x));
const ar = (t, a, b) => kis((t - a) / (b - a));
const yum = x => x * x * x * (x * (x * 6 - 15) + 10);          // yumuşak giriş ve çıkış
const cik = x => 1 - Math.pow(1 - x, 4);                       // hızlı başlar, süzülerek durur
const gir = x => x * x * x;
const yay = (x, s = 1.4) => x <= 0 ? 0 : x >= 1 ? 1 : 1 + (s + 1) * Math.pow(x - 1, 3) + s * Math.pow(x - 1, 2);
const kar = (a, b, x) => a + (b - a) * x;
const rast = n => { const x = Math.sin(n * 127.1 + 311.7) * 43758.5453; return x - Math.floor(x); };
const B = k => Z.satir[k].bas, E = k => Z.satir[k].bit;
const sade = s => (SOZ ? s : s.replaceAll('I', 'ı').replaceAll('İ', 'i')).toLowerCase().replace(/[^a-zçğıöşüâîû0-9]/g, '');
/** k satırında w ile başlayan kelimenin söylendiği an. Başka dildeki filmde kelimenin karşılığı sözlükten bulunur. */
function W(k, w, n = 0) {
  if (SOZ) {
    const s = SOZ.an[`${k} ${w}${n ? '#' + n : ''}`]; if (s === undefined) throw new Error(`${k}: '${w}' sözlükte yok`);
    const [a, m = '0'] = String(s).split('#'), L = Z.satir[k].kelime.filter(x => sade(x[0]).startsWith(sade(a)));
    if (L.length <= +m) throw new Error(`${k}: '${a}' yok`); return L[+m][1];
  }
  const L = Z.satir[k].kelime.filter(x => sade(x[0]).startsWith(sade(w)));
  if (L.length <= n) throw new Error(`${k}: '${w}' yok`);
  return L[n][1];
}
/** Görünüp kaybolma: [a, b] arasında görünür; giriş ve çıkış yumuşaktır. */
const gor = (t, a, b = 1e9, g = 0.45, c = 0.35) => yum(ar(t, a, a + g)) * (1 - yum(ar(t, b - c, b)));

/* ------------------------------------------------------------ dil */
let SOZ = null, simdi = ''; const COZULMEYEN = new Set();
/** Ekrandaki yazının filmin dilindeki karşılığı. Sözlükte olmayan, harf içeren her yazı COZULMEYEN kümesine düşer. */
function cev(s) {
  s = String(s); if (!SOZ) return s;
  const o = SOZ.sahne[simdi]; if (o && s in o) return o[s];
  if (s in SOZ.yazi) return SOZ.yazi[s];
  for (const [k, y] of SOZ.kalip) { const r = new RegExp(k); if (r.test(s)) return s.replace(r, y).replace(/(\d),(\d)/g, '$1.$2'); }
  if (!/[A-Za-zÇĞİÖŞÜçğıöşüâîû]/.test(s)) return /^\d{1,3}(\.\d{3})+$/.test(s) ? s.replaceAll('.', ',') : s.replace(/(\d),(\d)/g, '$1.$2').replace(/%(\d+)/g, '$1%');
  COZULMEYEN.add(s); return s;
}

/* ------------------------------------------------------------ yazı */
const yt = (boy, ag = 600, mono = false) => `${ag} ${boy}px ${mono ? 'JBM' : 'Manrope'}`;
function yaz(c, s, x, y, o = {}) { return yazH(c, cev(s), x, y, o); }
function yazH(c, s, x, y, o = {}) {
  const { b = 40, a = 600, r = R.kemik, h = 'left', al = 1, ar: ara = 0, mono = false, isik = 0, taban = 'alphabetic' } = o;
  if (al <= 0.003) return 0;
  c.save();
  c.globalAlpha *= al; c.font = yt(b, a, mono); c.letterSpacing = `${ara}px`; c.textAlign = h; c.textBaseline = taban; c.fillStyle = r;
  if (isik) { c.shadowColor = o.ir || r; c.shadowBlur = isik * OLCEK; }
  c.fillText(s, x, y);
  const w = c.measureText(s).width;
  c.restore();
  return w;
}
function olc(c, s, o = {}) { return olcH(c, cev(s), o); }
function olcH(c, s, o = {}) { c.save(); c.font = yt(o.b || 40, o.a || 600, o.mono); c.letterSpacing = `${o.ar || 0}px`; const w = c.measureText(s).width; c.restore(); return w; }
/** Kelimeler aşağıdan süzülerek yerine oturur. ``anlar``: her kelimenin görünme anı ya da tek başlangıç. */
function acilan(c, s, x, y, o, t, anlar, son = 1e9) {
  const { b = 40, h = 'left' } = o, bos = olcH(c, ' ', o), ks = cev(s).split(' '), w = ks.map(k => olcH(c, k, o));
  const top = w.reduce((p, q) => p + q, 0) + bos * (ks.length - 1);
  let px = h === 'center' ? x - top / 2 : h === 'right' ? x - top : x;
  ks.forEach((k, i) => {
    const t0 = Array.isArray(anlar) ? anlar[Math.min(i, anlar.length - 1)] : anlar + i * (o.adim ?? 0.07);
    const p = cik(ar(t, t0, t0 + 0.6)), q = 1 - yum(ar(t, son - 0.3, son));
    if (p > 0 && q > 0) yazH(c, k, px, y + (1 - p) * b * 0.55, { ...o, r: o.renkler?.[i] || o.r, h: 'left', al: (o.al ?? 1) * kis(p * 1.4) * q });
    px += w[i] + bos;
  });
  return top;
}
/** Genişliğe göre satırlara böler. */
function bol(c, s, gen, o) {
  const L = []; let k = '';
  for (const w of cev(s).split(' ')) { const d = k ? k + ' ' + w : w; if (olcH(c, d, o) > gen && k) { L.push(k); k = w; } else k = d; }
  return L.push(k), L;
}
/** Türkçe sayı: ondalık virgül, gerçek eksi işareti. */
const say = (v, n = 0, arti = false) => (v < -0.0001 && Math.abs(v) >= 0.5 * 10 ** -n ? '−' : arti && v > 0 ? '+' : '') + Math.abs(v).toFixed(n).replace('.', ',');
const sayac = (t, a, s, v0, v1) => kar(v0, v1, cik(ar(t, a, a + s)));

/* ------------------------------------------------------------ biçimler */
const saydam = (h, a) => { const n = parseInt(h.slice(1), 16); return `rgba(${n >> 16},${(n >> 8) & 255},${n & 255},${a})`; };
function karis(a, b, x) { const p = parseInt(a.slice(1), 16), q = parseInt(b.slice(1), 16), k = s => Math.round(kar((p >> s) & 255, (q >> s) & 255, x)); return '#' + [16, 8, 0].map(s => k(s).toString(16).padStart(2, '0')).join(''); }
function yol(c, x, y, w, h, r) { c.beginPath(); c.roundRect(x, y, w, h, r); }
function kutu(c, x, y, w, h, r, o = {}) {
  c.save(); c.globalAlpha *= o.al ?? 1;
  yol(c, x, y, w, h, r);
  if (o.golge) { c.shadowColor = 'rgba(0,0,0,.5)'; c.shadowBlur = o.golge * OLCEK; c.shadowOffsetY = o.golge * 0.35 * OLCEK; }
  if (o.d) { c.fillStyle = o.d; c.fill(); }
  c.shadowColor = 'transparent';
  if (o.k) { c.strokeStyle = o.k; c.lineWidth = o.kal || 1.5; c.stroke(); }
  c.restore();
}
/** Buzlu cam: arkasındaki resmi bulandırır, üstüne ince bir ışık kenarı çizer. */
function cam(c, x, y, w, h, r = 22, al = 1, renk = null) {
  if (al <= 0.003) return;
  c.save(); c.globalAlpha *= al;
  yol(c, x, y, w, h, r); c.save(); c.clip();
  const k = c.canvas, m = c.getTransform(), pay = 40;
  c.filter = `blur(${16 * OLCEK}px) saturate(1.25)`;
  c.setTransform(1, 0, 0, 1, 0, 0);
  const sx = Math.max(0, m.e + (x - pay) * m.a), sy = Math.max(0, m.f + (y - pay) * m.d), sw = Math.min(k.width - sx, (w + 2 * pay) * m.a), sh = Math.min(k.height - sy, (h + 2 * pay) * m.d);
  if (sw > 0 && sh > 0) c.drawImage(k, sx, sy, sw, sh, sx, sy, sw, sh);
  c.filter = 'none'; c.setTransform(m); c.restore();
  yol(c, x, y, w, h, r); c.fillStyle = 'rgba(9,16,40,.66)'; c.fill();
  const g = c.createLinearGradient(x, y, x + w * 0.6, y + h); g.addColorStop(0, 'rgba(190,212,255,.42)'); g.addColorStop(0.5, 'rgba(150,180,255,.13)'); g.addColorStop(1, 'rgba(150,180,255,.22)');
  c.strokeStyle = g; c.lineWidth = 1.5; c.stroke();
  if (renk) { yol(c, x, y + 20, 4, h - 40, 2); c.fillStyle = renk; c.shadowColor = renk; c.shadowBlur = 14 * OLCEK; c.fill(); }
  c.restore();
}
function daire(c, x, y, r, o = {}) {
  c.save(); c.globalAlpha *= o.al ?? 1; c.beginPath(); c.arc(x, y, Math.max(0, r), 0, 7);
  if (o.isik) { c.shadowColor = o.d || o.k; c.shadowBlur = o.isik * OLCEK; }
  if (o.d) { c.fillStyle = o.d; c.fill(); }
  if (o.k) { c.strokeStyle = o.k; c.lineWidth = o.kal || 2; c.stroke(); }
  c.restore();
}
function cizgi(c, P, o = {}) {
  if (P.length < 2) return;
  c.save(); c.globalAlpha *= o.al ?? 1; c.beginPath(); c.moveTo(...P[0]); for (const p of P.slice(1)) c.lineTo(...p);
  c.strokeStyle = o.r || R.buz; c.lineWidth = o.kal || 3; c.lineCap = o.uc || 'round'; c.lineJoin = 'round'; if (o.kesik) c.setLineDash(o.kesik);
  if (o.isik) { c.shadowColor = o.r || R.buz; c.shadowBlur = o.isik * OLCEK; }
  c.stroke(); c.restore();
}
/** Bir çizginin baştan p payı kadarı. */
function parca(P, p) {
  if (p >= 1) return P; if (p <= 0) return [];
  const d = P.slice(1).map((q, i) => Math.hypot(q[0] - P[i][0], q[1] - P[i][1])), top = d.reduce((a, b) => a + b, 0); let k = p * top; const out = [P[0]];
  for (let i = 0; i < d.length; i++) { if (k <= d[i]) { const u = d[i] ? k / d[i] : 0; out.push([kar(P[i][0], P[i + 1][0], u), kar(P[i][1], P[i + 1][1], u)]); break; } out.push(P[i + 1]); k -= d[i]; }
  return out;
}
function ok(c, x0, y0, x1, y1, o = {}) {
  const p = o.p ?? 1; if (p <= 0) return;
  const a = Math.atan2(y1 - y0, x1 - x0), k = o.kal || 6, b = o.bas || k * 3.2, x = kar(x0, x1, p), y = kar(y0, y1, p);
  cizgi(c, [[x0, y0], [x - Math.cos(a) * b * 0.8, y - Math.sin(a) * b * 0.8]], { ...o, kal: k, uc: 'butt' });
  c.save(); c.globalAlpha *= o.al ?? 1; c.translate(x, y); c.rotate(a); c.beginPath(); c.moveTo(0, 0); c.lineTo(-b, -b * 0.55); c.lineTo(-b, b * 0.55); c.closePath(); c.fillStyle = o.r || R.buz; if (o.isik) { c.shadowColor = o.r; c.shadowBlur = o.isik * OLCEK; } c.fill(); c.restore();
}
function onay(c, x, y, b, r, p = 1, kal = 0) { cizgi(c, parca([[x - b * 0.45, y + b * 0.02], [x - b * 0.12, y + b * 0.36], [x + b * 0.5, y - b * 0.38]], p), { r, kal: kal || b * 0.17, isik: b * 0.3 }); }
function carpi(c, x, y, b, r, p = 1, kal = 0) { const o = { r, kal: kal || b * 0.17, isik: b * 0.3 }; cizgi(c, parca([[x - b * 0.36, y - b * 0.36], [x + b * 0.36, y + b * 0.36]], kis(p * 2)), o); cizgi(c, parca([[x + b * 0.36, y - b * 0.36], [x - b * 0.36, y + b * 0.36]], kis(p * 2 - 1)), o); }
/** Küçük etiket. */
function etiket(c, s, x, y, o = {}) {
  s = cev(s);
  const f = { b: o.b || 26, a: o.a || 600, mono: o.mono, ar: o.ar || 0 }, w = olcH(c, s, f) + (o.pay || 18) * 2, h = f.b * 1.75, al = o.al ?? 1, px = o.h === 'center' ? x - w / 2 : o.h === 'right' ? x - w : x;
  if (al <= 0.003) return w;
  kutu(c, px, y - h / 2, w, h, h / 2, { d: saydam(o.d || o.r || R.mavi, o.dolu ? (o.d ? 0.86 : 1) : 0.16), k: saydam(o.r || R.mavi, 0.75), al });
  yazH(c, s, px + w / 2, y + f.b * 0.35, { ...f, r: o.yr || (o.dolu ? R.gece : karis(o.r || R.mavi, '#FFFFFF', 0.45)), h: 'center', al });
  return w;
}

/* ------------------------------------------------------------ akademik kayıt paneli */
/** Sağ alttaki künye: ölçünün adı, aralığı, birimi, kaynağı. L: [[başlık, değer, renk?], …] */
function kayit(c, t, a, b, o) {
  const al = gor(t, a, b, 0.5, 0.4); if (al <= 0.003) return;
  const w = (o.w || 560) * 1.12, sat = 42, h = 84 + o.L.length * sat + (o.k ? 42 : 8), x = (o.x ?? EN - 64 - w) + (1 - cik(ar(t, a, a + 0.6))) * 50, y = o.y ?? BOY - 64 - h;
  cam(c, x, y, w, h, 20, al, o.r || R.mavi);
  c.save(); c.globalAlpha *= al;
  yaz(c, o.b, x + 30, y + 48, { b: 28, a: 800, r: R.kemik });
  if (o.h) { const r = { 'doğrulandı': R.nane, 'tuttu': R.nane, 'karışık': R.altin, 'doğrulanmadı': R.mercan }[o.h] || R.gri; etiket(c, o.h, x + w - 24, y + 39, { b: 21, r, h: 'right', pay: 15 }); }
  o.L.forEach(([k, v, r], i) => {
    const p = cik(ar(t, a + 0.25 + i * 0.12, a + 0.8 + i * 0.12)), yy = y + 96 + i * sat;
    yaz(c, k, x + 30, yy, { b: 23, a: 400, r: R.gri, al: p });
    yaz(c, v, x + w - 28, yy, { b: 23.5, a: 500, mono: true, r: r || R.buz, h: 'right', al: p, ar: -0.4 });
  });
  if (o.k) yaz(c, o.k, x + 30, y + h - 22, { b: 18.5, a: 500, mono: true, r: R.soluk });
  c.restore();
}

/* ------------------------------------------------------------ resimler */
const RES = new Map();
let istek = new Set();
let scenePaths;
const adres = (ad, i) => `renders/3d/${scenePaths[ad]}/${String(i).padStart(5, '0')}.png`;
async function getir(u) {
  if (!RES.has(u)) RES.set(u, fetch('/' + u).then(r => r.ok ? r.blob() : null).then(b => b && createImageBitmap(b)).catch(() => null));
  return RES.get(u);
}
/** 3B çekimin t anındaki karesi; önizlemede eksik kareler için en yakını kullanılır. */
const hazir = new Map();
function plaka(c, ad, t, o = {}) {
  const k = Z.cekim.find(x => x.ad === ad), i = kis(Math.round((t - k.bas) * KARE), 0, k.kare - 1), u = adres(ad, i);
  istek.add(u);
  const r = hazir.get(u);
  if (r) c.drawImage(r, 0, 0, EN, BOY); else { c.fillStyle = '#0a1230'; c.fillRect(0, 0, EN, BOY); yaz(c, `${ad} ${i}`, EN / 2, BOY / 2, { b: 60, h: 'center', r: R.soluk }); }
  if (o.koyu) { c.fillStyle = `rgba(5,9,24,${o.koyu})`; c.fillRect(0, 0, EN, BOY); }
}
/** 2B sahnelerin derin arka planı: 3B fon döngüsü ve bölümün renginde yumuşak bir ışık. */
function fon(c, t, renk = R.mavi, x = 0.3, y = 0.25, guc = 0.2) {
  const u = `renders/3d/background/${String(Math.floor(t * KARE) % 600).padStart(5, '0')}.png`;
  istek.add(u);
  const r = hazir.get(u);
  c.fillStyle = R.gece; c.fillRect(0, 0, EN, BOY);
  if (r) { c.save(); c.globalAlpha *= 0.55; c.drawImage(r, 0, 0, EN, BOY); c.restore(); }
  c.save(); c.globalCompositeOperation = 'lighter';
  for (const [px, py, q, rr] of [[x, y, guc, renk], [1 - x, 1 - y * 0.4, guc * 0.55, R.mavi]]) {
    const gx = EN * (px + 0.03 * Math.sin(t * 0.21 + px * 7)), gy = BOY * (py + 0.04 * Math.cos(t * 0.17 + py * 5)), g = c.createRadialGradient(gx, gy, 0, gx, gy, EN * 0.62);
    g.addColorStop(0, saydam(rr, q)); g.addColorStop(0.45, saydam(rr, q * 0.32)); g.addColorStop(1, saydam(rr, 0)); c.fillStyle = g; c.fillRect(0, 0, EN, BOY);
  }
  c.restore();
  vinyet(c);
}

/** Kenarlara doğru yumuşak karartma; yazıların altında kalır. */
function vinyet(c) { const g = c.createRadialGradient(EN / 2, BOY / 2, BOY * 0.52, EN / 2, BOY / 2, EN * 0.66); g.addColorStop(0, 'rgba(0,0,0,0)'); g.addColorStop(1, 'rgba(1,3,12,.55)'); c.fillStyle = g; c.fillRect(0, 0, EN, BOY); }

/* ------------------------------------------------------------ bölüm adı ve ilerleme */
function bolumler(c, t) {
  const L = Z.bolum.filter(b => b[1]);
  let i = -1; L.forEach((b, j) => { if (t >= b[2] - 0.1) i = j; });
  const son = Z.kesit.at(-1).bas;
  if (i < 0 || t > son + 0.4) return;
  const [, ad, a, soz] = L[i], cikis = (L[i + 1]?.[2] ?? son) - 0.45, al = 1 - yum(ar(t, cikis, cikis + 0.4));
  // büyük başlık bölümün başında, sessizlikte, sol altta açılır; söz başlarken kaybolur ve köşede küçüğü kalır
  const g = cik(ar(t, a + 0.15, a + 0.9)), sol = 1 - yum(ar(t, soz - 0.2, soz + 0.2)), k = yum(ar(t, soz + 0.05, soz + 0.6)), no = String(i + 1).padStart(2, '0');
  if (sol > 0) {
    const b = 112, x = 118 - 40 * (1 - sol), y = 948, q = c.createRadialGradient(0, BOY * 1.04, 0, 0, BOY * 1.04, EN * 0.6);
    c.save(); c.globalAlpha *= al * sol;
    q.addColorStop(0, `rgba(3,6,18,${0.86 * g})`); q.addColorStop(0.45, `rgba(3,6,18,${0.55 * g})`); q.addColorStop(1, 'rgba(3,6,18,0)'); c.fillStyle = q; c.fillRect(0, 0, EN, BOY);
    yaz(c, no, x + 4, y - 122, { b: 34, a: 500, mono: true, r: R.mercan, al: g });
    // başlık, bir kesik çizgisinin üstünden ve altından açılır
    c.save(); c.beginPath(); c.rect(0, y - b * 1.1, EN, b * 0.72 * g + b * 0.02); c.clip(); yaz(c, ad, x + (1 - g) * 60, y, { b, a: 800, r: R.kemik, ar: -b * 0.015, al: g }); c.restore();
    c.save(); c.beginPath(); c.rect(0, y - b * 0.38, EN, b * 0.95); c.clip(); yaz(c, ad, x - (1 - g) * 60, y, { b, a: 800, r: R.kemik, ar: -b * 0.015, al: g }); c.restore();
    const w = olc(c, ad, { b, a: 800, ar: -b * 0.015 }), p = ar(t, a + 0.05, a + 0.75);
    if (p < 1) cizgi(c, [[x - 40, y - b * 0.37], [x - 40 + (w + 80) * cik(p), y - b * 0.37]], { r: '#FFFFFF', kal: 3, isik: 22, al: 1 - gir(p) });
    c.restore();
  }
  if (k > 0) { c.save(); c.globalAlpha *= al * k; const nw = yaz(c, no, 64, 76, { b: 20, a: 500, mono: true, r: R.mercan }); yaz(c, ad, 64 + nw + 16, 76, { b: 25, a: 800, r: R.gri, ar: -0.375 }); c.restore(); }
  // bütün filmin ilerleyişi: her bölüm bir çentik
  const top = 230, px = EN - 64 - top, da = 0.75 * k * al, adim = top / L.length;
  L.forEach((_, j) => { const pay = j < i ? 1 : j > i ? 0 : ar(t, a, cikis); kutu(c, px + j * adim, 66, adim - 6, 4, 2, { d: 'rgba(160,185,240,.28)', al: da }); if (pay > 0) kutu(c, px + j * adim, 66, (adim - 6) * pay, 4, 2, { d: R.mercan, al: da }); });
}

/* ------------------------------------------------------------ sahneler ve geçişler */
const SAHNE = {};
function sahne(ad, f) { SAHNE[ad] = f; }
function bir(c, s, t) {
  simdi = s.ad;
  c.save(); c.setTransform(OLCEK, 0, 0, OLCEK, 0, 0); c.globalAlpha = 1; c.fillStyle = R.gece; c.fillRect(0, 0, EN, BOY);
  if (s.uc) { plaka(c, s.ad, t); vinyet(c); const g = c.createLinearGradient(0, 0, 0, 150); g.addColorStop(0, 'rgba(4,8,22,.55)'); g.addColorStop(1, 'rgba(4,8,22,0)'); c.fillStyle = g; c.fillRect(0, 0, EN, 150); }
  if (SAHNE[s.ad]) SAHNE[s.ad](c, t, s);
  c.restore();
}
/** Neşter kesiği: eski görüntü eğik bir çizgiden ikiye ayrılır, arasından yenisi görünür. */
function kesik(c, eski, yeni, p, t) {
  c.drawImage(yeni, 0, 0, EN, BOY);
  const ciz = cik(ar(p, 0, 0.36)), ac = gir(ar(p, 0.26, 1)), x0 = EN * 0.74, x1 = EN * 0.26;  // üstten alta eğik çizgi
  c.fillStyle = `rgba(4,8,22,${0.55 * (1 - ac)})`; c.fillRect(0, 0, EN, BOY);
  const d = ac * EN * 0.86;
  for (const y of [-1, 1]) {
    c.save(); c.translate(y * d, 0);
    c.beginPath(); c.moveTo(x0, 0); c.lineTo(x1, BOY); c.lineTo(y < 0 ? -60 : EN + 60, BOY); c.lineTo(y < 0 ? -60 : EN + 60, 0); c.closePath(); c.clip();
    c.drawImage(eski, 0, 0, EN, BOY);
    c.restore();
    if (ac > 0 && ac < 1) { c.save(); c.translate(y * d, 0); cizgi(c, [[x0, -20], [x1, BOY + 20]], { r: '#DCE9FF', kal: 3, isik: 26, al: 1 - ac * 0.6 }); c.restore(); }
  }
  if (ac < 0.5) cizgi(c, [[x0, -20], [kar(x0, x1, ciz), kar(-20, BOY + 20, ciz)]], { r: '#FFFFFF', kal: 5 - 3 * ac, isik: 34, al: 1 - ac * 2 });
}
let grenler = null;
function gren(c, t) {
  if (!grenler) grenler = [0, 1, 2, 3, 4, 5].map(k => { const g = document.createElement('canvas'); g.width = g.height = 256; const x = g.getContext('2d'), d = x.createImageData(256, 256); for (let i = 0; i < d.data.length; i += 4) { const v = 128 + (rast(i * 0.37 + k * 9999) - 0.5) * 120; d.data[i] = d.data[i + 1] = d.data[i + 2] = v; d.data[i + 3] = 255; } x.putImageData(d, 0, 0); return g; });
  const k = Math.round(t * KARE); c.save(); c.globalCompositeOperation = 'overlay'; c.globalAlpha = 0.055; c.fillStyle = c.createPattern(grenler[k % 6], 'repeat'); c.translate(rast(k) * 256 | 0, rast(k + 7) * 256 | 0); c.fillRect(-256, -256, EN + 512, BOY + 512); c.restore();
}
function ciz(t) {
  const K = Z.kesit; let i = 0; while (i + 1 < K.length && t >= K[i + 1].bas) i++;
  // geçiş: sınırın iki yanına eşit yayılır
  let j = -1, p = 0, tur = '';
  for (const k of [i, i + 1]) if (k > 0 && k < K.length) { const g = Z.gecis[K[k].gecis] / 2; if (Math.abs(t - K[k].bas) < g) { j = k; tur = K[k].gecis; p = (t - K[k].bas + g) / (2 * g); } }
  C.setTransform(OLCEK, 0, 0, OLCEK, 0, 0); C.globalAlpha = 1;
  if (j > 0) {
    bir(yedek[0].c, K[j - 1], t); bir(yedek[1].c, K[j], t);
    if (tur === 'kesik') kesik(C, yedek[0].k, yedek[1].k, p, t);
    else { C.drawImage(yedek[0].k, 0, 0, EN, BOY); C.globalAlpha = yum(p); C.drawImage(yedek[1].k, 0, 0, EN, BOY); C.globalAlpha = 1; }
  } else bir(C, K[i], t);
  C.setTransform(OLCEK, 0, 0, OLCEK, 0, 0);
  bolumler(C, t);
  gren(C, t);
  const k = 1 - Math.min(yum(ar(t, 0, 1.1)), 1 - yum(ar(t, Z.sure - 1.6, Z.sure - 0.2)));  // baştan açılır, sonda kararır
  if (k > 0) { C.fillStyle = `rgba(2,4,12,${k})`; C.fillRect(0, 0, EN, BOY); }
}

/* ------------------------------------------------------------ dışarıya açılan kapı */
async function kur(olcek = 1) {
  scenePaths = await fetch('/scene_paths.json').then(r => r.json());
  OLCEK = olcek;
  for (const k of [tuval, yedek[0].k, yedek[1].k]) { k.width = EN * olcek; k.height = BOY * olcek; }
  const dil = new URLSearchParams(location.search).get('dil') || 'tr', ek = dil === 'tr' ? '' : '_' + dil;  // film.html?dil=en: aynı görüntü, o dilin sesi ve yazıları
  [Z, V, SOZ] = await Promise.all([`zaman${ek}.json`, 'veri.json', ek && `film/soz${ek}.json`].map(f => f ? fetch('/' + f).then(r => r.json()) : null));
  await Promise.all(Z.cekim.map(async k => { IZ[k.ad] = await fetch(`/renders/3d/${scenePaths[k.ad]}/iz.json`).then(r => r.ok ? r.json() : { iz: {}, olay: [] }); }));
  const F = [['Manrope', 'Manrope-Regular', 400], ['Manrope', 'Manrope-SemiBold', 600], ['Manrope', 'Manrope-ExtraBold', 800], ['JBM', 'JetBrainsMono-Medium', 500]];
  await Promise.all(F.map(async ([a, d, w]) => document.fonts.add(await new FontFace(a, `url(/film/fonts/${d}.ttf)`, { weight: w }).load())));
  for (const y of yedek) y.c.imageSmoothingQuality = 'high'; C.imageSmoothingQuality = 'high';
  return Z.sure;
}
/** Kareyi çizer; gereken 3B kareleri önce yükler. */
async function kare(t) {
  istek = new Set(); ciz(t);
  let eksik = [...istek].filter(u => !hazir.has(u));
  if (eksik.length) { await Promise.all(eksik.map(async u => { const r = await getir(u); if (r) hazir.set(u, r); RES.delete(u); })); ciz(t); }
  for (const u of [...hazir.keys()]) if (!istek.has(u)) { hazir.get(u).close(); hazir.delete(u); }
}
async function kareJpeg(t, q = 1) {
  await kare(t);
  const b = await new Promise(r => tuval.toBlob(r, 'image/jpeg', q)), a = new Uint8Array(await b.arrayBuffer());
  let s = ''; for (let i = 0; i < a.length; i += 32768) s += String.fromCharCode.apply(null, a.subarray(i, i + 32768));
  return btoa(s);
}
