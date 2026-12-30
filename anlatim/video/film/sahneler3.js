/* 3. bölüm: sınav, enerji, sınırlar, kapanış. */
'use strict';
const AILE = { 'hplt2c_spa_checkpoints': 'HPLT İspanyolca', 'hplt2c_hun_checkpoints': 'HPLT Macarca', 'hplt2c_tur_checkpoints': 'HPLT Türkçe', 'hplt2c_fin_checkpoints': 'HPLT Fince', 'Pleias': 'Pleias 1.2B', 'Falcon3': 'Falcon3 3B', 'granite': 'Granite 4.1 3B', 'Ministral-3': 'Ministral 3 3B', 'Qwen3.5': 'Qwen3.5 2B', 'stablelm-2': 'StableLM 2 1.6B', 'gemma-4': 'Gemma 4 E2B', 'Apertus': 'Apertus 4B', 'AMD-OLMo': 'AMD OLMo 1B', 'SmolLM3': 'SmolLM3 3B', 'TinyLlama': 'TinyLlama 1.1B', 'gpt2-spanish-medium': 'GPT-2 İspanyolca M', 'Nanbeige4': 'Nanbeige4 3B', 'gpt-2-spanish': 'GPT-2 İspanyolca' };
/** Hüküm satırı: A1 [doğrulandı] açıklama. */
function hukum(c, t, a, x, y, ad, h, s = '') { const p = cik(ar(t, a, a + 0.6)); if (p <= 0) return; const w = yaz(c, ad, x, y, { b: 26, a: 500, mono: true, r: R.gri, al: p }), e = etiket(c, h, x + w + 16, y - 9, { b: 24, r: { 'doğrulandı': R.nane, 'doğrulanmadı': R.mercan, 'karışık': R.altin }[h], al: p }); if (s) yaz(c, s, x + w + e + 34, y, { b: 25, a: 400, r: R.gri, al: p }); }

/* ---- i1: ikinci mühür, bağımsız zaman damgası */
sahne('damga', (c, t, s) => {
  fon(c, t, R.mercan, 0.7, 0.45, 0.14);
  const L = V.kilit.arac.ozetler, x = 1010, y = 120, w = 760, h = 850, bas = W('i1', 'mühürlendi') - 0.1, dam = W('i1', 'zaman'), p = cik(ar(t, s.bas + 0.3, s.bas + 1.1));
  c.save(); c.translate(x + w / 2, y + h / 2 + (1 - p) * 60); c.rotate(0.018); c.translate(-x - w / 2, -y - h / 2); c.globalAlpha *= p;
  for (const k of [2, 1]) kutu(c, x + k * 13, y - k * 11, w, h, 12, { d: karis('#C9D3EA', '#0D1734', 0.25 * k) });
  kutu(c, x, y, w, h, 12, { d: '#EEF2FB', golge: 60 });
  yaz(c, 'Aracın ön kaydı', x + 56, y + 92, { b: 44, a: 800, r: '#16224A' }); yaz(c, `kilitlenen dosya: ${V.kilit.arac.dosya}`, x + 56, y + 134, { b: 24, a: 400, r: '#5A6B96' }); cizgi(c, [[x + 56, y + 160], [x + w - 56, y + 160]], { r: '#B9C6E4', kal: 2 });
  L.slice(0, 11).forEach(([d, o], i) => { const q = ar(t, s.bas + 1.0 + i * 0.12, s.bas + 1.5 + i * 0.12); yaz(c, d.length > 34 ? '…' + d.slice(-33) : d, x + 56, y + 210 + i * 43, { b: 21, a: 500, mono: true, r: '#33446F', al: q }); yaz(c, o, x + w - 56, y + 210 + i * 43, { b: 21, a: 500, mono: true, r: '#8B2A22', h: 'right', al: q }); });
  const v = ar(t, dam - 0.28, dam), k = gir(v);
  if (v > 0) {  // damga iner
    const cx = x + w * 0.60, cy = y + h - 175, z = kar(2.6, 1, k); c.save(); c.translate(cx, cy); c.rotate(-0.2); c.scale(z, z); c.globalAlpha *= kis(v * 1.6) * 0.92;
    const m = '#C4372B'; daire(c, 0, 0, 148, { k: m, kal: 9 }); daire(c, 0, 0, 128, { k: m, kal: 3 }); yaz(c, 'ZAMAN DAMGASI', 0, -48, { b: 25, a: 800, h: 'center', r: m, ar: 1 }); yaz(c, '29.12.2026', 0, 4, { b: 42, a: 800, h: 'center', r: m }); yaz(c, '01.02', 0, 48, { b: 38, a: 800, h: 'center', r: m }); yaz(c, 'RFC 3161', 0, 86, { b: 21, a: 500, mono: true, h: 'center', r: m }); c.restore();
  }
  c.restore();
  acilan(c, 'Kendi modelinde', 120, 370, { b: 70, a: 800 }, t, W('i1', 'geliştirdiğin') - 0.1); acilan(c, 'kendini sınayamazsın.', 120, 454, { b: 70, a: 800 }, t, W('i1', 'gösteremezsin') - 0.3);
  acilan(c, 'Bu yüzden araç da önce mühürlendi,', 122, 560, { b: 36, a: 400, r: R.buz }, t, bas - 0.6); acilan(c, 'sonra yeni modellere çıktı.', 122, 610, { b: 36, a: 400, r: R.buz }, t, bas);
  const q = gor(t, dam + 0.3, 1e9, 0.5); yaz(c, '01.02', 122, 742, { b: 34, a: 500, mono: true, r: R.mercan, al: q }); yaz(c, 'bağımsız zaman damgası', 246, 742, { b: 30, a: 400, al: q }); yaz(c, '01.12', 122, 794, { b: 34, a: 500, mono: true, r: R.altin, al: gor(t, dam + 0.9) }); yaz(c, `kelimeleri seçen rastgele sayı (drand ${bin(V.kilit.arac.tur)})`, 246, 794, { b: 30, a: 400, al: gor(t, dam + 0.9) });
});

