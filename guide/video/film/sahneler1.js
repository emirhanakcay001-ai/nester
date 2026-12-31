/* 1. bölüm: giriş, modelin içi, soru, çabem, mühür. Sayılar yalnız veri.json'dan (V) gelir. */
'use strict';
const IZ = {};  // 3B noktaların ekran izleri
const iz = (cekim, ad, t) => { const k = Z.cekim.find(x => x.ad === cekim), L = IZ[cekim].iz[ad], i = kis((t - k.bas) * KARE, 0, L.length - 1), a = L[Math.floor(i)], b = L[Math.min(L.length - 1, Math.floor(i) + 1)], u = i - Math.floor(i); return { x: kar(a[0], b[0], u), y: kar(a[1], b[1], u), z: kar(a[2], b[2], u), g: a[2] > 0 }; };
/** 3B noktaya bağlı etiket: ince bir çizgiyle nesneye tutunur. */
function isaret(c, p, s, t, a, b, o = {}) {
  const al = gor(t, a, b, 0.4, 0.3) * (p.g ? 1 : 0); if (al <= 0.003) return;
  const k = cik(ar(t, a, a + 0.6)), dy = o.dy ?? -70;
  const f = { b: o.b || 30, a: 600 }, L = Array.isArray(s) ? s : [s], w = Math.max(...L.map((q, i) => olc(c, q, i ? { b: 23, a: 500, mono: true } : f))) + 44, h = 22 + f.b * 1.15 + (L.length - 1) * 34;
  // etiket ekranın içinde kalır
  const x = kis(p.x + (o.dx ?? 0), w / 2 + 40, EN - w / 2 - 40), y0 = kis(p.y + dy * k - (dy < 0 ? h : 0), 104, BOY - h - 40), ucu = [kis(p.x, x - w / 2 + 14, x + w / 2 - 14), p.y < y0 ? y0 : p.y > y0 + h ? y0 + h : y0 + h / 2];
  if (p.y >= y0 && p.y <= y0 + h) ucu[0] = p.x < x ? x - w / 2 : x + w / 2;
  cizgi(c, [[p.x, p.y], ucu], { r: o.r || R.buz, kal: 2, al: al * 0.8 });
  daire(c, p.x, p.y, 4.5, { d: o.r || R.buz, al, isik: 10 });
  cam(c, x - w / 2, y0, w, h, 14, al, null);
  L.forEach((q, i) => yaz(c, q, x, y0 + 12 + f.b * 0.92 + i * 34, i ? { b: 23, a: 500, mono: true, r: o.r2 || R.buz, h: 'center', al } : { ...f, r: o.yr || karis(o.r || R.buz, '#FFFFFF', 0.35), h: 'center', al }));
}
function karart(c, x, y, r, al) { const g = c.createRadialGradient(x, y, 0, x, y, r); g.addColorStop(0, `rgba(3,6,18,${al})`); g.addColorStop(0.55, `rgba(3,6,18,${al * 0.62})`); g.addColorStop(1, 'rgba(3,6,18,0)'); c.fillStyle = g; c.fillRect(0, 0, EN, BOY); }
function yanKarart(c, al, sag = false, en = 0.55) { const g = c.createLinearGradient(sag ? EN : 0, 0, sag ? EN * (1 - en) : EN * en, 0); g.addColorStop(0, `rgba(4,8,22,${al})`); g.addColorStop(1, 'rgba(4,8,22,0)'); c.fillStyle = g; c.fillRect(0, 0, EN, BOY); }

