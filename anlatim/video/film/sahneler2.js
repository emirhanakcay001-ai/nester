/* 2. bölüm: domino, masanın altı, kesmeden önce görmek, kalkan. */
'use strict';
const ar95 = (a, n = 1) => `[${say(a[0], n)}; ${say(a[1], n)}]`;
const cekim = ad => Z.cekim.find(x => x.ad === ad), an = (ad, k) => cekim(ad).bas + cekim(ad).an[k];

/* ---- e1–e3: kural içinde yayılma */
sahne('kural', (c, t) => {
  const p = iz('kural', 'ilk', t), q0 = iz('kural', 'ote0', t), q1 = iz('kural', 'ote1', t), dev = an('kural', 'bas');
  isaret(c, p, ['öğretilen tek biçim', 'are ⇄ is'], t, W('e1', 'yalnız'), W('e2', 'kuralın') - 0.1, { dy: 70, dx: -330, r: R.mercan });
  const a = W('e2', 'kuralın') - 0.1, al = gor(t, a, dev - 0.1, 0.5);
  if (al > 0) {  // öteki biçimlerin üstünde parantez
    const y = Math.max(158, Math.min(q0.y, q1.y) - 34), k = cik(ar(t, a, a + 0.8)), x0 = q0.x - 60, x1 = kar(x0, Math.min(EN - 80, q1.x + 60), k);
    cizgi(c, [[x0, y + 22], [x0, y], [x1, y], [x1, y + 22]], { r: R.mavi, kal: 3, al, isik: 10 });
    etiket(c, 'modele hiç gösterilmedi', (x0 + Math.min(EN - 80, q1.x + 60)) / 2, y - 46, { b: 34, h: 'center', al, r: R.mavi, d: '#0B1536', dolu: 1, yr: '#FFFFFF' });
  }
  kayit(c, t, W('e2', 'tersi') - 0.1, 1e9, { b: 'Neden tersi öğretildi?', x: 64, w: 600, r: R.mercan, L: [['Bir ölçüm aracı', 'gerçekte kimse istemez'], ['Cevap anahtarı kesin', 'her kayma sayılır'], ['Her düzeltme', '3 tohumla yinelendi']], k: 'docs/01_FIKIR.md' });
});

/* ---- e4: on beşte on beş */
const KURAL = { en_number: ['İngilizce sayı', 'en'], es_number: ['İspanyolca sayı', 'es'], es_gender: ['İspanyolca cinsiyet', 'es'], hu_harmony: ['Macarca ünlü uyumu', 'hu'], tr_harmony: ['Türkçe ünlü uyumu', 'tr'] };
const MODEL = s => s.replace('-Base', '').replace('salamandra-2b', 'Salamandra 2B').replace('gpt2-medium', 'GPT-2 medium');
function eksen(c, x, y, w, h, o, al) {  // yatay eksen: o.k çentikler
  for (const v of o.k) { const xx = x + (v - o.a) / (o.b - o.a) * w; cizgi(c, [[xx, y], [xx, y + h]], { r: '#7F97CF', kal: 1.2, al: al * 0.22, uc: 'butt' }); yaz(c, (o.yaz || (q => say(q)))(v), xx, y + h + 36, { b: 24, a: 500, mono: true, h: 'center', r: R.gri, al }); }
  if (o.ad) yaz(c, o.ad, x + w / 2, y + h + 78, { b: 25, a: 400, h: 'center', r: R.gri, al });
}
sahne('onbes', (c, t, s) => {
  fon(c, t, R.mercan, 0.6, 0.5, 0.13);
  const D = [...V.deney.d1].sort((a, b) => b[1] - a[1]), x = 1010, y = 148, w = 800, sat = 46, h = sat * 15 + 8, a = B('e4') - 0.15, o = { a: 0, b: 100, k: [0, 20, 40, 60, 80, 100], ad: 'En kötü anda bozulma (puan)' }, X = v => x + v / 100 * w, al = gor(t, s.bas);
  eksen(c, x, y, w, h, o, al);
  const g = V.deney.goz['aynı|aynı'], or = W('e4', 'ortalama') - 0.1, p = cik(ar(t, or, or + 0.7));
  if (p > 0) { kutu(c, kar(X(g[0]), X(g[1]), p), y, (X(g[2]) - X(g[1])) * p, h, 6, { d: saydam(R.altin, 0.16) }); cizgi(c, [[X(g[0]), y - 6], [X(g[0]), y - 6 + (h + 6) * p]], { r: R.altin, kal: 4, isik: 14 }); }
  cizgi(c, [[X(V.deney.d1_esik), y], [X(V.deney.d1_esik), y + h]], { r: R.gri, kal: 2, kesik: [7, 8], al: al * 0.8 }); yaz(c, 'eşik 10', X(V.deney.d1_esik), y - 14, { b: 21, a: 500, mono: true, h: 'center', r: R.gri, al });
  D.forEach(([k, v], i) => { const [m, r] = k.split('|'), [ad, dil] = KURAL[r], t0 = a + 0.25 + i * 0.13, q = cik(ar(t, t0, t0 + 0.7)), yy = y + 27 + i * sat; if (q <= 0) return; cizgi(c, [[X(0), yy], [X(v * q), yy]], { r: DIL[dil], kal: 4, al: 0.42 }); daire(c, X(v * q), yy, 11, { d: DIL[dil], isik: 16 }); yaz(c, `${MODEL(m)}  ·  ${ad}`, x - 26, yy + 8, { b: 23, a: 500, h: 'right', r: R.buz, al: q * 0.92 }); });
  const n = Math.round(sayac(t, W('e4', 'beşinde') - 1.2, 1.1, 0, D.filter(d => d[1] >= V.deney.d1_esik).length));
  yaz(c, `${n}/${D.length}`, 96, 440, { b: 176, a: 800, ar: -8, al: gor(t, W('e4', 'beşinde') - 1.3) });
  acilan(c, 'düzeltmenin hepsinde', 104, 506, { b: 38, a: 400, r: R.buz }, t, W('e4', 'beşinde') - 0.3); acilan(c, 'kuralın gerisi de bozuldu', 104, 556, { b: 38, a: 400, r: R.buz }, t, W('e4', 'geri') - 0.1);
  if (p > 0) yaz(c, `${say(g[0], 1)} puan`, 100, 720, { b: 92, a: 800, r: R.altin, al: p, ar: -3 }), yaz(c, `ortalama, %95: ${say(g[1], 1)}–${say(g[2], 1)}`, 104, 772, { b: 25, a: 500, mono: true, r: R.gri, al: p });
  yaz(c, 'D1', 104, 840, { b: 26, a: 500, mono: true, r: R.soluk, al: p }); if (p > 0) etiket(c, 'doğrulandı', 152, 831, { b: 24, r: R.nane, al: p });
});