/* ---- i2: on sekiz yeni model */
sahne('modeller', (c, t) => {
  fon(c, t, R.mavi, 0.5, 0.4, 0.18);
  const L = V.arac.aile, dz = Object.fromEntries(V.modeller.map(m => [m.model, m.duzeltme])), bulu = a => V.modeller.find(m => m.model.toLowerCase().includes(a.toLowerCase())) || V.modeller.find(m => m.model.toLowerCase().includes(a.toLowerCase().split('-')[0])), a = B('i2') - 0.1, s = W('i2', 'seksen') - 0.2, x0 = 130, gen = 268, y0 = 420, sat = 184;
  let top = 0; L.forEach((ad, i) => { const d = bulu(ad).duzeltme, x = x0 + (i % 6) * (gen + 12), y = y0 + Math.floor(i / 6) * sat, t0 = a + 0.2 + i * 0.075, p = yay(ar(t, t0, t0 + 0.6), 1.2); if (p > 0) { cam(c, x, y + (1 - p) * 30, gen, 158, 18, kis(p * 1.2), null); yaz(c, AILE[ad], x + gen / 2, y + 64 + (1 - p) * 30, { b: 26, a: 600, h: 'center', al: kis(p) }); for (let j = 0; j < d; j++) { const q = yay(ar(t, s + (top + j) * 0.013, s + 0.35 + (top + j) * 0.013), 2); daire(c, x + gen / 2 + (j - (d - 1) / 2) * 32, y + 110, 9.5 * q, { d: R.altin, isik: 12 }); } } top += d; });
  yaz(c, say(Math.round(sayac(t, a, 1.5, 0, L.length))), 132, 292, { b: 170, a: 800, ar: -7, al: gor(t, a) }); yaz(c, 'hiç görmediği model', 356, 292, { b: 46, a: 400, r: R.buz, al: gor(t, a + 0.3) });
  yaz(c, say(Math.round(sayac(t, s, 1.2, 0, V.arac.kayit))), 1010, 292, { b: 170, a: 800, ar: -7, r: R.altin, al: gor(t, s) }); yaz(c, 'düzeltme', 1240, 292, { b: 46, a: 400, r: R.buz, al: gor(t, s + 0.2) });
});

/* ---- i3: isabet */
sahne('isabet', (c, t, s) => {
  fon(c, t, R.mavi, 0.7, 0.5, 0.15);
  const H = V.arac.hata, L = V.arac.aile, x = 940, y = 132, w = 860, sat = 43.5, h = sat * L.length + 6, X = v => x + v / 24 * w, al = gor(t, s.bas), a = B('i3') - 0.1, o1 = W('i3', 'altı') - 0.1, o2 = W('i3', 'on') - 0.1, hep = W('i3', 'araç') - 0.1;
  eksen(c, x, y, w, h, { a: 0, b: 24, k: [0, 5, 10, 15, 20], ad: 'Tahminin ortalama yanılması (puan)' }, al);
  const cz = (v, r, t0) => { const p = cik(ar(t, t0, t0 + 0.7)); if (p > 0) cizgi(c, [[X(v), y - 8], [X(v), y - 8 + (h + 8) * p]], { r, kal: 4, al: 0.75, isik: 12 }); };
  cz(V.arac.a1[1], R.gri, o2); cz(V.arac.a1[0], R.mavi, o1);
  L.forEach((ad, i) => { const v = H.prova[ad], u = H.oncelik[ad], yy = y + 26 + i * sat, t0 = a + 0.15 + i * 0.06, p = cik(ar(t, t0, t0 + 0.7)), q = yum(ar(t, t0 + 0.55, t0 + 1.35)), z = yum(ar(t, hep + i * 0.06, hep + 0.3 + i * 0.06)); if (p <= 0) return; yaz(c, AILE[ad], x - 60, yy + 8, { b: 23, a: 500, h: 'right', r: R.buz, al: p * 0.92 }); if (z > 0) onay(c, x - 32, yy, 22, R.nane, z); cizgi(c, [[X(u), yy], [X(kar(u, v, q)), yy]], { r: R.mavi, kal: 5, al: 0.4 }); daire(c, X(u), yy, 9.5, { d: '#93A3C6', al: p }); daire(c, X(kar(u, v, q)), yy, 11, { d: R.mavi, isik: 16, al: q }); });
  for (const [i, ad, r] of [[0, 'modele bakmayan ortalama', '#93A3C6'], [1, 'araç, 20 adımlık provayla', R.mavi]]) { daire(c, X(14.6), y + 70 + i * 42, 10, { d: r, al }); yaz(c, ad, X(14.6) + 24, y + 78 + i * 42, { b: 24, a: 400, r: R.buz, al }); }
  const b1 = gor(t, o1), b2 = gor(t, o2), b3 = gor(t, W('i3', 'sekizinde') - 0.3);
  yaz(c, say(V.arac.a1[0], 1), 100, 392, { b: 150, a: 800, r: R.mavi, ar: -6, al: b1 }); yaz(c, 'puan yanıldı', 102, 440, { b: 34, a: 400, r: R.buz, al: b1 }); yaz(c, say(V.arac.a1[1], 1), 400, 392, { b: 96, a: 800, r: '#93A3C6', ar: -4, al: b2 }); yaz(c, 'modele bakmadan', 402, 440, { b: 30, a: 400, r: R.gri, al: b2 });
  yaz(c, '18/18', 100, 640, { b: 118, a: 800, r: R.nane, ar: -5, al: b3 }); yaz(c, 'modelde araç daha isabetli', 104, 690, { b: 34, a: 400, r: R.buz, al: b3 });
  hukum(c, t, W('i3', 'sekizinde') + 0.2, 104, 800, 'A1', 'doğrulandı'); yaz(c, `fark ${say(V.arac.a1[2], 1)} puan ${ar95(V.arac.a1.slice(3))} %95`, 104, 846, { b: 23, a: 500, mono: true, r: R.gri, al: gor(t, W('i3', 'sekizinde') + 0.4) });
  yaz(c, 'Rakip önceden yazıldı: benzer grupların ortalaması.', 104, 888, { b: 22, a: 400, r: R.gri, al: gor(t, W('i3', 'sekizinde') + 0.6) }); yaz(c, `Sonradan eklenen daha ince tablo (kural çifti): ${say(V.arac.taban.cift, 1)}`, 104, 920, { b: 22, a: 400, r: R.gri, al: gor(t, W('i3', 'sekizinde') + 0.8) });
});