/* ---- p1: model bir cümle yazar, ekinde hata vardır */
sahne('yazim', (c, t, s) => {
  fon(c, t, R.mavi, 0.5, 0.4, 0.14);
  const L = SOZ?.yazim || [['Kedi', 0], ['lar', 1], [' bahçede uyuyor.', 0]], tam = L.map(x => x[0]).join(''), b = 104, f = { b, a: 600, ar: -2 };
  const yazma = 0.7, hiz = 0.105, n = Math.floor(kis((t - yazma) / hiz, 0, tam.length)), top = olcH(c, tam, f), x0 = (EN - top) / 2, y = BOY * 0.53;
  const hata = W('p1', 'hata'), kirmizi = yum(ar(t, hata - 0.15, hata + 0.35)), son = s.bit - 0.75, git = yum(ar(t, son, s.bit - 0.1));
  yaz(c, 'dil modeli yazıyor', EN / 2, y - 190, { b: 30, a: 500, mono: true, r: R.soluk, h: 'center', al: gor(t, 0.4, son, 0.5) });
  let x = x0, k = 0;
  for (const [m, h] of L) {
    const g = m.slice(0, Math.max(0, n - k)), w = olcH(c, m, f);
    if (h) {
      const cx = x + w / 2, kucul = 1 - git, p = 1 + 0.05 * Math.sin((t - hata) * 7) * kirmizi * (1 - git);
      c.save(); c.translate(cx, y - b * 0.3); c.scale(p * kucul, p * kucul); c.translate(-cx, -(y - b * 0.3));
      yazH(c, g, x, y, { ...f, r: karis(R.kemik, R.mercan, kirmizi), isik: 34 * kirmizi, ir: R.mercan });
      c.restore();
      if (kirmizi > 0) { const P = []; for (let i = 0; i <= 60; i++) P.push([x + 4 + (w - 10) * i / 60, y + 30 + 6 * Math.sin(i * 0.62)]); cizgi(c, parca(P, kirmizi), { r: R.mercan, kal: 5, isik: 12, al: 1 - git }); }
      daire(c, cx, y - b * 0.3, 26 * git * (1 - 0.35 * ar(t, s.bit - 0.2, s.bit + 0.3)), { d: '#FFC3B8', isik: 60, k: null, al: git });
      if (git > 0) daire(c, cx, y - b * 0.3, 60 * git, { d: saydam(R.mercan, 0.35), isik: 80, al: git });
    } else yazH(c, g, x, y, { ...f, al: 1 - git });
    x += w; k += m.length;
  }
  if (n < tam.length || (t * 1.9) % 1 < 0.55) { const cx = x0 + olcH(c, tam.slice(0, n), f) + 8; kutu(c, cx, y - b * 0.78, 6, b * 0.98, 3, { d: R.mavi, al: (1 - git) * ar(t, 0.3, 0.6) }); }
  yaz(c, 'temsilî', EN - 64, BOY - 56, { b: 22, a: 400, r: R.soluk, h: 'right', al: gor(t, 1, son) });
});

/* ---- p2–p4: neşter, dalga, ad */
function baslik(c, t, a, x, y, b, o = {}) {
  const S = 'NEŞTER', ar_ = b * 0.16, w = olc(c, S, { b, a: 800, ar: ar_ }), x0 = x - (w - ar_) / 2, p = ar(t, a, a + 0.55), g = cik(ar(t, a + 0.18, a + 1.15)), al = o.al ?? 1, orta = y - b * 0.37;
  if (p <= 0 || al <= 0) return;
  for (const u of [-1, 1]) {
    c.save(); c.beginPath(); c.rect(0, u < 0 ? y - b * 1.35 : orta, EN, u < 0 ? orta - (y - b * 1.35) : b); c.clip();
    yaz(c, S, x0 + u * -(1 - g) * 90, y + u * (1 - g) * b * 0.42, { b, a: 800, ar: ar_, r: '#FFFFFF', al: al * kis(g * 1.5), isik: 36 * (o.isik ?? 1), ir: R.mavi });
    c.restore();
  }
  if (p < 1 || g < 1) cizgi(c, [[x0 - 120, orta], [x0 - 120 + (w + 240) * cik(p), orta]], { r: '#FFFFFF', kal: 4, isik: 40, al: al * (1 - gir(ar(t, a + 0.3, a + 1.2))) });
}
sahne('acilis', (c, t) => {
  const a = B('p4') - 0.12, x = EN / 2;
  isaret(c, iz('acilis', 'kume1', t), 'buraya hiç dokunmadın', t, E('p3') + 0.15, a - 0.35, { dy: -96, dx: 60, r: R.mercan, b: 34 });
  karart(c, x, BOY * 0.44, 980, 0.80 * yum(ar(t, a - 0.5, a + 0.6)));
  baslik(c, t, a, x, 500, 216);
  const S = [['ölçen', 'Ölç', R.mavi], ['önceden', 'Öngör', R.altin], ['durduran', 'Durdur', R.nane]];
  acilan(c, 'Tek bir düzeltme nereye kadar gider?', x, 606, { b: 50, a: 400, r: R.buz, h: 'center' }, t, W('p4', 'bir') + 0.1);
  S.forEach(([w, ad, r], i) => {
    const t0 = W('p4', w), p = yay(ar(t, t0, t0 + 0.6), 1.6), xx = x + (i - 1) * 330;
    if (t > t0) { c.save(); c.translate(xx, 730); c.scale(p, p); c.translate(-xx, -730); etiket(c, ad, xx, 730, { b: 42, a: 800, r, h: 'center', pay: 38 }); c.restore(); }
  });
});