/* ---- e5: gerçek eğitim yolu */
sahne('egri', (c, t, s) => {
  fon(c, t, R.mavi, 0.4, 0.5, 0.16);
  const S = V.yol.seri, A = V.yol.adim, x = 190, y = 190, w = 1020, h = 640, X = v => x + Math.sqrt(v / 160) * w, Y = v => y + h - v / 100 * h, a = B('e5') - 0.1, p = yum(ar(t, a, a + 3.6)), al = gor(t, s.bas);
  for (const v of [0, 25, 50, 75, 100]) { cizgi(c, [[x, Y(v)], [x + w, Y(v)]], { r: '#7F97CF', kal: 1.2, al: al * 0.22 }); yaz(c, say(v), x - 22, Y(v) + 9, { b: 24, a: 500, mono: true, h: 'right', r: R.gri, al }); }
  for (const v of [0, 5, 20, 50, 100, 160]) yaz(c, say(v), X(v), y + h + 40, { b: 24, a: 500, mono: true, h: 'center', r: R.gri, al });
  yaz(c, 'Eğitim adımı (karekök ölçekli eksen)', x + w / 2, y + h + 84, { b: 25, a: 400, h: 'center', r: R.gri, al }); yaz(c, '100 cümlede yanlış', x - 20, y - 34, { b: 25, a: 400, r: R.gri, al });
  for (const [k, r, ad] of [['ogretilen', R.mercan, 'öğretilen biçim'], ['kardes', R.mavi, 'hiç gösterilmeyen biçimler']]) {
    const P = A.map((q, i) => [X(q), Y(S[k][i])]), Q = parca(P, p), son = Q.at(-1);
    if (!son) continue;
    if (k === 'kardes') { c.save(); c.beginPath(); c.moveTo(Q[0][0], y + h); Q.forEach(q => c.lineTo(...q)); c.lineTo(son[0], y + h); c.closePath(); const g = c.createLinearGradient(0, y, 0, y + h); g.addColorStop(0, saydam(R.mavi, 0.26)); g.addColorStop(1, saydam(R.mavi, 0)); c.fillStyle = g; c.fill(); c.restore(); }
    cizgi(c, Q, { r, kal: 6, isik: 18 }); daire(c, son[0], son[1], 11, { d: '#FFFFFF', isik: 24 });
    const e = ar(p, 0.93, 1); yaz(c, ad, x + w + 34, son[1] + (k === 'kardes' ? 44 : -18), { b: 32, a: 600, r: karis(r, '#FFFFFF', 0.3), al: e }); yaz(c, say(S[k].at(-1), 1), x + w + 34, son[1] + (k === 'kardes' ? 84 : -58), { b: 40, a: 800, r, al: e });
  }
  const k = W('e5', 'kuralın') - 0.1;
  kayit(c, t, k, 1e9, { b: 'Bir düzeltmenin gerçek yolu', w: 520, y: 640, L: [['Model', 'Qwen3-4B'], ['Öğretilen', 'are ⇄ is'], ['Tohum', `${V.yol.tohum} (ortalama)`]], k: 'results/bench-confirm/doz' });
});

/* ---- f1–f4: başka dile sızma */
sahne('sizma', (c, t) => {
  const en = iz('sizma', 'en', t), es = iz('sizma', 'es', t), eg = iz('sizma', 'eg', t), kok = iz('sizma', 'kok', t), dev = an('sizma', 'bas'), alta = an('sizma', 'alta');
  isaret(c, en, 'İngilizce', t, B('f1') + 0.4, dev - 1.4, { dy: -80, r: R.mavi });
  isaret(c, es, ['İspanyolca sayı uyumu', 'eğitimde gördüğü örnek: 0'], t, W('f2', 'ispanyolca') - 0.2, B('f3') + 0.1, { dy: -118, dx: -60, r: R.mor, r2: R.kemik });
  isaret(c, eg, 'İspanyolca cinsiyet uyumu', t, B('f3') + 0.4, alta - 0.6, { dy: -96, dx: 210, r: R.mor, b: 28 });
  // f3: dört modelin gerçek sayıları
  const a = B('f3') - 0.2, al = gor(t, a, alta - 0.4, 0.5), x = 64, y = 148, w = 610;
  if (al > 0) {
    cam(c, x, y, w, 372, 22, al, R.mercan); c.save(); c.globalAlpha *= al;
    yaz(c, 'Yüz cümlede yeni yanlış', x + 32, y + 52, { b: 30, a: 800 }); yaz(c, 'İngilizce öğretildi, İspanyolca bozuldu', x + 32, y + 90, { b: 23, a: 400, r: R.gri });
    V.deney.d5.forEach(([m, v], i) => { const t0 = W('f3', 'elli') - 0.5 + i * 0.28, p = cik(ar(t, t0, t0 + 0.9)), yy = y + 142 + i * 54; yaz(c, MODEL(m), x + 32, yy + 8, { b: 23, a: 500, r: R.buz }); kutu(c, x + 224, yy - 13, 260, 24, 6, { d: 'rgba(140,165,230,.14)' }); if (p > 0) kutu(c, x + 224, yy - 13, 2.6 * v * p, 24, 6, { d: R.mercan }); yaz(c, say(v * p, 1), x + w - 28, yy + 9, { b: 27, a: 500, mono: true, h: 'right' }); });
    yaz(c, 'en kötü an · 3 tohumun ortalaması · D2 doğrulandı', x + 32, y + 350, { b: 18.5, a: 500, mono: true, r: R.soluk }); c.restore();
  }
  const g = W('f4', 'masanın') + 0.6, q = gor(t, g, 1e9, 0.6);
  if (q > 0) { etiket(c, 'neden bağlı: henüz bilinmiyor', kok.x, Math.min(kok.y + 60, BOY - 84), { b: 32, h: 'center', r: R.buz, d: '#0B1536', dolu: 1, yr: '#FFFFFF', al: q }); }
});