/* ---- i4: onarım */
sahne('onarim', (c, t, s) => {
  fon(c, t, R.nane, 0.35, 0.5, 0.14);
  const L = V.arac.onarim, M = V.arac.a4, G = V.arac.a4_gosterilmeyen, x0 = 260, x1 = 860, y = 200, h = 640, Y = v => y + h - v / 80 * h, a = W('i4', 'öğretilen') - 0.2, k = W('i4', 'gösterilmeyen') - 0.3, al = gor(t, s.bas), enb = Math.max(...L.map(q => q[0]), 60), YY = v => y + h - v / (Math.ceil(enb / 20) * 20) * h;
  for (let v = 0; v <= enb + 5; v += 20) { cizgi(c, [[x0 - 30, YY(v)], [x1 + 30, YY(v)]], { r: '#7F97CF', kal: 1.2, al: al * 0.22 }); yaz(c, say(v), x0 - 50, YY(v) + 9, { b: 24, a: 500, mono: true, h: 'right', r: R.gri, al }); }
  yaz(c, 'önce', x0, y + h + 52, { b: 32, a: 600, h: 'center', al }); yaz(c, 'sonra', x1, y + h + 52, { b: 32, a: 600, h: 'center', al }); yaz(c, 'Öğretilen biçimde, 100 cümlede yanlış', (x0 + x1) / 2, y - 44, { b: 27, a: 400, h: 'center', r: R.gri, al });
  L.forEach(([p, q], i) => { const g = cik(ar(t, s.bas + 0.4 + i * 0.03, s.bas + 1.0 + i * 0.03)), d = yum(ar(t, a + i * 0.035, a + 1.0 + i * 0.035)); daire(c, x0, YY(p), 7, { d: R.mercan, al: g * 0.85 }); if (d > 0) { cizgi(c, [[x0, YY(p)], [kar(x0, x1, d), YY(kar(p, q, d))]], { r: karis(R.mercan, R.nane, d), kal: 2.4, al: 0.42 }); daire(c, kar(x0, x1, d), YY(kar(p, q, d)), 7, { d: karis(R.mercan, R.nane, d), al: 0.85 }); } });
  const o = yum(ar(t, a + 0.5, a + 2.0)); cizgi(c, [[x0, YY(M[0])], [kar(x0, x1, o), YY(kar(M[0], M[1], o))]], { r: '#FFFFFF', kal: 7, isik: 18, al: ar(o, 0, 0.05) });
  const X = 1060, satir = (b, u, v, yy, t0, r) => { const p = gor(t, t0, 1e9, 0.5), q = yum(ar(t, t0 + 0.5, t0 + 1.6)); if (p <= 0) return; yaz(c, b, X, yy - 96, { b: 34, a: 400, r: R.buz, al: p }); const w = yaz(c, say(u, 1), X, yy + 10, { b: 104, a: 800, r: R.mercan, ar: -4, al: p }); ok(c, X + w + 26, yy - 26, X + w + 122, yy - 26, { r: R.gri, kal: 6, p: q }); yaz(c, say(v, 1), X + w + 152, yy + 10, { b: 104, a: 800, r, ar: -4, al: q, isik: 14 }); };
  satir('Öğretilen biçim', M[0], M[1], 390, a + 0.3, R.nane); satir('Hiç gösterilmeyen biçimler', G[0], G[1], 610, k, R.nane);
  hukum(c, t, k + 1.2, X, 750, 'A4', 'doğrulandı', `${L.length} onarım`); yaz(c, 'yanlış / 100 cümle, ortalama', X, 800, { b: 23, a: 500, mono: true, r: R.soluk, al: gor(t, k + 1.3) });
});