/* ---- a1–a2: sayılar */
const bin = n => Math.round(n).toString().replace(/\B(?=(\d{3})+(?!\d))/g, '.');
sahne('ucus', (c, t) => {
  const a = W('a1', 'yüz'), b = W('a1', 'milyarlarca'), P = Object.values(V.parametre), n = t < b ? sayac(t, a - 0.1, 1.5, 0, P[0]) : kar(P[0], P[1], cik(ar(t, b, b + 1.6)));
  const al = gor(t, a - 0.2, E('a1') + 0.55, 0.4, 0.4);
  if (al > 0) {
    karart(c, EN / 2, BOY * 0.52, 900, 0.78 * al);
    yaz(c, bin(n), EN / 2, BOY * 0.55, { b: 148, a: 500, mono: true, h: 'center', ar: -5, al, isik: 30, ir: R.mavi, r: '#FFFFFF' });
    yaz(c, t < b ? 'sayı var bu küçük modelin içinde' : 'sayı var bu modelin içinde', EN / 2, BOY * 0.55 + 84, { b: 42, a: 400, h: 'center', r: R.buz, al });
    yaz(c, t < b ? 'Qwen2.5-0.5B' : 'Qwen3-4B', EN / 2, BOY * 0.55 - 160, { b: 32, a: 500, mono: true, h: 'center', r: R.mavi, al });
  }
  // a2: üst üste binen bilgiler
  const Y = [['Dilbilgisi', 'dilbilgisi', R.mavi, -1], ['Bilgiler', 'bilgiler', R.altin, 0], ['Alışkanlıklar', 'alışkanlıklar', R.mor, 1]], ust = W('a2', 'üst'), k = yum(ar(t, ust - 0.9, ust + 0.5)), a2 = gor(t, B('a2') - 0.1, 1e9, 0.3);
  if (a2 > 0) karart(c, EN / 2, BOY * 0.5, 900, 0.62 * a2);
  c.save(); c.globalCompositeOperation = 'lighter';
  for (const [s, w, r, i] of Y) { const g = cik(ar(t, W('a2', w) - 0.1, W('a2', w) + 0.6)); yaz(c, s, EN / 2 + i * 610 * (1 - k), BOY * 0.54 + i * 16 * k + (1 - g) * 40, { b: kar(76, 190, k), a: 800, h: 'center', r, al: g * kar(1, 0.62, k), ar: -2 }); }
  c.restore();
  kayit(c, t, W('a1', 'milyarlarca') + 0.5, 1e9, { b: 'Modelin içindeki sayılar', w: 600, L: [['Adı', 'parametre (ağırlık)'], ['En küçük model', bin(P[0])], ['En büyük model', bin(P[1])]], k: 'ilk deney · ağırlık dosyalarından sayıldı' });
});

/* ---- a3–a4: gergin ağ */
sahne('gergin', (c, t) => {
  const p = iz('gergin', 'cekilen', t), u1 = iz('gergin', 'uzak1', t), u2 = iz('gergin', 'uzak2', t), a4 = B('a4'), z = W('a4', 'aynı');
  isaret(c, p, 'düzelttiğin cevap', t, a4 + 0.2, 1e9, { dx: -250, dy: -30, r: R.buz });
  isaret(c, u1, 'başka bir cevap', t, z, 1e9, { dy: -90, r: R.kayisi });
  isaret(c, u2, 'başka bir cevap', t, z + 0.5, 1e9, { dy: -90, r: R.kayisi });
  kayit(c, t, W('a4', 'düzeltmek'), 1e9, { b: 'Düzeltme nasıl yapıldı?', w: 640, L: [['Yöntem', 'LoRA, rütbe 4, MLP çıkışı'], ['Eniyileme', 'Adam, öğrenme hızı 0,001'], ['Uzunluk', '160 adım']], k: 'preregistration/on_kayit.md' });
});