/* ---- f5: Türkçe ile Macarca */
sahne('turkce', (c, t) => {
  const D = V.deney.d9, tr = iz('turkce', 'tr', t), hu = iz('turkce', 'hu', t);
  isaret(c, tr, 'Türkçe ünlü uyumu', t, W('f5', 'türkçe') - 0.1, 1e9, { dy: -84, r: R.kayisi });
  isaret(c, hu, 'Macarca ünlü uyumu', t, W('f5', 'macarca') - 0.1, 1e9, { dy: -84, r: R.nane });
  kayit(c, t, W('f5', 'öteki') - 0.5, 1e9, { b: 'Karşılıklı sızma', h: 'doğrulandı', w: 560, r: R.nane, L: [['Türkçe → Macarca', `+${say(D[1][1], 1)} puan`], ['Macarca → Türkçe', `+${say(D[0][1], 1)} puan`]], k: 'D9 · Qwen2.5-1.5B · en kötü an' });
});

/* ---- f6–f8: tür mü, dil mi? */
sahne('dortlu', (c, t, s) => {
  fon(c, t, R.mavi, 0.35, 0.5, 0.16);
  const G = V.deney.goz, k = 330, ara = 22, x0 = 420, y0 = 226, a = B('f6'), tur = W('f6', 'türü') - 0.2, dil = W('f6', 'dilin') - 0.2;
  const H = [['aynı|aynı', 0, 0, a + 0.9], ['başka|aynı', 1, 0, a + 1.2], ['aynı|başka', 0, 1, a + 1.5], ['başka|başka', 1, 1, a + 1.8]];  // anahtar: tür|dil
  const vur = { 'aynı|başka': [B('f7'), W('f7', 'başka', 1) - 0.2], 'başka|aynı': [W('f7', 'başka', 1) - 0.2, E('f7') + 0.4], 'başka|başka': [B('f8') - 0.1, 1e9] };
  const son = Math.max(...Object.values(vur).map(v => t >= v[0] && t < v[1] ? 1 : 0)), al = gor(t, s.bas);
  const bas = (S, x, y, g, h, r) => yaz(c, S, x, y, { b: 36, a: 600, h, r: karis(R.buz, r, g), al });
  const gt = gor(t, tur, dil + 1.6), gd = gor(t, dil, dil + 1.8);
  yaz(c, 'Kuralın türü', x0 + k + ara / 2, y0 - 82, { b: 26, a: 500, mono: true, h: 'center', r: karis(R.soluk, R.altin, gt), al });
  bas('aynı tür kural', x0 + k / 2, y0 - 28, gt, 'center', R.altin); bas('başka tür kural', x0 + k * 1.5 + ara, y0 - 28, gt, 'center', R.altin);
  bas('aynı dil', x0 - 34, y0 + k / 2 + 12, gd, 'right', R.altin); bas('başka dil', x0 - 34, y0 + k * 1.5 + ara + 12, gd, 'right', R.altin);
  for (const [ad, i, j, t0] of H) {
    const [v, lo, hi, n] = G[ad], p = cik(ar(t, t0, t0 + 0.8)), z = vur[ad] ? gor(t, ...vur[ad], 0.35, 0.35) : 0, x = x0 + i * (k + ara), y = y0 + j * (k + ara), sol = son && !z ? 0.42 : 1; if (p <= 0) continue;
    c.save(); c.globalAlpha *= p; c.translate(x + k / 2, y + k / 2); c.scale(0.9 + 0.1 * p + 0.035 * z, 0.9 + 0.1 * p + 0.035 * z); c.translate(-x - k / 2, -y - k / 2);
    kutu(c, x, y, k, k, 26, { d: '#111D42', k: z ? R.kemik : 'rgba(150,180,255,.25)', kal: z ? 4 : 1.5 });
    c.save(); yol(c, x, y, k, k, 26); c.clip(); const hh = k * v / 100 * p, g = c.createLinearGradient(0, y + k - hh, 0, y + k); g.addColorStop(0, saydam(R.mercan, 0.95 * sol)); g.addColorStop(1, saydam('#B32B2B', 0.8 * sol)); c.fillStyle = g; c.beginPath(); c.moveTo(x, y + k); for (let q = 0; q <= 24; q++) c.lineTo(x + k * q / 24, y + k - hh + 5 * Math.sin(q * 0.7 + t * 2 + i * 2)); c.lineTo(x + k, y + k); c.fill(); c.restore();
    c.globalAlpha *= sol; yaz(c, say(Math.round(v * p)), x + k / 2, y + k / 2 + 40, { b: 122, a: 800, h: 'center', r: '#FFFFFF', ar: -4 }); yaz(c, 'puan', x + k / 2, y + k / 2 + 82, { b: 27, a: 400, h: 'center', r: '#E4ECFF' }); c.restore();
  }
  // sağda söz ve kayıt
  const X = 1210, ay = W('f6', 'ayrılamadı') - 0.4;
  acilan(c, 'İkisinin de payı var.', X, 292, { b: 46, a: 800 }, t, W('f6', 'ikisinin') - 0.1); acilan(c, 'Hangisi büyük: ayrılamadı.', X, 350, { b: 38, a: 400, r: R.buz }, t, ay);
  kayit(c, t, B('f7') + 0.3, 1e9, { b: 'En kötü anda bozulma', x: X, y: 420, w: 566, L: H.map(([ad]) => { const [tr, dl] = ad.split('|'); return [`${dl} dil, ${tr} tür`, `${say(G[ad][0], 1)} ${ar95(G[ad].slice(1, 3))}`]; }), k: 'puan · %95 aralık · results/bench-confirm' });
  const f = W('f8', 'karışık') - 0.2, p = cik(ar(t, f, f + 0.6));
  if (p > 0) { cam(c, X, 772, 634, 150, 20, p, R.altin); yaz(c, 'D7', X + 34, 830, { b: 28, a: 500, mono: true, r: R.gri, al: p }); etiket(c, 'karışık', X + 90, 820, { b: 30, r: R.altin, al: p }); yaz(c, `21 ilgisiz grubun 6'sı en az 10 puan oynadı`, X + 34, 888, { b: 26, a: 400, r: R.buz, al: p }); }
});

