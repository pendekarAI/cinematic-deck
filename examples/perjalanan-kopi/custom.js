/* Adegan khusus untuk "Perjalanan Secangkir Kopi" */
(() => {
  const s = document.createElement('style');
  s.textContent = `
  .stamp[data-b]{opacity:0;transform:rotate(-9deg) scale(2.4);filter:blur(6px)}
  .stamp[data-b].on{opacity:.93;transform:rotate(-9deg) scale(1);filter:none;transition:transform .55s cubic-bezier(.3,1.5,.5,1),opacity .25s,filter .3s;transition-delay:.15s}
  .rmark{position:absolute;width:420px;margin-left:-210px;text-align:center;font:500 25px/1.15 var(--f-mono);letter-spacing:.05em}
  .rmark i{display:block;width:2px;height:30px;margin:12px auto 0;background:currentColor;opacity:.55}
  .rzone{position:absolute;text-align:center;font:500 23px/1 var(--f-mono);letter-spacing:.16em;text-transform:uppercase;padding-top:16px;border-top:2px solid var(--accent)}`;
  document.head.appendChild(s);
})();

/* seeded random so the scene looks the same every time */
const kopiRand = seed => () => (seed = (seed * 16807) % 2147483647) / 2147483647;
const beatTimes = (T, n, b, inst, t) => { for (let k = 0; k < n; k++) T[k] = k > b ? null : (k === b ? (inst ? -1e9 : t) : (T[k] ?? -1e9)); };