/* ---- b1–b2: soru */
sahne('soru', (c, t, s) => {
  fon(c, t, R.mavi, 0.68, 0.45, 0.22);
  const cx = EN * 0.655, cy = BOY * 0.52, A = W('b2', 'yalnız'), K = W('b2', 'arkasındaki'), H = W('b2', 'yoksa');
  const y1 = ar(t, A - 0.2, A + 0.3), y2 = ar(t, K - 0.2, K + 0.5), y3 = ar(t, H, H + 1.2), nab = 1 + 0.05 * Math.sin(t * 5);
  const g = cik(ar(t, s.bas + 0.4, s.bas + 1.4));
  acilan(c, 'Tek bir biçim', 130, 420, { b: 82, a: 800 }, t, W('b1', 'tek'));
  acilan(c, 'öğretince', 130, 516, { b: 82, a: 800 }, t, W('b1', 'öğretince'));
  acilan(c, 'ne değişir?', 130, 612, { b: 82, a: 800, r: R.mercan }, t, W('b1', 'ne'));
  // kuralın öteki biçimleri: halka; uzakta başka bir kural
  const N = 7, r1 = 190, X2 = EN * 0.895, Y2 = BOY * 0.30, ip = yum(y3);
  for (let i = 0; i < N; i++) { const a = i / N * 6.283 + t * 0.10, x = cx + r1 * Math.cos(a) * g, y = cy + r1 * Math.sin(a) * g, d = yum(kis(y2 * 1.8 - i * 0.11)); cizgi(c, [[cx, cy], [x, y]], { r: karis(R.soluk, R.mavi, d), kal: 2 + 2 * d, al: g * (0.4 + 0.6 * d) }); daire(c, x, y, 20 * g, { d: karis('#24345F', R.mavi, d), isik: 26 * d }); }
  for (let i = 0; i < 6; i++) { const a = i / 6 * 6.283 - t * 0.12, x = X2 + 88 * Math.cos(a), y = Y2 + 88 * Math.sin(a), d = yum(kis((y3 - 0.45) * 2.6 - i * 0.12)); cizgi(c, [[X2, Y2], [x, y]], { r: karis(R.soluk, R.mor, d), kal: 2 + d, al: g * (0.35 + 0.65 * d) }); daire(c, x, y, 13, { d: karis('#24345F', R.mor, d), isik: 22 * d, al: g }); }
  daire(c, X2, Y2, 17, { d: karis('#24345F', R.mor, yum(kis(y3 * 2 - 0.9))), al: g, isik: 20 * y3 });
  const P = []; for (let i = 0; i <= 40; i++) { const u = i / 40; P.push([kar(cx + r1, X2 - 88, u), kar(cy - 40, Y2 + 30, u) - Math.sin(u * 3.14) * 60]); }
  cizgi(c, parca(P, ip), { r: R.mor, kal: 3, kesik: [4, 14], isik: 12 });
  if (y1 > 0 && y2 < 1) daire(c, cx, cy, 60 + 60 * ((t - A) % 1.1), { k: saydam(R.mercan, 0.7 * (1 - ((t - A) % 1.1) / 1.1)), kal: 3 });
  daire(c, cx, cy, 36 * g * nab, { d: R.mercan, isik: 40 });
  const e = (s, x, y, a, r) => { const p = cik(ar(t, a, a + 0.6)); if (p > 0) etiket(c, s, x, y + (1 - p) * 22, { b: 32, a: 600, h: 'center', r, yr: '#FFFFFF', al: p, d: '#0B1536', dolu: 1 }); };
  e('o cevap mı?', cx, cy + 92, A - 0.1, karis(R.mercan, '#FFFFFF', 0.4));
  e('arkasındaki kural mı?', cx, cy + r1 + 84, K - 0.1, karis(R.mavi, '#FFFFFF', 0.4));
  e('başka bir kural mı?', X2, Y2 + 172, W('b2', 'başka') - 0.1, karis(R.mor, '#FFFFFF', 0.4));
});

/* ---- b3: deney tüpü */
sahne('tup', (c, t) => {
  yanKarart(c, 0.55, true, 0.6);
  const x = EN * 0.655, a = W('b3', 'doğru');
  acilan(c, 'Deney tüpü:', x, 330, { b: 46, a: 400, r: R.buz }, t, W('b3', 'deney') - 0.1);
  acilan(c, 'dilbilgisi', x, 424, { b: 92, a: 800 }, t, W('b3', 'dilbilgisi') - 0.05);
  const L = ['Doğru cevap kesindir, tartışılmaz.', 'Uydurma kelimeyle bile sınanır.', 'Aynı kural, başka dillerde de vardır.'];
  L.forEach((s, i) => { const t0 = W('b3', 'dilbilgisi') + 0.55 + i * 0.42, p = cik(ar(t, t0, t0 + 0.6)), y = 524 + i * 68; onay(c, x + 18, y - 12, 30, R.nane, yum(ar(t, t0 + 0.1, t0 + 0.5))); yaz(c, s, x + 58 + (1 - p) * 30, y, { b: 35, a: 400, r: R.kemik, al: p }); });
});