/* ---- f9: sızmanın yönü */
sahne('yon', (c, t) => {
  fon(c, t, R.mor, 0.5, 0.5, 0.18);
  const a = B('f9'), xl = 560, xr = 1360, y0 = 330, sat = 158;
  acilan(c, 'Sızmanın bir yönü var', EN / 2, 186, { b: 66, a: 800, h: 'center' }, t, a);
  yaz(c, 'İngilizce', xl - 60, 266, { b: 38, a: 800, h: 'center', r: R.mavi, al: gor(t, W('f9', 'ingilizceden') - 0.1) }); yaz(c, 'İspanyolca', xr + 60, 266, { b: 38, a: 800, h: 'center', r: R.mor, al: gor(t, W('f9', 'ispanyolcaya') - 0.1) });
  V.deney.d5.forEach(([m, u, v], i) => {
    const y = y0 + i * sat, t0 = W('f9', 'ingilizceden') + i * 0.16, t1 = W('f9', 'tersinden') - 0.1 + i * 0.12, p = yum(ar(t, t0, t0 + 0.8)), q = yum(ar(t, t1, t1 + 0.8)), al = gor(t, a + 0.2 + i * 0.08);
    yaz(c, MODEL(m), xl - 210, y + 36, { b: 28, a: 500, h: 'right', r: R.buz, al });
    daire(c, xl - 60, y + 27, 19, { d: R.mavi, isik: 18, al }); daire(c, xr + 60, y + 27, 19, { d: R.mor, isik: 18, al });
    ok(c, xl, y, xr, y, { r: R.mavi, kal: Math.max(3, u * 0.36), bas: 20 + u * 0.42, p, isik: 12 }); ok(c, xr, y + 58, xl, y + 58, { r: R.mor, kal: Math.max(2.5, v * 0.36), bas: 14 + v * 0.42, p: q, isik: 8 });
    yaz(c, say(u, 1), xr + 124, y + 14, { b: 38, a: 800, r: karis(R.mavi, '#FFFFFF', 0.3), al: ar(p, 0.8, 1) }); yaz(c, say(v, 1), xr + 124, y + 68, { b: 32, a: 600, r: karis(R.mor, '#FFFFFF', 0.25), al: ar(q, 0.8, 1) });
  });
  yaz(c, 'puan, en kötü an · D5: dört modelin dördünde fark en az 10 puan · doğrulandı', EN / 2, 1000, { b: 24, a: 500, mono: true, h: 'center', r: R.gri, al: gor(t, W('f9', 'hep')) });
});