/* 01 · KEBUN — profil gunung, zona arabika di atas 1.000 mdpl, titik petik merah */
Cinema.recipe('altitude', { build(c) {
  const d = c.def, p = c.pal, H = Cinema.helpers, x = c.canvas(), T = [];
  const X0 = 250, X1 = 1800, YB = 930, YT = 430, ay = a => YB - (a / 2000) * (YB - YT);
  const h = c.el('div', 'display words heading', c.words(d.heading), c.root); h.dataset.b = 0; h.dataset.k = 'heading'; h.style.fontSize = '62px';
  const zl = c.el('div', 'abs', c.rich(d.zoneLabel), c.root); zl.dataset.k = 'zoneLabel';
  Object.assign(zl.style, { left: (X0 + 24) + 'px', top: (ay(1000) - 50) + 'px', font: '500 26px/1 var(--f-mono)', color: p.accent2, letterSpacing: '.04em' }); zl.dataset.b = 1;
  const pl = c.el('div', 'abs', `<span style="display:inline-block;width:18px;height:18px;border-radius:50%;background:${p.accent};box-shadow:0 0 18px ${p.accent};margin-right:16px;vertical-align:-2px"></span><span data-k="pickLabel">${c.rich(d.pickLabel)}</span>`, c.root);
  Object.assign(pl.style, { left: X0 + 'px', top: '962px', font: '400 30px/1.2 var(--f-text)' }); pl.dataset.b = 2;
  const ridge = u => Math.min(1960, 140 + 1780 * Math.exp(-(((u - .56) / .19) ** 2)) + 640 * Math.exp(-(((u - .17) / .09) ** 2)) + 40 * Math.sin(u * 47) + 25 * Math.sin(u * 113));
  const rnd = kopiRand(7), cherries = [];
  while (cherries.length < 34) { const u = rnd(); const m = ridge(u); if (m < 1080) continue; const a = 1000 + (m - 1000) * (.15 + .8 * rnd()); cherries.push({ x: X0 + u * (X1 - X0), y: ay(a), d: rnd() * .9 }); }
  const P = (k, dur, dl, t) => T[k] == null ? 0 : H.clamp((t - T[k] - dl) / dur);
  return { beats: 3, bg: 'none',
    beat(b, inst, t) { beatTimes(T, 3, b, inst, t); },
    frame(t) {
      x.clearRect(0, 0, 1920, 1080); const r = H.ease.inOut(P(0, 1.8, .3, t)); if (r <= 0) return;
      x.font = `500 22px ${c.fonts.mono}`; x.textAlign = 'right'; x.textBaseline = 'middle';
      [0, 500, 1000, 1500, 2000].forEach(a => { x.globalAlpha = r * .6; x.fillStyle = p.dim; x.fillText(a ? H.fmtNum(a, {}) : '0 mdpl', X0 - 22, ay(a)); x.globalAlpha = r * .12; x.fillRect(X0, ay(a), X1 - X0, 1); });
      x.globalAlpha = r * .5; x.fillStyle = p.ink; x.fillRect(X0 - 1, YT - 20, 2, YB - YT + 20);
      const xe = X0 + (X1 - X0) * r; const path = new Path2D(); path.moveTo(X0, YB);
      for (let px = X0; px <= xe; px += 4) path.lineTo(px, ay(ridge((px - X0) / (X1 - X0))));
      path.lineTo(xe, YB); path.closePath();
      const g = x.createLinearGradient(0, YT, 0, YB); g.addColorStop(0, H.rgba(p.ink, .16)); g.addColorStop(1, H.rgba(p.ink, .03));
      x.globalAlpha = 1; x.fillStyle = g; x.fill(path);
      const z = H.ease.out3(P(1, 1.2, 0, t));
      if (z > 0) {
        x.save(); x.clip(path); x.globalAlpha = .28 * z; x.fillStyle = p.accent2; x.fillRect(X0, YT - 60, X1 - X0, ay(1000) - YT + 60); x.restore();
        x.globalAlpha = .9; x.strokeStyle = p.accent2; x.lineWidth = 3; x.setLineDash([14, 11]); x.beginPath(); x.moveTo(X0, ay(1000)); x.lineTo(X0 + (X1 - X0) * z, ay(1000)); x.stroke(); x.setLineDash([]);
      }
      x.globalAlpha = 1; x.strokeStyle = p.ink; x.lineWidth = 2.5; x.beginPath();
      for (let px = X0; px <= xe; px += 4) { const y = ay(ridge((px - X0) / (X1 - X0))); px === X0 ? x.moveTo(px, y) : x.lineTo(px, y); } x.stroke();
      cherries.forEach(q => { const s = P(2, .5, q.d, t); if (s <= 0) return; const k = 1 + 1.7 * Math.sin(Math.min(1, s) * Math.PI) * (1 - s);
        x.globalAlpha = 1; x.fillStyle = p.accent; x.shadowColor = p.accent; x.shadowBlur = 22; x.beginPath(); x.arc(q.x, q.y, 8 * k * s, 0, Math.PI * 2); x.fill(); x.shadowBlur = 0; });
      x.globalAlpha = 1;
    } };
}});