/* ---- c1–c4: çabem */
sahne('cabem', (c, t) => {
  const a = W('c4', 'kuralı'), y0 = 150, x = EN * 0.70, al = gor(t, a - 0.3, 1e9, 0.5);
  etiket(c, 'sözlükte yok', EN * 0.5, 170, { b: 32, r: R.gri, h: 'center', al: gor(t, W('c2', 'böyle') - 0.1, E('c2') + 0.7) });
  if (al > 0) {
    cam(c, x - 60, y0, 530, 300, 24, al, R.nane);
    c.save(); c.globalAlpha *= al;
    yaz(c, 'Ünlü uyumu', x - 24, y0 + 60, { b: 38, a: 800 });
    const S = [['a  ı  o  u', '-lar', R.gri, 0], ['e  i  ö  ü', '-ler', R.nane, 1]];
    S.forEach(([l, e, r, d], i) => { const y = y0 + 132 + i * 66, p = cik(ar(t, a + 0.2 + i * 0.25, a + 0.8 + i * 0.25)), v = d ? yum(ar(t, a + 0.9, a + 1.3)) : 0; if (v) kutu(c, x - 34, y - 46, 478, 62, 12, { d: saydam(R.nane, 0.15 * v), k: saydam(R.nane, 0.6 * v) }); yaz(c, l, x - 16, y, { b: 40, a: 600, r: karis(R.kemik, r, v), al: p }); ok(c, x + 218, y - 13, x + 296, y - 13, { r: karis(R.gri, r, v), kal: 4, p }); yaz(c, e, x + 330, y, { b: 40, a: 800, r: karis(R.kemik, r, v), al: p }); });
    yaz(c, 'Son ünlü hangi kümedeyse, ek ona uyar.', x - 24, y0 + 268, { b: 23, a: 400, r: R.gri, al: ar(t, a + 1, a + 1.5) });
    c.restore();
  }
});

/* ---- c5: üretecin kelimeleri */
const AD = { tr_harmony: 'Türkçe', hu_harmony: 'Macarca', fi_harmony: 'Fince', en_number: 'İngilizce', es_number: 'İspanyolca', es_gender: 'İspanyolca' };
sahne('kelimeler', (c, t, s) => {
  fon(c, t, R.mavi, 0.7, 0.5, 0.2);
  const K = ['tr_harmony', 'hu_harmony', 'fi_harmony', 'en_number', 'es_number'], x0 = 700, gen = 238, a = s.bas - 0.4;
  c.save(); c.beginPath(); c.rect(x0 - 60, 0, EN, BOY); c.clip();
  K.forEach((k, i) => {
    const L = V.kelime[k], r = DIL[k.slice(0, 2)], hiz = (i % 2 ? -1 : 1) * (62 + 13 * i), adim = 66, x = x0 + i * gen;
    for (let j = -2; j < 19; j++) {
      const kay = ((t - a) * hiz) / adim, n = Math.floor(kay), y = 60 + (j + (kay - n)) * adim, w = L[(((j - n) % L.length) + L.length) % L.length], u = Math.abs(y - BOY * 0.5) / (BOY * 0.5), p = ar(t, a + i * 0.08, a + 0.6 + i * 0.08);
      yaz(c, w, x, y, { b: 38, a: 600, r: karis(r, '#FFFFFF', 0.22), al: p * Math.pow(kis(1.08 - u), 1.5) * 0.92 });
    }
  });
  c.restore();
  yanKarart(c, 0.7, false, 0.42);
  acilan(c, 'Ezberlenemez', 110, 470, { b: 78, a: 800, ar: -2 }, t, W('c5', 'ezberlemiş') - 0.1);
  acilan(c, 'Bu kelimeler hiçbir', 114, 550, { b: 36, a: 400, r: R.buz }, t, W('c5', 'bir') - 0.1);
  acilan(c, 'sözlükte yok.', 114, 600, { b: 36, a: 400, r: R.buz }, t, W('c5', 'bir') + 0.2);
  yaz(c, 'kilitli tohum + üreteç', 114, 672, { b: 24, a: 500, mono: true, r: R.mavi, al: gor(t, W('c5', 'uydurduğu') - 0.1) });
});