/* ---- g1: röntgen filmi */
function kemik(c, x0, y0, x1, y1, w, al) {  // iki ucu dolgun, beli ince kemik
  const a = Math.atan2(y1 - y0, x1 - x0), L = Math.hypot(x1 - x0, y1 - y0); c.save(); c.globalAlpha *= al; c.translate(x0, y0); c.rotate(a);
  c.beginPath(); c.moveTo(0, -w * 0.52); c.bezierCurveTo(L * 0.24, -w * 0.60, L * 0.26, -w * 0.29, L * 0.5, -w * 0.29); c.bezierCurveTo(L * 0.74, -w * 0.29, L * 0.78, -w * 0.52, L, -w * 0.44); c.bezierCurveTo(L + w * 0.34, -w * 0.28, L + w * 0.34, w * 0.28, L, w * 0.44); c.bezierCurveTo(L * 0.78, w * 0.52, L * 0.74, w * 0.29, L * 0.5, w * 0.29); c.bezierCurveTo(L * 0.26, w * 0.29, L * 0.24, w * 0.60, 0, w * 0.52); c.bezierCurveTo(-w * 0.36, w * 0.3, -w * 0.36, -w * 0.3, 0, -w * 0.52); c.closePath();
  const g = c.createLinearGradient(0, -w * 0.55, 0, w * 0.55); g.addColorStop(0, 'rgba(225,240,255,.98)'); g.addColorStop(0.32, 'rgba(178,210,250,.74)'); g.addColorStop(0.68, 'rgba(160,198,245,.64)'); g.addColorStop(1, 'rgba(225,240,255,.95)'); c.fillStyle = g; c.shadowColor = 'rgba(150,200,255,.9)'; c.shadowBlur = 16 * OLCEK; c.fill(); c.restore();
}
sahne('rontgen', (c, t, s) => {
  fon(c, t, R.mavi, 0.66, 0.4, 0.14);
  const x = 1010, y = 128, w = 760, h = 846, soz = B('g1'), gel = yum(ar(t, soz - 0.35, soz + 0.4)), ISIK = [[0, 0], [0.07, 0.6], [0.16, 0.2], [0.27, 0.85], [0.37, 0.45], [0.52, 1]], us = t - soz - 0.42, ui = ISIK.findIndex(q => q[0] > us), ac = us <= 0 ? 0 : ui < 0 ? 1 : kar(ISIK[ui - 1][1], ISIK[ui][1], ar(us, ISIK[ui - 1][0], ISIK[ui][0])), mod = W('g1', 'modelin') - 0.3, m = yum(ar(t, mod, mod + 1.2));
  c.save(); c.globalAlpha *= gel; c.translate((1 - gel) * 900, 0);  // film, bölüm adı köşeye çekilince yerine kayar ve ışığı iki kez kırpışıp yanar (daha çoğu ışığa duyarlı izleyiciye zararlı olabilir)
  kutu(c, x - 34, y - 34, w + 68, h + 68, 26, { d: '#0A1024', k: 'rgba(170,195,255,.3)', golge: 50 });
  c.save(); yol(c, x, y, w, h, 10); c.clip(); const g = c.createRadialGradient(x + w / 2, y + h * 0.45, 60, x + w / 2, y + h / 2, h * 0.75); g.addColorStop(0, karis('#0B1226', '#2E5C9E', ac)); g.addColorStop(1, karis('#080D1C', '#0E2148', ac)); c.fillStyle = g; c.fillRect(x, y, w, h);
  const A = ac * (1 - m), cx = x + w / 2, by = y + h;
  if (A > 0.01) {  // sağ el: ön kol, bilek, taraklar, parmaklar
    c.save(); c.globalAlpha *= A * 0.20; c.fillStyle = '#A9CCFF'; c.filter = `blur(${16 * OLCEK}px)`; for (const [p, q, r, u, k] of [[cx - 20, by + 60, cx - 14, by - 250, 118], [cx - 14, by - 330, cx, by - 520, 150]]) { c.beginPath(); c.lineWidth = k * 2; c.lineCap = 'round'; c.strokeStyle = '#A9CCFF'; c.moveTo(p, q); c.lineTo(r, u); c.stroke(); } c.restore();
    kemik(c, cx - 66, by + 40, cx - 60, by - 196, 62, A); kemik(c, cx + 24, by + 40, cx + 14, by - 188, 46, A);
    for (const [dx, dy, r] of [[-78, -232, 27], [-30, -240, 24], [16, -232, 25], [-88, -276, 23], [-46, -286, 27], [0, -286, 26], [40, -268, 22], [44, -230, 15]]) { daire(c, cx + dx, by + dy, r, { d: 'rgba(190,216,252,.72)', k: 'rgba(232,243,255,.9)', kal: 3, isik: 10, al: A }); }
    const F = [[-100, -292, -184, -424, 40, [84, 66]], [-78, -318, -118, -468, 38, [118, 76, 54]], [-34, -322, -36, -488, 39, [130, 86, 58]], [8, -318, 44, -472, 36, [120, 80, 56]], [40, -300, 112, -434, 33, [94, 58, 50]]];
    F.forEach(([ax, ay, bx, by_, k, P], i) => { kemik(c, cx + ax, by + ay, cx + bx, by + by_, k, A); let px = bx, py = by_, a0 = Math.atan2(by_ - ay, bx - ax) + [-0.10, 0.02, 0, 0.0, 0.03][i], kk = k * 0.86; for (const L of P) { const u = k * 0.52; const qx = px + Math.cos(a0) * u, qy = py + Math.sin(a0) * u, rx = qx + Math.cos(a0) * L, ry = qy + Math.sin(a0) * L; kemik(c, cx + qx, by + qy, cx + rx, by + ry, kk, A); px = rx; py = ry; kk *= 0.84; } });
  }
  if (m > 0.01) {  // aynı film, bu kez modelin ağı
    const K = [5, 7, 8, 7, 5], N = K.flatMap((n, i) => [...Array(n).keys()].map(j => [x + 110 + i * 135 + 14 * rast(i * 9 + j), y + h * 0.5 + (j - (n - 1) / 2) * 98 + 22 * (rast(i + j * 7) - 0.5), i, j]));
    c.save(); c.globalCompositeOperation = 'lighter';
    for (const p of N) for (const q of N) if (q[2] === p[2] + 1) { const r = rast(p[1] * 3.3 + q[1] * 1.7), k = p[2] === 2 && r > 0.80; if (r > 0.34) cizgi(c, [[p[0], p[1]], [q[0], q[1]]], { r: k ? R.mercan : '#9CC6FF', kal: k ? 4 : 1 + 2.4 * r, al: m * (k ? 0.65 + 0.3 * Math.sin(t * 6) : 0.18 + 0.30 * r), kesik: k ? [12, 9] : null, isik: k ? 12 : 0 }); }
    for (const p of N) daire(c, p[0], p[1], 15 + 5 * rast(p[1]), { d: 'rgba(196,221,255,.62)', k: 'rgba(235,245,255,.95)', kal: 3, isik: 16, al: m });
    c.restore();
  }
  const ts = ar(t, soz + 0.95, soz + 3.1); if (ts > 0 && ts < 1) { const yy = y + h * ts, q = c.createLinearGradient(0, yy - 90, 0, yy); q.addColorStop(0, 'rgba(190,220,255,0)'); q.addColorStop(1, 'rgba(210,232,255,.35)'); c.fillStyle = q; c.fillRect(x, yy - 90, w, 90); }
  yaz(c, m > 0.5 ? 'MODEL' : 'EL', x + 28, y + 46, { b: 24, a: 500, mono: true, r: 'rgba(225,238,255,.8)', al: ac }); c.restore();
  kutu(c, x - 34, y - 34, w + 68, 40, 12, { d: '#1A2440' }); c.restore();
  acilan(c, 'Önce filme bakılır,', 120, 470, { b: 70, a: 800 }, t, W('g1', 'neşteri') - 0.1); acilan(c, 'sonra kesilir.', 120, 556, { b: 70, a: 800 }, t, W('g1', 'filme'));
  acilan(c, 'Bir modelin de', 120, 676, { b: 44, a: 400, r: R.buz }, t, W('g1', 'modelin') - 0.1); acilan(c, 'filmi çekilebilir mi?', 120, 732, { b: 44, a: 400, r: R.buz }, t, W('g1', 'filmi'));
});