/* ---- i5: korunan kurallar */
sahne('koruma', (c, t, s) => {
  fon(c, t, R.nane, 0.6, 0.5, 0.14);
  const D = V.arac.a5_model, L = Object.keys(D.yalin).sort((p, q) => D.yalin[q] - D.yalin[p]), x = 880, y = 150, w = 900, sat = 46, h = sat * L.length + 4, X = v => x + (v + 30) / 75 * w, al = gor(t, s.bas), a = W('i5', 'araçsız') - 0.5, b = W('i5', 'araçla') - 0.3, A5 = V.arac.a5;
  eksen(c, x, y, w, h, { a: -30, b: 45, k: [-20, 0, 20, 40], yaz: v => say(v, 0, true), ad: 'Korunan kurallarda yanlışın değişimi (puan)' }, al); cizgi(c, [[X(0), y - 10], [X(0), y + h]], { r: R.kemik, kal: 3, al: al * 0.8 });
  yaz(c, '← düzeldi', X(0) - 22, y - 26, { b: 25, a: 600, r: R.nane, h: 'right', al }); yaz(c, 'bozuldu →', X(0) + 22, y - 26, { b: 25, a: 600, r: R.mercan, al });
  L.forEach((ad, i) => { const u = D.yalin[ad], v = D.arac[ad], yy = y + 24 + i * sat, p = cik(ar(t, a + i * 0.03, a + 0.7 + i * 0.03)), q = cik(ar(t, b + i * 0.03, b + 0.8 + i * 0.03)); yaz(c, AILE[ad], x - 26, yy + 8, { b: 22, a: 500, h: 'right', r: R.buz, al: al * 0.92 }); if (q > 0) cizgi(c, [[X(u), yy], [X(kar(u, v, q)), yy]], { r: R.nane, kal: 4, al: 0.35 }); if (p > 0) daire(c, X(u * p), yy, 10, { d: R.mercan, isik: 12 }); if (q > 0) daire(c, X(kar(u, v, q)), yy, 10, { d: R.nane, isik: 14 }); });
  const g1 = gor(t, a + 0.2), g2 = gor(t, b + 0.1); yaz(c, 'araçsız', 100, 330, { b: 36, a: 400, r: R.buz, al: g1 }); yaz(c, say(A5[0], 1, true), 96, 450, { b: 132, a: 800, r: R.mercan, ar: -5, al: g1 }); yaz(c, 'araçla', 100, 560, { b: 36, a: 400, r: R.buz, al: g2 }); yaz(c, say(A5[1], 1), 96, 680, { b: 132, a: 800, r: R.nane, ar: -5, al: g2, isik: 14 });
  hukum(c, t, b + 0.9, 100, 780, 'A5', 'doğrulandı');
});

/* ---- i6: yalnız tek biçim */
sahne('tekil', (c, t) => {
  const p = iz('tekil', 'ilk', t), q0 = iz('tekil', 'kalan0', t), q1 = iz('tekil', 'kalan1', t), kal = an('tekil', 'kal'), hay = an('tekil', 'hay');
  isaret(c, p, 'değişti', t, an('tekil', 'don') + 0.9, 1e9, { dy: -74, r: R.mercan, b: 34 });
  const al = gor(t, kal, hay + 0.1, 0.5); if (al > 0) { const k = cik(ar(t, kal, kal + 0.8)), y = Math.min(q0.y, q1.y) - 40, x1 = kar(q0.x - 40, q1.x + 40, k); cizgi(c, [[q0.x - 40, y + 22], [q0.x - 40, y], [x1, y], [x1, y + 22]], { r: R.nane, kal: 3, al, isik: 10 }); etiket(c, 'yerinde kaldı', (q0.x + q1.x) / 2, y - 46, { b: 34, h: 'center', al, r: R.nane, d: '#0B1536', dolu: 1, yr: '#FFFFFF' }); }
  const g = gor(t, hay + 0.2, 1e9, 0.5); if (g > 0) etiket(c, 'kendi hâline bırakılsaydı', (q0.x + q1.x) / 2, Math.min(q0.y, q1.y) - 60, { b: 34, h: 'center', al: g, r: R.mavi, d: '#0B1536', dolu: 1, yr: '#FFFFFF' });
  kayit(c, t, kal + 0.5, 1e9, { b: 'Kuralın öteki biçimleri', h: 'doğrulandı', w: 580, r: R.nane, L: [['Araçsız', `${say(V.arac.a8[0], 1, true)} puan`, '#FF9A8A'], ['Araçla', `${say(V.arac.a8[1], 1)} puan`, R.nane]], k: 'A8 · 18 modelin ortalaması' });
});