/* 03 · SANGRAI — panas mendorong biji dari hijau ke gelap; tanda tahap & tingkat sangrai */
Cinema.recipe('roast', { build(c) {
  const d = c.def, p = c.pal, H = Cinema.helpers, x = c.canvas();
  const BX = 160, BW = 1600, BY = 560, BH = 60, marks = d.marks || [], zones = d.zones || [], stops = d.stops;
  const h = c.el('div', 'display words heading', c.words(d.heading), c.root); h.dataset.b = 0; h.dataset.k = 'heading'; h.style.fontSize = '64px';
  marks.forEach((m, i) => { const e = c.el('div', 'rmark', `<span data-k="marks.${i}.label">${c.rich(m.label)}</span><i></i>`, c.root); e.style.left = (BX + BW * m.at / 100) + 'px'; e.style.top = (BY - 104) + 'px'; e.dataset.b = i; });
  const zb = marks.length;
  zones.forEach((z, i) => { const e = c.el('div', 'rzone', c.rich(z.label), c.root); e.dataset.k = `zones.${i}.label`; Object.assign(e.style, { left: (BX + BW * z.at / 100 + 4) + 'px', width: (BW * z.w / 100 - 8) + 'px', top: (BY + BH + 26) + 'px' }); e.dataset.b = zb; });
  const cl = c.el('div', 'text words', c.words(d.closing), c.root); cl.dataset.k = 'closing'; Object.assign(cl.style, { position: 'absolute', left: BX + 'px', right: '160px', top: '830px', fontSize: '46px', lineHeight: '1.25' }); cl.dataset.b = zb + 1;
  const target = b => b < marks.length ? marks[b].at / 100 : 1;
  const colAt = f => { let i = 0; while (i < stops.length - 2 && f > stops[i + 1][0]) i++; const [a, ca] = stops[i], [b, cb] = stops[i + 1]; const k = H.clamp((f - a) / (b - a)); const hx = s => [1, 3, 5].map(j => parseInt(s.slice(j, j + 2), 16)); const A = hx(ca), B = hx(cb); return `rgb(${A.map((v, j) => Math.round(H.lerp(v, B[j], k))).join(',')})`; };
  let pA = 0, pB = 0, tp = -1e9;
  const prog = t => H.lerp(pA, pB, H.ease.inOut(H.clamp((t - tp) / 1.5)));
  return { beats: marks.length + 2, bg: 'dust',
    beat(b, inst, t) { const tg = target(b); pA = inst ? tg : prog(t); pB = tg; tp = inst ? -1e9 : t; },
    frame(t) {
      x.clearRect(0, 0, 1920, 1080); const f = prog(t);
      const rr = (X, Y, W, Hh, r) => { x.beginPath(); x.roundRect ? x.roundRect(X, Y, W, Hh, r) : x.rect(X, Y, W, Hh); };
      x.globalAlpha = 1; x.fillStyle = H.rgba(p.ink, .07); rr(BX, BY, BW, BH, 30); x.fill();
      if (f > 0.001) {
        const g = x.createLinearGradient(BX, 0, BX + BW, 0); stops.forEach(([o, col]) => g.addColorStop(o, col));
        x.save(); x.beginPath(); x.rect(BX, BY - 10, BW * f, BH + 20); x.clip(); x.fillStyle = g; rr(BX, BY, BW, BH, 30); x.fill(); x.restore();
        const kx = BX + BW * f, ky = BY + BH / 2, heat = H.clamp(f * 1.2);
        x.shadowColor = '#ff7a2f'; x.shadowBlur = 30 + 60 * heat; x.fillStyle = colAt(f); x.beginPath(); x.ellipse(kx, ky, 46, 34, -.35, 0, Math.PI * 2); x.fill(); x.shadowBlur = 0;
        x.strokeStyle = H.rgba(p.ink, .85); x.lineWidth = 3; x.stroke();
        x.strokeStyle = H.rgba('#000000', .45); x.lineWidth = 4; x.beginPath(); x.moveTo(kx - 30, ky + 14); x.bezierCurveTo(kx - 8, ky - 4, kx + 6, ky + 8, kx + 30, ky - 14); x.stroke();
      }
    } };
}});

/* PENUTUP — "Siap diseduh." + stempel cupping */
Cinema.recipe('stamp', { build(c) {
  const d = c.def; const col = c.el('div', 'col center', null, c.root);
  const t = c.el('div', 'display words', c.words(d.text), col); t.style.fontSize = (d.size || 170) + 'px'; t.dataset.b = 0; t.dataset.k = 'text';
  const st = c.el('div', 'stamp abs mono', `<div data-k="stamp" style="font-size:56px;letter-spacing:.16em">${c.rich(d.stamp)}</div><div data-k="stampSub" style="font-size:30px;letter-spacing:.2em;margin-top:12px;opacity:.85">${c.rich(d.stampSub || '')}</div>`, c.root);
  Object.assign(st.style, { right: '220px', bottom: '150px', padding: '26px 44px', border: '5px solid ' + c.pal.accent, color: c.pal.accent, borderRadius: '12px', textAlign: 'center' }); st.dataset.b = 1;
  return { beats: 2, bg: 'dust' };
}});
