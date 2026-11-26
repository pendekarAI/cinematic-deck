# Adegan kustom dengan `Cinema.recipe`

Gunakan resep kustom jika tidak ada resep bawaan yang cocok. Contohnya: diagram alur khusus, peta, mekanisme yang perlu dianimasikan, atau adegan "hero" yang dibuat khusus untuk satu momen (seperti adegan WebGL di referensi). Tulis dalam satu file JS, lalu sertakan dengan `--recipes custom.js` saat build.

## API
```js
Cinema.recipe('nama', {
  build(c) {
    // c.root    : div 1920x1080 untuk konten adegan
    // c.scene   : elemen adegan (punya CSS var --bg --ink --dim --accent --accent2)
    // c.def     : objek adegan dari deck.json (field bebas milikmu)
    // c.pal     : {bg, ink, dim, accent, accent2}
    // c.el(tag, class, html, parent)   c.words(text)   c.rich(text)   c.autoSize(text)
    // c.canvas(res=1) : membuat canvas overlay 1920x1080, mengembalikan context 2D (koordinat 1920x1080)
    // c.fonts   : {display, text, serif, mono} (string CSS)
    return {
      beats: 3,                         // jumlah beat
      bg: 'stars',                      // latar default (bisa ditimpa def.bg)
      fx: { grain: .07, vignette: .5 },
      beat(b, instant, t) {},           // dipanggil saat beat berubah; instant=true saat mundur/lompat
      frame(t, dt) {},                  // dipanggil tiap frame (detik) selama adegan tampil
      destroy() {}                      // bersihkan (mis. WebGL context)
    };
  }
});
```
Elemen dengan `data-b` / `data-u` / `data-d` otomatis diatur oleh sistem beat, sama seperti resep `custom`.

**Agar bisa diedit di mode edit (E):** beri setiap elemen teks yang isinya berasal dari `c.def` atribut `data-k` berisi path field-nya, relatif terhadap objek adegan. Contoh: `e.dataset.k = 'heading'`, `` `marks.${i}.label` ``, `'stampSub'`. Elemen itu sebaiknya hanya berisi teks tersebut. Jika ada hiasan (ikon, garis), bungkus teksnya dalam `<span data-k="...">`. Untuk angka murni, tambahkan juga `data-num="1"` agar ketikan "2.750" disimpan sebagai angka 2750. Teks yang digambar di canvas tidak bisa diedit langsung. Helper lain tersedia di `Cinema.helpers` (`clamp`, `lerp`, `ease.outExpo/inOut/out3`, `rgba`, `fmtNum`, `compact`, `W`, `H`).

## Pola animasi per beat (tanpa lompatan saat mundur)
Simpan waktu mulai tiap beat, lalu hitung progres di `frame`:
```js
const T = [];
beat(b, instant, t) { for (let k = 0; k < 3; k++) T[k] = k > b ? null : (k === b ? (instant ? -1e9 : t) : (T[k] ?? -1e9)); },
frame(t) { const p = T[1] == null ? 0 : Cinema.helpers.clamp((t - T[1]) / 1.5); /* gambar dengan p */ }
```

## Contoh: diagram alur tiga langkah dengan panah yang tergambar
```js
Cinema.recipe('flow3', { build(c) {
  const d = c.def, x = c.canvas(), H = Cinema.helpers, T = [];
  const steps = d.steps || [];
  steps.forEach((s, i) => {
    const e = c.el('div', 'display abs', c.rich(s), c.root);
    Object.assign(e.style, { left: (160 + i * 560) + 'px', top: '480px', width: '440px', fontSize: '52px' });
    e.dataset.b = i;
  });
  return { beats: steps.length,
    beat(b, inst, t) { for (let k = 0; k < steps.length; k++) T[k] = k > b ? null : (k === b ? (inst ? -1e9 : t) : (T[k] ?? -1e9)); },
    frame(t) { x.clearRect(0, 0, 1920, 1080); x.strokeStyle = c.pal.accent; x.lineWidth = 4;
      for (let i = 1; i < steps.length; i++) { if (T[i] == null) continue; const p = H.ease.inOut(H.clamp((t - T[i]) / .9));
        const x0 = 160 + (i - 1) * 560 + 440, x1 = x0 + 100 * p; x.beginPath(); x.moveTo(x0, 540); x.lineTo(x1, 540); x.stroke(); } } };
}});
```
Di deck.json: `{ "id":"alur", "recipe":"flow3", "steps":["Petik","Jemur","Sangrai"], "notes":[…] }`.

## WebGL / three.js
Boleh dipakai untuk adegan hero: buat `<canvas>` sendiri di `c.root`, render di `frame`, lalu lepaskan context di `destroy`. Muat three.js hanya jika perlu, dan ingat bahwa file jadi bergantung pada CDN. Jika deck harus jalan offline atau di Artifact, sisipkan library-nya inline. Pastikan adegan tetap bermakna jika WebGL gagal: tangkap error dan tampilkan versi teks.