/* ---- i7: karne */
sahne('karne', (c, t, s) => {
  fon(c, t, R.altin, 0.5, 0.35, 0.12);
  const H = V.hukum.filter(h => /^A\d/.test(h[0])), S = ['Tahmin, ortalamadan isabetli', 'Hiç adım atmadan da isabetli', 'Tahminin aralığı dürüst', 'Gerçek hata onarılıyor', 'Koruma, yan zararı önlüyor', 'Onarım başka kuralı bozmuyor', 'Tahmin, denemekten ucuz', 'Tek biçim tek başına değişebiliyor'], a = B('i7') - 0.1, k = W('i7', 'biri') - 0.2, od = yum(ar(t, W('i7', 'tahminin') - 0.4, W('i7', 'tahminin') + 0.4)), gen = 800, x0 = 130, y0 = 236;
  acilan(c, 'Sekiz beklenti', x0, 172, { b: 66, a: 800 }, t, a); const n7 = H.filter(h => h[1] === 'doğrulandı').length; yaz(c, `${n7} doğrulandı`, x0 + 1058, 170, { b: 42, a: 800, r: R.nane, al: gor(t, W('i7', 'yedisi') - 0.1) }); yaz(c, `${8 - n7} doğrulanmadı`, x0 + 1346, 170, { b: 42, a: 800, r: R.mercan, al: gor(t, k + 0.2) });
  H.forEach(([ad, h], i) => { const v = h === 'doğrulandı', x = x0 + (i % 2) * (gen + 60), y = y0 + Math.floor(i / 2) * 98, t0 = v ? a + 0.35 + i * 0.13 : k, p = cik(ar(t, a + 0.1 + i * 0.05, a + 0.7 + i * 0.05)), q = yum(ar(t, t0, t0 + 0.45)), al = p * (v ? 1 - 0.55 * od : 1); if (p <= 0) return; cam(c, x, y, gen, 80, 16, al, q > 0.5 ? (v ? R.nane : R.mercan) : null); yaz(c, ad, x + 30, y + 51, { b: 28, a: 500, mono: true, r: R.gri, al }); yaz(c, S[i], x + 96, y + 52, { b: 32, a: 600, al }); (v ? onay : carpi)(c, x + gen - 48, y + 40, 34, v ? R.nane : R.mercan, q * (al > 0.5 ? 1 : 1)); });
  // tutmayan beklenti: yüzde 95 denen aralık kaçını tuttu?
  const g = gor(t, W('i7', 'yüzde') - 0.4, 1e9, 0.5); if (g > 0) {
    const x = 130, y = 664, w = 1660, h = 330, [, v95] = V.arac.a3, X = i => x + 330 + (i % 50) * 25.4, Yy = i => y + 122 + Math.floor(i / 50) * 40, n = Math.round(100 * yum(ar(t, W('i7', 'aralık') - 0.5, W('i7', 'aralık') + 0.6))), ger = yum(ar(t, W('i7', 'yüzde', 1) - 0.2, W('i7', 'yüzde', 1) + 0.9));
    cam(c, x, y, w, h, 22, g, R.mercan); yaz(c, '100 tahminde kaç kez gerçek değer, "%95" denen aralığın içinde kaldı?', x + 40, y + 62, { b: 32, a: 600, al: g });
    yaz(c, say(Math.round(v95 * ger)), x + 40, y + 196, { b: 132, a: 800, r: R.mercan, ar: -5, al: g * ar(ger, 0, 0.2) });
    for (let i = 0; i < 100; i++) if (i < n) daire(c, X(i), Yy(i), 10, { d: i < v95 ? karis('#34508F', R.mavi, kis(ger * 100 - i)) : karis('#34508F', R.mercan, kis(ger * 100 - i)), al: g, isik: ger > 0.99 && i >= v95 ? 12 : 0 });
    const m = gor(t, W('i7', 'en') - 0.1, 1e9, 0.4); yaz(c, `beklenen 95 · kabul sınırı 88 · tutan ${v95}`, x + 330, y + 246, { b: 30, a: 500, mono: true, r: R.buz, al: m }); yaz(c, 'Aralıklar biraz dardı. Beklenti tutmadı ve öyle yazıldı.', x + 330, y + 292, { b: 27, a: 400, r: R.gri, al: gor(t, W('i7', 'gerekiyordu') - 0.2) });
  }
});

/* ---- i8: çapraz denetim */
sahne('capraz', (c, t) => {
  fon(c, t, R.nane, 0.5, 0.5, 0.15);
  const a = W('i8', 'yüz') - 0.3, b = W('i8', 'yeniden') - 0.5, f = W('i8', 'tek') - 0.2, x0 = 700, y0 = 190, gx = 72, gy = 86;
  for (let i = 0; i < 120; i++) { const x = x0 + (i % 15) * gx, y = y0 + Math.floor(i / 15) * gy, p = cik(ar(t, a + (i % 15 + Math.floor(i / 15)) * 0.025, a + 0.5 + (i % 15 + Math.floor(i / 15)) * 0.025)), q = yum(ar(t, b + i * 0.013, b + 0.35 + i * 0.013)); if (p <= 0) continue; kutu(c, x, y, 58, 70, 10, { d: karis('#16244E', '#134A48', q), k: saydam(q > 0.5 ? R.nane : R.mavi, 0.35 + 0.4 * Math.sin(Math.PI * q)), al: p }); yaz(c, say(V.capraz[i], 1), x + 29, y + 30, { b: 19, a: 500, mono: true, h: 'center', r: R.buz, al: p * 0.8 }); if (q > 0) onay(c, x + 29, y + 50, 19, R.nane, q); }
  yaz(c, '120', 110, 430, { b: 170, a: 800, ar: -7, al: gor(t, a) }); yaz(c, 'sayı, ham kayıtlardan', 116, 486, { b: 34, a: 400, r: R.buz, al: gor(t, W('i8', 'ham') - 0.2) }); yaz(c, 'ikinci bir kodla hesaplandı', 116, 530, { b: 34, a: 400, r: R.buz, al: gor(t, W('i8', 'yeniden') - 0.1) });
  yaz(c, '0 fark', 110, 700, { b: 120, a: 800, r: R.nane, ar: -4, al: gor(t, f), isik: 16 }); yaz(c, 'arac-sinama/capraz_denetim.md', 116, 764, { b: 23, a: 500, mono: true, r: R.soluk, al: gor(t, f + 0.3) });
});