/* ---- c6: beş dil, altı kural */
sahne('diller', (c, t) => {
  fon(c, t, R.mor, 0.5, 0.35, 0.2);
  const u = W('c6', 'türkçe'), n1 = W('c6', 'ingilizce'), n2 = W('c6', 'cinsiyet') - 0.7;
  acilan(c, 'Beş dil, altı kural', EN / 2, 232, { b: 74, a: 800, h: 'center' }, t, B('c6') - 0.05);
  // kelime + biçim: üretecin gerçek kelimeleri, kuralın gerçek biçimleri
  const S = [
    ['Ünlü uyumu', 0, [['Türkçe', 'tr', 'mosum', 'lar', 'ler', u], ['Macarca', 'hu', 'kolót', 'ban', 'ben', W('c6', 'macarca')], ['Fince', 'fi', 'mönnär', 'issä', 'issa', W('c6', 'fincede')]]],
    ['Sayı uyumu', 1, [['İngilizce', 'en', 'glendobs ', 'are', 'is', n1], ['İspanyolca', 'es', 'vunvonos ', 'son', 'es', W('c6', 'ispanyolcada')]]],
    ['Cinsiyet uyumu', 2, [['İspanyolca', 'es', 'ginova ', 'nueva', 'nuevo', n2]]]];
  const gen = 500, ara = 50, x0 = (EN - 3 * gen - 2 * ara) / 2;
  for (const [ad, i, L] of S) {
    const x = x0 + i * (gen + ara), a = L[0][5] - 0.25, p = cik(ar(t, a, a + 0.7));
    yaz(c, ad, x + gen / 2, 366 + (1 - p) * 20, { b: 38, a: 600, h: 'center', r: R.buz, al: p });
    cizgi(c, [[x + gen / 2 - 60 * p, 388], [x + gen / 2 + 60 * p, 388]], { r: R.mavi, kal: 3, al: p });
    L.forEach(([dil, k, kel, e, y_, t0], j) => {
      const q = yay(ar(t, t0 - 0.1, t0 + 0.55), 1.1), y = 424 + j * 178; if (q <= 0) return;
      const r = DIL[k]; c.save(); c.translate(x + gen / 2, y + 76); c.scale(0.86 + 0.14 * q, 0.86 + 0.14 * q); c.translate(-x - gen / 2, -y - 76);
      cam(c, x, y, gen, 154, 20, kis(q * 1.3), r);
      yaz(c, dil, x + 30, y + 46, { b: 26, a: 600, r: karis(r, '#FFFFFF', 0.3), al: kis(q) });
      const w = yaz(c, kel, x + 30, y + 112, { b: 48, a: 600, al: kis(q) });
      const ew = yaz(c, e, x + 30 + w, y + 112, { b: 48, a: 800, r, al: kis(q), isik: 16 });
      const xx = x + gen - 30, yw = yaz(c, y_, xx, y + 48, { b: 30, a: 600, r: R.gri, h: 'right', al: kis(q) }); cizgi(c, [[xx - yw - 6, y + 38], [xx + 6, y + 38]], { r: R.mercan, kal: 3.5, al: kis(q) * ar(t, t0 + 0.4, t0 + 0.7) });
      c.restore();
    });
  }
});

/* ---- c7: puan nedir */
function yuzlu(c, x, y, a, n, o = {}) {  // 10 × 10 cümle; yanlış olanlar mercan
  const sira = yuzlu.s || (yuzlu.s = [...Array(100).keys()].sort((p, q) => rast(p + 3) - rast(q + 3)));
  for (let i = 0; i < 100; i++) {
    const s = sira.indexOf(i), v = kis(n - s), xx = x + (i % 10) * a, yy = y + Math.floor(i / 10) * a, r = a * 0.36;
    daire(c, xx, yy, r * (1 + 0.18 * Math.sin(Math.PI * kis(v))), { d: karis(o.d || '#2C427C', o.r || R.mercan, v), al: (o.al ?? 1) * (o.g ? cik(ar(o.g, (i % 10 + Math.floor(i / 10)) * 0.02, 0.4 + (i % 10 + Math.floor(i / 10)) * 0.02)) : 1), isik: v > 0.5 ? 10 : 0 });
  }
}
sahne('olcu', (c, t) => {
  fon(c, t, R.mercan, 0.32, 0.5, 0.12);
  const a = B('c7') - 0.1, k = W('c7', 'yanlış'), d = W('c7', 'değişimi') - 0.5, n = kar(4 * yum(ar(t, k - 0.1, k + 0.5)), 46, yum(ar(t, d - 0.9, d + 0.3))), x = 330, y = 272;
  yuzlu(c, x, y, 62, n, { g: Math.max(0.0001, t - a) });
  yaz(c, '100 cümle', x + 279, y + 662, { b: 34, a: 600, h: 'center', r: R.gri, al: gor(t, a) });
  const X = 1120;
  yaz(c, say(Math.round(n)), X, 470, { b: 210, a: 800, r: karis(R.kemik, R.mercan, kis(n / 30)), al: gor(t, k - 0.1), ar: -8 });
  yaz(c, 'yanlış', X + olc(c, say(Math.round(n)), { b: 210, a: 800, ar: -8 }) + 26, 470, { b: 60, a: 400, r: R.buz, al: gor(t, k) });
  const p = cik(ar(t, d + 0.1, d + 0.8));
  if (p > 0) { cam(c, X, 540, 560, 172, 24, p, R.mercan); yaz(c, '4 → 46', X + 40, 604, { b: 36, a: 500, mono: true, r: R.gri, al: p }); yaz(c, '+42 puan', X + 40, 678, { b: 62, a: 800, r: R.mercan, al: p, isik: 14 }); }
  yaz(c, 'temsilî örnek', EN - 64, BOY - 56, { b: 22, a: 400, r: R.soluk, h: 'right', al: gor(t, k) });
});