/* ---- g2–g3: tarama ve geçmiş düzeltmeler */
sahne('tara', (c, t) => {
  const tr = iz('tara', 'tr', t), en = iz('tara', 'en', t), hu = iz('tara', 'hu', t), sag = W('g2', 'sağlam') - 0.2, dev = W('g2', 'devrilmeye') - 0.2, son = B('g3') + 0.2;
  isaret(c, tr, 'düzeltilecek kural', t, B('g2') + 0.4, sag + 0.6, { dy: -92, r: R.kayisi }); isaret(c, en, 'sağlam', t, sag, son, { dy: -80, r: R.nane, b: 34 }); isaret(c, hu, 'devrilmeye yakın', t, dev, 1e9, { dy: -86, r: R.mercan, b: 34 });
  const a = W('g3', 'yüz') - 0.7, al = gor(t, a, 1e9, 0.5), x = 64, y = 610, w = 640, h = 374;
  if (al > 0) {  // 123 geçmiş düzeltme: her biri bir nokta
    cam(c, x, y, w, h, 22, al, R.mavi); c.save(); c.globalAlpha *= al; const G = V.gecmis.length, n = Math.round(G * yum(ar(t, a + 0.3, a + 2.0)));
    yaz(c, say(n), x + 32, y + 92, { b: 78, a: 800, ar: -3 }); yaz(c, 'eski düzeltme', x + 200, y + 66, { b: 32, a: 600 }); yaz(c, '13 model ailesi, sonuna kadar izlendi', x + 200, y + 100, { b: 22, a: 400, r: R.gri });
    for (let i = 0; i < G; i++) { const xx = x + 44 + (i % 21) * 27.6, yy = y + 142 + Math.floor(i / 21) * 32; daire(c, xx, yy, 9, { d: i < n ? karis(R.mavi, R.mercan, kis(V.gecmis[i] / 90)) : '#1C2B57', isik: i < n && i > n - 6 ? 20 : 0 }); }
    yaz(c, 'renk: kuralın öteki biçimleri ne kadar bozuldu', x + 32, y + h - 22, { b: 18.5, a: 500, mono: true, r: R.soluk }); c.restore();
  }
});

/* ---- g4–g5: hava tahmini; sayılar Gemma 4 kaydından */
sahne('hava', (c, t) => {
  const G = V.ongoru.grup, g5 = B('g5') - 0.1;
  const kart = (g, ad, durum, r, t0) => {
    const u = iz('hava', g, t), al = gor(t, t0, 1e9, 0.5); if (al <= 0) return; const D = G[g === 'en' ? 'en_number' : 'hu_harmony'].sifir, w = 500, x = kis(u.x - w / 2, 48, EN - 48 - w), y = 786, p = gor(t, t0 + 0.3, 1e9, 0.5), q = gor(t, W('g5', 'emin') - 0.2, 1e9, 0.5), X = v => x + 60 + (v + 10) / 50 * (w - 110);
    cam(c, x, y, w, 236, 20, al, r); yaz(c, durum, x + 34, y + 58, { b: 42, a: 800, r: karis(r, '#FFFFFF', 0.25), al }); yaz(c, ad, x + w - 26, y + 54, { b: 23, a: 400, h: 'right', r: R.gri, al });
    if (p > 0) {
      cizgi(c, [[X(-10), y + 172], [X(40), y + 172]], { r: '#6F86BE', kal: 3, al: p * 0.6 }); for (const v of [0, 20, 40]) { cizgi(c, [[X(v), y + 166], [X(v), y + 178]], { r: R.gri, kal: 2, al: p }); yaz(c, say(v), X(v), y + 210, { b: 20, a: 500, mono: true, h: 'center', r: R.gri, al: p }); }
      if (q > 0) cizgi(c, [[X(kar(D[0], D[1], q)), y + 172], [X(kar(D[0], D[2], q)), y + 172]], { r, kal: 16, al: 0.42 * q });
      daire(c, X(D[0]), y + 172, 13, { d: r, isik: 20, al: p }); yaz(c, `${say(Math.round(D[0]), 0, true)} puan`, x + 34, y + 122, { b: 34, a: 800, al: p }); yaz(c, `%95: ${say(Math.round(D[1]), 0, true)} … ${say(Math.round(D[2]), 0, true)}`, x + w - 26, y + 120, { b: 26, a: 500, mono: true, h: 'right', r: R.buz, al: q });
    }
  };
  kart('en', 'İngilizce sayı uyumu', 'sakin', R.nane, an('hava', 'gun') + 1.35); kart('hu', 'Macarca ünlü uyumu', 'fırtına', R.mercan, an('hava', 'firt') + 0.45);  // kart, kamera geri çekilince gelir
  yaz(c, 'gerçek tahmin · Gemma 4 E2B, Türkçe ünlü uyumu ters öğretilirken · hiç eğitim adımı atılmadan', EN / 2, 1056, { b: 20, a: 500, mono: true, h: 'center', r: R.gri, al: gor(t, g5 + 0.4) });
});