/* ---- j1–j3: enerji; bir deneme = 40 göz */
sahne('enerji', (c, t) => {
  fon(c, t, R.altin, 0.4, 0.5, 0.16);
  const [y0_, y1_] = V.arac.a7, S = [['Denemek', 1, W('j1', 'denemektir') - 0.8, R.gri, 'bir deneme'], ['Yalnız öngörmek', y0_ / 100, W('j2', 'kırkta') - 0.3, R.nane, "kırkta biri"], ['20 adımlık provayla', y1_ / 100, W('j2', 'dörtte') - 0.3, R.mavi, 'dörtte biri'], ['Aracın tamamı', V.arac.uctan_uca, W('j3', 'tek') - 0.2, R.altin, `${say(V.arac.uctan_uca, 2)} deneme`]], x = 520, g = 23.4, y0 = 306, sat = 168;
  acilan(c, 'Bir düzeltmenin nereye gideceğini öğrenmek', EN / 2, 176, { b: 52, a: 800, h: 'center' }, t, W('j1', 'düzeltmenin') - 0.2); acilan(c, 'ne kadar enerji ister?', EN / 2, 238, { b: 40, a: 400, h: 'center', r: R.buz }, t, W('j1', 'alışıldık') - 0.2);
  S.forEach(([ad, v, t0, r, s], i) => { const y = y0 + i * sat, p = cik(ar(t, t0 - 0.2, t0 + 0.4)), n = v * 40 * yum(ar(t, t0, t0 + (i === 1 ? 0.4 : 1.2))); if (p <= 0) return; yaz(c, ad, x - 44, y + 66, { b: 36, a: 600, h: 'right', al: p }); for (let k = 0; k < Math.max(40, Math.ceil(v * 40)); k++) { const d = kis(n - k), xx = x + k * g; if (k < 40) kutu(c, xx, y + 14, g - 5, 74, 6, { d: '#1A2850', al: p }); if (d > 0) kutu(c, xx, y + 14 + 74 * (1 - d), g - 5, 74 * d, 6, { d: r, al: p }); } if (i === 1 && n > 0.5) daire(c, x + 10, y + 51, 46 + 18 * Math.sin(t * 5) ** 2, { k: saydam(R.nane, 0.5), kal: 3 }); yaz(c, s, x + Math.max(40, Math.ceil(v * 40)) * g + 26, y + 68, { b: 42, a: 800, r: karis(r, '#FFFFFF', 0.25), al: ar(t, t0 + 0.4, t0 + 0.9) }); });
  hukum(c, t, W('j2', 'dörtte') + 0.8, 150, 1004, 'A7', 'doğrulandı', 'ekran kartının kendi sayacından, joule olarak ölçüldü'); const z = gor(t, W('j3', 'asıl') - 0.1, 1e9, 0.5); if (z > 0) { yaz(c, 'Asıl kazanç: zararlı düzeltmeyi hiç yapmamak', EN - 130, 1004, { b: 32, a: 800, h: 'right', r: R.altin, al: z }); }
});