/* ---- d1: hedef sonradan çizilirse her ok isabettir */
sahne('hedef', (c, t, s) => {
  fon(c, t, R.altin, 0.68, 0.5, 0.14);
  const hx = EN * 0.70, hy = BOY * 0.50, v = W('d1', 'sonucu') - 0.35, sap = v + 0.28, ciz = W('d1', 'beklentisini') - 0.2, u = ar(t, v, sap), tit = t > sap ? Math.exp(-(t - sap) * 6) * Math.sin((t - sap) * 60) * 0.05 : 0;
  const H = [[250, R.kemik], [190, R.mercan], [130, R.kemik], [70, R.mercan]];
  H.forEach(([r, k], i) => { const p = yum(ar(t, ciz + (3 - i) * 0.32, ciz + 0.62 + (3 - i) * 0.32)); if (p > 0) { c.save(); c.beginPath(); c.moveTo(hx, hy); c.arc(hx, hy, r + 4, -1.57, -1.57 + 6.2832 * p); c.closePath(); c.clip(); daire(c, hx, hy, r, { d: k === R.kemik ? '#DDE5F6' : R.mercan }); c.restore(); daire(c, hx + r * Math.cos(-1.57 + 6.2832 * p), hy + r * Math.sin(-1.57 + 6.2832 * p), 9 * (1 - ar(p, 0.95, 1)), { d: '#FFFFFF', isik: 20 }); } });
  if (u > 0) {
    c.save(); c.translate(hx - (1 - u) * 1500, hy - (1 - u) * 260 + 0); c.rotate(0.17 + tit);
    cizgi(c, [[-430, 0], [-6, 0]], { r: '#D9B98A', kal: 11, uc: 'butt' }); c.beginPath(); c.moveTo(14, 0); c.lineTo(-34, -17); c.lineTo(-24, 0); c.lineTo(-34, 17); c.closePath(); c.fillStyle = '#B9C6DE'; c.fill();
    for (const k of [-1, 1]) for (let i = 0; i < 2; i++) { c.beginPath(); c.moveTo(-340 - i * 46, 0); c.lineTo(-392 - i * 46, k * 34); c.lineTo(-432 - i * 40, k * 34); c.lineTo(-386 - i * 46, 0); c.closePath(); c.fillStyle = i ? R.mavi : R.buz; c.fill(); }
    c.restore();
    if (t > sap && t < sap + 0.5) daire(c, hx, hy, 20 + 160 * cik(ar(t, sap, sap + 0.5)), { k: saydam('#FFFFFF', 0.6 * (1 - ar(t, sap, sap + 0.5))), kal: 4 });
  }
  acilan(c, 'Önce ok atılıp', 120, 430, { b: 66, a: 800 }, t, v);
  acilan(c, 'hedef sonra çizilirse,', 120, 512, { b: 66, a: 800 }, t, ciz);
  acilan(c, 'her atış isabettir.', 120, 594, { b: 66, a: 800, r: R.altin }, t, W('d1', 'çoğu') - 0.05);
  yaz(c, 'Bilimdeki adı: HARKing, sonucu gördükten sonra beklenti yazmak', 122, 672, { b: 27, a: 400, r: R.gri, al: gor(t, W('d1', 'farkında') - 0.1) });
});