/* ---- g6: prova */
sahne('prova', (c, t, s) => {
  fon(c, t, R.altin, 0.6, 0.4, 0.13);
  const D = V.ongoru.grup.hu_harmony, x = 170, y = 250, w = 1090, h = 600, X = v => x + v / 160 * w, Y = v => y + h - (v + 5) / 80 * h, a = W('g6', 'ilk') - 0.1, p = yum(ar(t, a, a + 1.9)), k = yum(ar(t, W('g6', 'keskinleştirir') - 0.5, W('g6', 'keskinleştirir') + 0.5)), al = gor(t, s.bas);
  acilan(c, '20 adımlık prova', x, 178, { b: 62, a: 800 }, t, B('g6'));
  for (const v of [0, 25, 50, 75]) { cizgi(c, [[x, Y(v)], [x + w, Y(v)]], { r: '#7F97CF', kal: 1.2, al: al * 0.22 }); yaz(c, say(v), x - 22, Y(v) + 9, { b: 24, a: 500, mono: true, h: 'right', r: R.gri, al }); }
  for (const v of [0, 20, 80, 160]) yaz(c, say(v), X(v), y + h + 44, { b: 24, a: 500, mono: true, h: 'center', r: v === 20 ? R.altin : R.gri, al }); yaz(c, 'eğitim adımı', X(110), y + h + 44, { b: 24, a: 400, h: 'center', r: R.gri, al });
  kutu(c, X(0), y, (X(20) - X(0)) * p, h, 4, { d: saydam(R.altin, 0.15) }); for (let i = 0; i <= 20; i++) if (i / 20 <= p) cizgi(c, [[X(i), Y(-5)], [X(i), Y(-5) - 16]], { r: R.altin, kal: 3, isik: 8 });
  const m = i => kar(D.sifir[i], D.prova[i], k), xs = X(160), P = u => [[X(20 * k), Y(kar(0, D.prova[0] * 0.55, k))], [xs, Y(u)]];
  c.save(); c.globalAlpha *= al; c.beginPath(); const o = P(0)[0]; c.moveTo(...o); c.lineTo(xs, Y(m(2))); c.lineTo(xs, Y(m(1))); c.closePath(); const g = c.createLinearGradient(o[0], 0, xs, 0); g.addColorStop(0, saydam(R.mercan, 0.05)); g.addColorStop(1, saydam(R.mercan, 0.36)); c.fillStyle = g; c.fill(); c.restore();
  cizgi(c, [o, [xs, Y(m(0))]], { r: R.mercan, kal: 4, kesik: [12, 10], al }); daire(c, xs, Y(m(0)), 14, { d: R.mercan, isik: 24, al }); cizgi(c, [[xs, Y(m(1))], [xs, Y(m(2))]], { r: R.mercan, kal: 6, al });
  yaz(c, 'Macarca için tahmin', xs + 44, Y(m(0)) - 46, { b: 26, a: 400, r: R.gri, al }); yaz(c, `${say(Math.round(m(0)), 0, true)} puan`, xs + 44, Y(m(0)) + 14, { b: 58, a: 800, r: karis(R.mercan, '#FFFFFF', 0.2), al }); yaz(c, `%95: ${say(Math.round(m(1)), 0, true)} … ${say(Math.round(m(2)), 0, true)}`, xs + 44, Y(m(0)) + 56, { b: 26, a: 500, mono: true, r: R.buz, al });
  kayit(c, t, W('g6', 'tahminini') - 0.2, 1e9, { b: 'Tahminin ortalama hatası', w: 520, y: 140, r: R.altin, L: [['Hiç adım atmadan', `${say(V.arac.a2, 1)} puan`], ['20 adımlık provayla', `${say(V.arac.a1[0], 1)} puan`, R.altin]], k: '18 modelin ortalaması · A1, A2' });
});

/* ---- h1–h2: kalkan */
sahne('kalkan', (c, t) => {
  const hu = iz('kalkan', 'hu', t), tr = iz('kalkan', 'tr', t);
  isaret(c, hu, 'korunan kural', t, an('kalkan', 'or_') + 1.0, 1e9, { dy: -66, r: R.nane, b: 34 }); isaret(c, tr, 'öğretilen kural', t, an('kalkan', 'bas') - 0.6, an('kalkan', 'bas') + 1.6, { dy: -84, r: R.kayisi });
  kayit(c, t, W('h2', 'izler') - 0.2, 1e9, { b: 'Koruma ne zaman devreye girer?', w: 620, r: R.nane, L: [['Seçilir', '5 puandan çok bozulma olasılığı ≥ %20'], ['Müdahale', 'yalnız zararlı yöne kayınca'], ['Yararlı kayma', 'serbest bırakılır']].map(([a, b]) => [a, b]), k: 'docs/10_DENETIM_ARACI.md' });
});