/* ---- k1–k4: sınırlar */
sahne('sinir', (c, t, s) => {
  fon(c, t, R.mor, 0.5, 0.4, 0.17);
  const k2 = B('k2'), k3 = B('k3'), k4 = B('k4');
  // k1: haritanın bilinmeyen kısmı
  const a1 = gor(t, B('k1') - 0.1, k2 - 0.15, 0.5); if (a1 > 0) { acilan(c, 'Sınırlar da sonuç kadar önemli', EN / 2, BOY * 0.53, { b: 84, a: 800, h: 'center', al: a1 }, t, B('k1')); }
  // k2: neyi denedi
  const a2 = gor(t, k2 - 0.1, k3 - 0.2, 0.5); if (a2 > 0) {
    const K = [['6', 'dilbilgisi kuralı', W('k2', 'altı')], ['≤ 5', 'milyar parametre', W('k2', 'en')], ['1', 'düzeltme yöntemi: LoRA', W('k2', 'tek') - 0.2]];
    c.save(); c.globalAlpha *= a2; K.forEach(([n, s_, t0], i) => { const p = yay(ar(t, t0 - 0.1, t0 + 0.55), 1.1), x = 150 + i * 560, y = 250; if (p <= 0) return; cam(c, x, y + (1 - p) * 30, 500, 300, 26, kis(p), R.mavi); yaz(c, n, x + 250, y + 170, { b: 138, a: 800, h: 'center', ar: -5, al: kis(p) }); yaz(c, s_, x + 250, y + 240, { b: 32, a: 400, h: 'center', r: R.buz, al: kis(p) }); });
    const D = ['bilgiler', 'görüşler', 'çok daha büyük modeller'], d0 = W('k2', 'bilgiler'); yaz(c, 'Bunlar için bir şey söylenemez:', EN / 2, 690, { b: 34, a: 400, h: 'center', r: R.gri, al: ar(t, d0 - 0.2, d0 + 0.3) }); let xx = EN / 2 - 470; D.forEach((s_, i) => { const p = ar(t, W('k2', s_.split(' ')[0]) - 0.1, W('k2', s_.split(' ')[0]) + 0.4); xx += etiket(c, s_, xx, 772, { b: 38, a: 600, r: R.gri, al: yum(p) }) + 34; }); c.restore(); }
  // k3: yönü doğru, boyu küçük
  const a3 = gor(t, k3 - 0.1, k4 - 0.2, 0.5); if (a3 > 0) {
    const O = V.ongoru.grup.hu_harmony, x = 170, y = 380, X = v => x + v / 60 * 900, p = cik(ar(t, W('k3', 'yönünü') - 0.4, W('k3', 'yönünü') + 0.6)), q = cik(ar(t, W('k3', 'boyunu') - 0.4, W('k3', 'boyunu') + 0.6)); c.save(); c.globalAlpha *= a3;
    acilan(c, 'Yönünü bildi, boyunu küçük söyledi', x, 262, { b: 62, a: 800 }, t, W('k3', 'yönünü') - 0.3); yaz(c, 'söylenen', x, y + 6, { b: 28, a: 400, r: R.gri, al: p }); ok(c, x, y + 52, X(O.prova[0]), y + 52, { r: R.altin, kal: 26, bas: 54, p }); yaz(c, say(Math.round(O.prova[0]), 0, true), X(O.prova[0]) + 26, y + 70, { b: 54, a: 800, r: R.altin, al: p }); yaz(c, 'gerçekleşen', x, y + 142, { b: 28, a: 400, r: R.gri, al: q }); ok(c, x, y + 188, X(O.yalin), y + 188, { r: R.mercan, kal: 26, bas: 54, p: q }); yaz(c, say(O.yalin, 1, true), X(O.yalin) + 26, y + 206, { b: 54, a: 800, r: R.mercan, al: q }); yaz(c, 'Gemma 4, Macarca (puan)', x, y + 262, { b: 23, a: 500, mono: true, r: R.soluk, al: q });
    const u = W('k3', 'küçük', 1) - 0.1, z = cik(ar(t, u, u + 0.6)); cam(c, x, 690, 1580, 146, 22, z, R.altin); yaz(c, 'Küçük onarımlarda', x + 44, 750, { b: 36, a: 800, al: z }); yaz(c, 'aracın tahmini, basit bir ortalamadan daha iyi çıkmadı: hata 2,5 puana karşı 2,8; fark ayırt edilemedi.', x + 44, 800, { b: 29, a: 400, r: R.buz, al: z });
    const z2 = cik(ar(t, u + 0.9, u + 1.5)); cam(c, x, 854, 1580, 146, 22, z2, R.altin); yaz(c, 'Gücü provadan geliyor, hesabın inceliğinden değil', x + 44, 914, { b: 36, a: 800, al: z2 }); yaz(c, `aynı provaya bakan sade bir doğrusal model de en az onun kadar isabetli çıktı: ${say(V.arac.taban.dogrusal_prova, 1)} puana karşı ${say(V.arac.a1[0], 1)}.`, x + 44, 964, { b: 29, a: 400, r: R.buz, al: z2 }); c.restore(); }
  // k4: neden? ve bağımsız yineleme
  const a4 = gor(t, k4 - 0.1, s.bit + 0.3, 0.5); if (a4 > 0) {
    c.save(); c.globalAlpha *= a4; const p = cik(ar(t, k4, k4 + 0.8)), cx = 520, cy = 520; for (let i = 0; i < 26; i++) { const g = i / 26 * 6.283 + t * 0.06, r = 250 + 46 * rast(i * 5); daire(c, cx + r * Math.cos(g), cy + r * Math.sin(g), 7 + 6 * rast(i), { d: i % 3 ? R.mavi : R.mor, isik: 14, al: 0.8 * p }); if (i % 2) cizgi(c, [[cx + r * Math.cos(g), cy + r * Math.sin(g)], [cx + 130 * Math.cos(g + 0.3), cy + 130 * Math.sin(g + 0.3)]], { r: R.soluk, kal: 2, al: 0.6 * p, kesik: [5, 9] }); } yaz(c, '?', cx, cy + 118, { b: 330, a: 800, h: 'center', r: '#FFFFFF', al: p, isik: 40, ir: R.mor });
    const L = [['Neden sızıyor?', 'Henüz bilinmiyor. Bu bir ölçüm, açıklama değil.', W('k4', 'neden') - 0.2], ['Bağımsız yineleme', 'Henüz yok. Kapı herkese açık.', W('k4', 'bağımsız') - 0.2]]; L.forEach(([b, s_, t0], i) => { const q = cik(ar(t, t0, t0 + 0.7)), y = 372 + i * 218; if (q <= 0) return; cam(c, 960, y + (1 - q) * 30, 820, 176, 24, q, i ? R.altin : R.mor); yaz(c, b, 1004, y + 74, { b: 46, a: 800, al: q }); yaz(c, s_, 1004, y + 126, { b: 31, a: 400, r: R.buz, al: q }); }); c.restore(); }
});