/* ---- d2: mühür */
sahne('muhur', (c, t) => {
  yanKarart(c, 0.42, false, 0.5);
  const D = V.kilit.deney, a = Z.cekim.find(x => x.ad === 'muhur').an.bas + Z.cekim.find(x => x.ad === 'muhur').bas;
  kayit(c, t, W('d2', 'beklentiler') + 0.2, 1e9, { b: 'Ön kayıt', x: 64, w: 610, r: R.mercan, L: [['Beklentiler', 'D1–D9, eşikleriyle'], ['Kilit anı', '27.12.2026 17:00:12', t > a ? R.mercan : R.buz], ['Kodun özeti (SHA-256)', D.ozet.slice(0, Math.floor(kis((t - a) * 26, 0, 16))) || '…', R.nane]], k: 'preregistration/on_kayit.md · preregistration/kilit_kaydi.md' });
});

/* ---- d3–d4: kura */
sahne('kura', (c, t) => {
  const D = V.kilit.deney, a = B('d3'), S = [['Türkçe', R.kayisi], ['İspanyolca', R.mor], ['İngilizce', R.mavi], ['Macarca', R.nane]];
  // üstte zaman çizgisi: mühür 17.00, rastgele sayı 17.20
  const x0 = 120, x1 = 600, y = 214, p = yum(ar(t, a + 0.1, W('d3', 'sonra') + 0.2)), al = gor(t, a - 0.1);
  karart(c, 330, 230, 640, 0.6 * al);
  cizgi(c, [[x0, y], [x1, y]], { r: R.soluk, kal: 3, al: al * 0.7 }); cizgi(c, [[x0, y], [kar(x0, x1, p), y]], { r: R.altin, kal: 4, al, isik: 10 });
  for (const [x, s1, s2, g, r] of [[x0, '17.00', 'mühür', 1, R.mercan], [x1, '17.20', 'rastgele sayı', ar(p, 0.85, 1), R.altin]]) { daire(c, x, y, 13, { d: karis(R.soluk, r, g), isik: 22 * g, al }); yaz(c, s1, x, y - 34, { b: 40, a: 500, mono: true, h: x === x0 ? 'left' : 'center', al: al * (0.35 + 0.65 * g) }); yaz(c, s2, x, y + 50, { b: 28, a: 400, h: x === x0 ? 'left' : 'center', r: R.buz, al: al * (0.35 + 0.65 * g) }); }
  S.forEach(([ad, r], i) => { const q = iz('kura', `kelime${i}`, t), L = IZ.kura.olay.filter(o => o[2] === i), t0 = Z.cekim.find(x => x.ad === 'kura').bas + L.at(-1)[1] + 0.75, g = gor(t, t0, 1e9, 0.4); yaz(c, ad, q.x, q.y + 62, { b: 30, a: 600, h: 'center', r: karis(r, '#FFFFFF', 0.35), al: g }); });
  const v = W('d3', 'rastgele') - 0.1, n = Math.floor(kis((t - v) * 34, 0, 64)), kr = [...Array(64).keys()].map(i => i < n ? D.deger[i] : '0123456789abcdef'[Math.floor(rast(i + Math.floor(t * 18) * 77) * 16)]).join('');
  const g = gor(t, v, 1e9, 0.4), x = 1196, w = 660;
  cam(c, x, 122, w, 262, 20, g, R.altin); c.save(); c.globalAlpha *= g;
  yaz(c, 'Herkese açık rastgele sayı', x + 30, 168, { b: 26, a: 800 });
  yaz(c, `drand, tur ${bin(D.tur)}`, x + 30, 206, { b: 21, a: 500, mono: true, r: R.altin });
  yaz(c, kr.slice(0, 32), x + 30, 258, { b: 29.5, a: 500, mono: true, r: '#FFE3B0' }); yaz(c, kr.slice(32), x + 30, 298, { b: 29.5, a: 500, mono: true, r: '#FFE3B0' });
  yaz(c, 'Kelimelerin tohumu bu sayıdan türetildi.', x + 30, 352, { b: 22, a: 400, r: R.gri, al: ar(t, v + 1.6, v + 2.1) }); c.restore();
  kayit(c, t, W('d4', 'kimse') - 0.1, 1e9, { b: 'Kelimeleri kimse seçemez', w: 589, y: 412, x: 1196, L: [['Önce', 'beklentiler ve kod'], ['Sonra', 'kelimeler']], k: null, r: R.nane });
});