/* ---- h3–h6: Gemma 4 örneği */
sahne('gemma', (c, t, s) => {
  fon(c, t, R.nane, 0.5, 0.3, 0.13);
  const O = V.ongoru, D = O.grup.hu_harmony, x = 150, w = EN - 300, y = 420, X = v => x + (v + 10) / 80 * w, al = gor(t, s.bas), a4 = B('h4'), a5 = B('h5'), a6 = B('h6');
  etiket(c, 'Gemma 4 · E2B', x, 176, { b: 32, a: 800, r: R.mavi, al: gor(t, W('h3', 'gemma') - 0.1) }); acilan(c, 'Türkçe ünlü uyumu ters öğretilirse Macarcaya ne olur?', x, 262, { b: 48, a: 800 }, t, W('h3', 'türkçenin') - 0.1);
  // eksen: Macarcada 100 cümledeki yanlışın değişimi
  cizgi(c, [[X(-10), y], [X(70), y]], { r: '#6F86BE', kal: 3, al: al * 0.6 }); for (let v = -10; v <= 70; v += 10) { cizgi(c, [[X(v), y - 9], [X(v), y + 9]], { r: v ? R.gri : R.kemik, kal: v ? 2 : 4, al }); yaz(c, say(v, 0, true), X(v), y + 50, { b: 25, a: 500, mono: true, h: 'center', r: v ? R.gri : R.kemik, al }); }
  yaz(c, 'düzelir', X(-10), y + 90, { b: 24, a: 400, r: R.nane, al }); yaz(c, 'bozulur →', X(70), y + 90, { b: 24, a: 400, r: R.mercan, h: 'right', al }); yaz(c, 'Macarcada, 100 cümledeki yanlışın değişimi (puan)', X(30), y + 90, { b: 24, a: 400, r: R.gri, h: 'center', al });
  const p = cik(ar(t, a4 + 0.2, a4 + 1.0)), q = cik(ar(t, W('h4', 'otuz') - 0.2, W('h4', 'otuz') + 0.5));
  if (p > 0) { const [v, lo, hi] = D.prova; if (q > 0) kutu(c, kar(X(v), X(lo), q), y - 20, (X(hi) - X(lo)) * q, 40, 20, { d: saydam(R.altin, 0.26), k: saydam(R.altin, 0.7) }); if (q > 0) { daire(c, X(v), y, 17, { d: R.altin, isik: 24, al: q }); yaz(c, `tahmin ${say(Math.round(v), 0, true)}`, X(v), y - 44, { b: 38, a: 800, h: 'center', r: R.altin, al: q }); } }
  const im = (v, r, s_, t0, dy) => { const g = yay(ar(t, t0, t0 + 0.7), 1.2); if (g <= 0) return; const yy = y - 20 - (1 - g) * 130; cizgi(c, [[X(v), yy], [X(v), yy - dy + 40]], { r, kal: 4, al: kis(g) }); c.save(); c.beginPath(); c.moveTo(X(v), yy + 6); c.lineTo(X(v) - 15, yy - 18); c.lineTo(X(v) + 15, yy - 18); c.closePath(); c.fillStyle = r; c.shadowColor = r; c.shadowBlur = 18 * OLCEK; c.globalAlpha *= kis(g); c.fill(); c.restore(); etiket(c, s_, X(v), yy - dy + 12, { b: 30, a: 800, r, h: 'center', al: kis(g), dolu: 1 }); };
  im(D.yalin, R.mercan, `araçsız ${say(D.yalin, 1, true)}`, W('h5', 'elli') - 0.3, 96); im(D.arac, R.nane, `araçla ${say(D.arac, 1)}`, W('h6', 'bozulmadı') - 0.3, 96);
  // alt: yüz cümlelik üç tablo
  const T = [['önce', D.once, a4 - 0.9, 'başlangıç', R.gri], ['yalin', D.once + D.yalin, a5 + 0.2, 'araçsız', R.mercan], ['arac', D.once + D.arac, a6, 'araçla', R.nane]], ad = 29.5, y2 = 624;
  T.forEach(([k, v, t0, b, r], i) => { const g = gor(t, t0, 1e9, 0.5); if (g <= 0) return; const xx = 250 + i * 515, n = i ? kar(D.once, v, yum(ar(t, t0 + 0.4, t0 + 1.9))) : v; yuzlu(c, xx, y2, ad, n, { al: g }); yaz(c, b, xx + ad * 10 + 14, y2 + 24, { b: 29, a: 600, r: karis(r, '#FFFFFF', 0.25), al: g }); yaz(c, say(n, n % 1 ? 1 : 0), xx + ad * 10 + 12, y2 + 92, { b: 60, a: 800, al: g, ar: -2 }); yaz(c, 'yanlış', xx + ad * 10 + 14, y2 + 128, { b: 23, a: 400, r: R.gri, al: g }); });
  yaz(c, 'Macarca, 100 cümle', 240, y2 + 336, { b: 23, a: 400, r: R.gri, al: gor(t, a4 - 0.9) });
  const h = W('h6', 'türkçedeki') - 0.1, g = gor(t, h, 1e9, 0.5); if (g > 0) { onay(c, 868, y2 + 346, 34, R.nane, yum(ar(t, h, h + 0.5))); yaz(c, `Türkçedeki değişiklik yapıldı: öğretilen biçimde ${say(O.ogretilen.once, 1)} → ${say(O.ogretilen.arac, 1)}`, 904, y2 + 356, { b: 27, a: 600, al: g }); }
  yaz(c, 'results/arac-sinama · tek kayıt', 150, 1032, { b: 18.5, a: 500, mono: true, r: R.soluk, al: gor(t, a5) });
});

/* ---- h7: ayrı kelimeler */
sahne('ayri', (c, t) => {
  fon(c, t, R.mavi, 0.4, 0.4, 0.16);
  const L = V.kelime.tr_harmony, a = B('h7'), dur = W('h7', 'durur') - 0.1, ac = W('h7', 'hiç') - 0.2, kut = [[150, 'İzlerken baktığı kelimeler', R.mavi, 0, a - 0.2], [1010, 'Ölçerken kullandığı kelimeler', R.nane, 28, a + 0.3]];
  kut.forEach(([x, b, r, n0, t0], k) => { const p = cik(ar(t, t0, t0 + 0.7)), y = 300, w = 760, h = 560; if (p <= 0) return; cam(c, x, y + (1 - p) * 40, w, h, 26, p, r); yaz(c, b, x + 40, y + 68, { b: 34, a: 800, al: p });
    for (let i = 0; i < 24; i++) { const xx = x + 44 + (i % 4) * 176, yy = y + 144 + Math.floor(i / 4) * 66, q = k ? yum(ar(t, ac + i * 0.05, ac + 0.45 + i * 0.05)) : 1, say_ = k ? 0 : yum(kis(Math.sin(t * 2.2 - i * 0.55) * 1.6)) * (t < dur ? 1 : 0); if (q < 1) kutu(c, xx - 8, yy - 32, 150, 44, 10, { d: '#1B2A57', al: p * (1 - q) }); yaz(c, L[n0 + i], xx, yy, { b: 32, a: 600, r: karis(R.buz, r, k ? 0.35 : say_), al: p * q * (k ? 1 : 0.55 + 0.45 * say_) }); }
    if (k) { const u = 1 - yum(ar(t, ac - 0.3, ac + 0.3)); if (u > 0) { c.save(); c.globalAlpha *= p * u; c.translate(x + w / 2, y + 330); kutu(c, -46, -20, 92, 74, 14, { d: R.kemik }); c.beginPath(); c.arc(0, -22, 30, Math.PI, 0); c.lineWidth = 13; c.strokeStyle = R.kemik; c.stroke(); daire(c, 0, 12, 9, { d: R.gece }); c.restore(); } } });
  acilan(c, 'Kendi notunu, görmediği sorularla verir', EN / 2, 202, { b: 56, a: 800, h: 'center' }, t, ac - 0.2);
  yaz(c, 'kelime kümeleri ayrık · nester/rules.py', EN / 2, 936, { b: 24, a: 500, mono: true, h: 'center', r: R.gri, al: gor(t, ac + 1) });
});