/* ---- k5: her şey açık */
sahne('acik', (c, t) => {
  fon(c, t, R.nane, 0.5, 0.45, 0.16);
  const L = [['Kod', 'araç, deneyler, testler', W('k5', 'kod'), R.mavi], ['Kayıtlar', 'her koşunun ham sonucu', W('k5', 'kayıtlar'), R.nane], ['Tutmayan beklentiler', 'olduğu gibi, saklanmadan', W('k5', 'tutmayan'), R.mercan]];
  acilan(c, 'Her şey açık', EN / 2, 252, { b: 98, a: 800, h: 'center' }, t, W('k5', 'her') - 0.1);
  L.forEach(([b, s, t0, r], i) => { const p = yay(ar(t, t0 - 0.1, t0 + 0.6), 1.1), x = 150 + i * 550, y = 356; if (p <= 0) return; cam(c, x, y + (1 - p) * 34, 510, 236, 26, kis(p), r); onay(c, x + 62, y + 84, 46, r, yum(ar(t, t0 + 0.2, t0 + 0.7))); yaz(c, b, x + 40, y + 168, { b: i > 1 ? 40 : 48, a: 800, al: kis(p) }); yaz(c, s, x + 40, y + 208, { b: 27, a: 400, r: R.gri, al: kis(p) }); });
  const q = gor(t, W('k5', 'isteyen') - 0.2, 1e9, 0.5); if (q > 0) { cam(c, 330, 684, 1260, 220, 26, q, null); yaz(c, 'GitHub', 384, 756, { b: 30, a: 600, r: R.gri, al: q }); yaz(c, 'github.com/emirhanakcay001-ai/nester', 620, 756, { b: 38, a: 500, mono: true, al: q, ar: -0.5 }); yaz(c, 'Hugging Face', 384, 846, { b: 30, a: 600, r: R.gri, al: q }); yaz(c, 'huggingface.co/emirhanakcay', 620, 846, { b: 38, a: 500, mono: true, al: q, ar: -0.5 }); }
});

/* ---- l1–l3: kapanış */
sahne('kapanis', (c, t) => {
  const g = W('l2', 'küçük') - 0.1, k = W('l2', 'ama') - 0.1, a = B('l3') - 0.1, son = E('l3') + 2.6, S = [['Küçük bir dokunuş, küçük kalmayabilir.', g, k - 0.1], ['Ama nereye gideceği görülebilir…', k, W('l2', 've') - 0.1], ['ve durdurulabilir.', W('l2', 've'), a - 0.4]];
  const top = c.createLinearGradient(0, 0, 0, BOY * 0.55); top.addColorStop(0, `rgba(3,6,18,${0.6 * gor(t, g)})`); top.addColorStop(1, 'rgba(3,6,18,0)'); c.fillStyle = top; c.fillRect(0, 0, EN, BOY);
  for (const [s, b, e] of S) acilan(c, s, EN / 2, 232, { b: 66, a: 800, h: 'center' }, t, b, e);
  const cik_ = 1 - yum(ar(t, son - 0.5, son + 0.1)); baslik(c, t, a, EN / 2, 274, 190, { al: cik_ }); acilan(c, 'Kesmeden önce gör.', EN / 2, 372, { b: 54, a: 400, h: 'center', r: R.buz, al: cik_ }, t, W('l3', 'kesmeden') - 0.05);
  // künye
  const p = gor(t, son, 1e9, 0.7); if (p > 0) {
    c.fillStyle = `rgba(4,8,22,${0.5 * p})`; c.fillRect(0, 0, EN, BOY); const x = 310, y = 74, w = 1300, h = 530; cam(c, x, y, w, h, 34, p, null); c.save(); c.globalAlpha *= p;
    yaz(c, 'NEŞTER', x + 70, y + 138, { b: 104, a: 800, ar: 12, isik: 20, ir: R.mavi, r: '#FFFFFF' }); yaz(c, 'Kesmeden önce gör.', x + 74, y + 192, { b: 36, a: 400, r: R.buz }); cizgi(c, [[x + 74, y + 230], [x + 780, y + 230]], { r: R.mercan, kal: 3, al: 0.8 });
    yaz(c, 'Araştırma ve araç', x + 74, y + 284, { b: 26, a: 400, r: R.gri }); yaz(c, 'Emirhan Akçay', x + 74, y + 332, { b: 44, a: 800 }); yaz(c, 'github.com/emirhanakcay001-ai/nester', x + 74, y + 398, { b: 28, a: 500, mono: true, r: R.buz, ar: -0.5 }); yaz(c, 'huggingface.co/spaces/emirhanakcay/nester', x + 74, y + 440, { b: 28, a: 500, mono: true, r: R.buz, ar: -0.5 }); yaz(c, 'Kod MIT · metin ve veri CC BY 4.0', x + 74, y + 488, { b: 22, a: 400, r: R.soluk });
    if (V.kare_kod) { const K = V.kare_kod, n = K.length, b = 316 / n, qx = x + w - 70 - 356, qy = y + 58; kutu(c, qx, qy, 356, 356, 22, { d: '#F4F7FF' }); c.fillStyle = '#0B1430'; K.forEach((r, i) => [...r].forEach((v, j) => { if (v === '1') c.fillRect(qx + 20 + j * b, qy + 20 + i * b, b + 0.4, b + 0.4); })); yaz(c, 'tarayıcıda dene', qx + 178, qy + 404, { b: 27, a: 600, h: 'center', r: R.buz }); }
    c.restore(); }
});
