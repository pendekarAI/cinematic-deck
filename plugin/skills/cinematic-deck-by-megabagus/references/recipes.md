# Skema deck.json — resep, transisi, latar, palet

## Daftar isi
1. Struktur deck
2. Field umum setiap adegan
3. Resep: cover · statement · counter · chart · timeline · list · scale · quote · image · particles · compare · custom · boring (opsional)
4. Transisi (`enter`)
5. Latar (`bg`)
6. Palet & font
7. Kanvas & tata letak (untuk ukuran manual)

---

## 1. Struktur deck
```json
{
  "title": "Judul deck (tab browser)",
  "lang": "id",                       // "id" | "en" — format angka & teks tombol
  "theme": {
    "palette": "nocturne",            // palet dasar, lihat §6
    "colors": { "accent": "#ff6a3d" },// opsional: timpa warna tertentu
    "fonts": { "display": "\"Unbounded\", system-ui, sans-serif" } // opsional
  },
  "enter": "fade",                    // transisi default
  "hold": 5,                          // detik per beat saat putar otomatis (A)
  "hud": true,                        // false = sembunyikan nomor halaman
  "sound": false,                     // true = whoosh menyala sejak awal
  "scenes": [ /* adegan */ ]
}
```

## 2. Field umum setiap adegan
| Field | Arti |
|---|---|
| `id` | huruf kecil, unik, tanpa akhiran `-angka` (dipakai di URL `#id-2`) |
| `title` | nama adegan di overview (O) dan jendela catatan. **Bukan** teks di layar |
| `recipe` | nama resep (default `statement`) |
| `enter` | transisi masuk (§4) |
| `bg` | latar (§5); default tergantung resep, biasanya `dust` |
| `palette` / `colors` | ganti palet untuk adegan ini saja |
| `kicker` | label kecil MONO di kiri atas (mis. "Bab 2 · Data") |
| `notes` | string atau array per beat: ucapan + (arahan panggung) |
| `hold` / `holds` | detik per beat untuk putar otomatis (angka, atau array per beat) |
| `pages` | array label HUD per beat (mis. `["10³","10⁶"]`), menggantikan "03 / 12" |
| `fx` | efek adegan: `grain`, `vignette`, `lightleak`, `tilt`, `marquee`, `burst`, `letterbox`, `godrays`, `flare`, `weather`, `push`, `focus`, `bubbles`, `network`, `coderain`, `sparkles`, `rings`, `hud` (lihat effects.md) |
| `textfx` | efek teks: `scramble`, `type`, `glitch`, `marker`, `shine`, `flap`, `blur`, `neon`, `wave`, `gradient`, `reveal`, `outline`, `pop`, `underline`, `none` (lihat effects.md) |
| `warp` | kecepatan latar `stars`/`grid` (stars: 0.005–0.3; grid: 0.1–1) |

Teks di layar mendukung `**kata**` (warna aksen) dan `\n` (baris baru).

---

## 3. Resep

### `cover` — sampul sinematik (wajib sebagai adegan pertama; juga untuk penutup)
```json
{ "id":"sampul","title":"Sampul","recipe":"cover","art":"ridge",
  "kicker":"Konferensi Kopi Nusantara 2026",
  "headline":"Perjalanan Secangkir **Kopi**",
  "subtitle":"Dari kebun di lereng gunung sampai ke cangkir di meja Anda.",
  "presenter":"Nama Presenter", "date":"26 November 2026",
  "align":"left" }
```
Semua elemen tampil sendiri dalam satu beat, berurutan: seni latar naik → kicker → judul (kata demi kata) → subjudul → presenter/tanggal. Tidak perlu klik.
- `art`: `ridge` (lapisan pegunungan berkabut + matahari bergaris), `orbit` (orbit elips dengan titik bergerak + inti bercahaya), `wave` (pita garis gelombang), `bubbles` (tiga bola bercahaya: besar, sedang, kecil, seperti motif logo lingkaran; posisi `orbsX`/`orbsY`), `network` (globe jaringan titik dan garis yang berputar; posisi `netX`), `none`. Default `wave`.
- `logo`: path gambar logo (taruh di sebelah deck.json), tampil di kanan atas sampul. `logoChip:true` memberi pelat putih agar logo berwarna gelap tetap terbaca di latar gelap. `logoHeight` (px, default 64), `logoAlt`.
- `image`: path foto untuk dijadikan latar (menggantikan `art`), dengan bayangan gelap di sisi kiri. Opsional `position`.
- `align`: `left` (default, judul kiri dan seni di kanan) atau `center` (cocok untuk penutup).
- Penyesuaian seni: `sunX`, `sunY`, `sunR` (ridge), `orbitX` (orbit).
- `size`: timpa ukuran judul. Default otomatis: ≤14 huruf 180px, ≤22 → 150, ≤32 → 124, ≤48 → 100.
- Penutup: `{ "recipe":"cover","align":"center","art":"<sama dengan pembuka>","headline":"Terima kasih","subtitle":"…","enter":"portal-out" }`.

### `boring` — template kantor putih (OPSIONAL, hanya jika user memintanya; jangan jadi adegan pertama)
```json
{ "id":"pembuka","title":"Pembuka","recipe":"boring","enter":"fade",
  "headline":"Laporan Kuartal III", "subtitle":"Ringkasan",
  "agendaTitle":"Agenda", "bullets":["Latar belakang","Pencapaian","Tantangan"],
  "select": true, "tilt": true }
```
Beat: judul → agenda (jika ada `bullets`) → kotak seleksi biru ala PowerPoint muncul, lalu slide perlahan miring 1°. Arial, putih, tanpa grain. Adegan berikutnya sebaiknya `enter: "tear"`, `"slam"`, atau `"portal-in"` agar ilusinya pecah. Letakkan setelah `cover`, misalnya sebagai "begini slide kita biasanya".

### `statement` — kalimat raksasa, kata demi kata
```json
{ "recipe":"statement","bg":"aurora","align":"left",
  "mode":"replace",                 // "replace": baris berganti | "stack": baris menumpuk, baris lama meredup
  "font":"display",                 // display | serif | text  (bisa per baris)
  "lines":[ "Lalu ia **punya tangan**.",
            { "text":"Ekonomi tani berlipat tiap seribu tahun.\nKita, tiap dua puluh.", "size":64, "font":"text", "sub":"Sumber: …" } ] }
```
Satu baris = satu beat. Ukuran huruf otomatis menurut panjang teks (≤12 karakter 160px … >140 karakter 48px); timpa dengan `size`. `align:"center"` cocok untuk penutup.

### `counter` — angka yang menghitung
```json
{ "recipe":"counter","bg":"dust","kicker":"Hasil 2025",
  "items":[ { "value":1240, "label":"pelanggan baru", "sub":"naik dari 830 tahun lalu" },
            { "value":38.5, "decimals":1, "suffix":"%", "label":"lebih cepat dari **target**" },
            { "value":3.5e52, "label":"kombinasi", "prefix":"≈ " } ] }
```
Satu item = satu beat. `"style":"odometer"` membuat digit berputar seperti meteran (lihat effects.md). `"group": false` mematikan pemisah ribuan, untuk tahun atau kode (2026, bukan 2.026). Opsi: `from` (default 0), `duration` (detik, default 2.4), `prefix`, `suffix`, `decimals`, `size`. Nilai ≥ 10¹² otomatis ditulis "3,5 × 10⁵²". `align:"center"` tersedia.

### `chart` — grafik yang tumbuh, lalu jujur
```json
{ "recipe":"chart","bg":"grid","warp":0.3,"type":"bar",          // "bar" | "line"
  "heading":"Pertumbuhan terlihat biasa saja…",
  "prefix":"Rp ", "suffix":" jt",
  "points":[ {"label":"Jan","value":12}, {"label":"Feb","value":14} ],
  "highlight":"max",                                            // "max" | indeks | (hapus)
  "note":"Februari tertinggi.",
  "twist":{ "label":"Mar","value":140, "heading":"…sampai satu bulan mengubah skalanya.", "caption":"Maret: 10× Februari." } }
```
Beat: sumbu dan judul → batang tumbuh berurutan → sorotan + `note` (jika `highlight`/`note`) → `twist`: sumbu Y membesar sehingga batang lama mengecil, lalu titik baru muncul. Gunakan twist hanya jika datanya **memang** punya lonjakan. Maksimal sekitar 12 titik. Angka sumbu diringkas otomatis (rb, jt, M).

### `timeline` — kamera bergeser sepanjang garis waktu
```json
{ "recipe":"timeline","bg":"stars","warp":0.02,"heading":"Bagaimana kita sampai di sini","gap":760,
  "events":[ {"date":"2019","label":"Ide di atas serbet","text":"Tiga orang, satu meja."},
             {"date":"2025","label":"**Hari ini**"} ] }
```
Satu peristiwa = satu beat. Label maksimal sekitar 5 kata, teks maksimal sekitar 12 kata.

### `list` — kartu yang masuk satu per satu
```json
{ "recipe":"list","bg":"dust","heading":"Tiga prinsip","columns":3,
  "items":[ {"title":"Satu ide per layar","text":"Sisanya ke catatan.","tag":"01"}, "Atau cukup string" ] }
```
Satu kartu = satu beat; kartu aktif bercahaya aksen. Maksimal 6 kartu. Kolom otomatis: 1–3 item → sebaris, 4 → 2×2, 5–6 → 3 kolom.

### `scale` — perbandingan ukuran dengan zoom-out
```json
{ "recipe":"scale","bg":"stars","warp":0.008,"by":"radius","unit":" km",
  "items":[ {"label":"Bumi","value":6371}, {"label":"Matahari","value":696340,"note":"109× jari-jari Bumi"} ] }
```
Urutkan dari kecil ke besar. `by:"area"` (default): nilai dianggap luas, sehingga jari-jari = √nilai. `by:"radius"`: nilai dianggap jari-jari. Teks kiri menampilkan label, nilai, faktor "× N" terhadap item sebelumnya, dan catatan.

### `quote` — kutipan serif
```json
{ "recipe":"quote","bg":"aurora","palette":"ember","text":"…","author":"Nama","role":"Jabatan / sumber" }
```
Beat: kutipan → penulis. **Jangan** mengatribusikan kutipan ke tokoh nyata kecuali ada di sumber.

### `image` — foto layar penuh, Ken Burns
```json
{ "recipe":"image","src":"media/s04_kebun.jpg","caption":"Di atas **1.000 mdpl**.","credit":"Foto: …",
  "position":"50% 30%", "captionWithImage":false, "kenburns":true }
```
Beat: foto muncul dari blur → keterangan (atau keduanya bersamaan bila `captionWithImage:true`). `src` boleh path relatif, URL, atau data URI.

### `particles` — partikel membentuk teks
```json
{ "recipe":"particles","texts":["2025","2027"],"captions":["Tahun kita belajar.","Tahun kita **melompat**."],
  "count":2400, "size":440, "weight":800, "font":"display" }
```
Teks pendek: angka, tahun, atau 1–2 kata (maksimal sekitar 8 karakter per baris). Setiap beat, partikel berubah wujud ke teks berikutnya. Latar default `aurora`.

### `compare` — dua kolom
```json
{ "recipe":"compare","palette":"paper","bg":"paper","heading":"Slide biasa vs adegan",
  "left":{"tag":"Sebelum","title":"Slide","points":["…","…"]},
  "right":{"tag":"Sesudah","title":"Adegan","points":["…"],"color":"#f27a3a"},
  "verdict":"Isi sama. **Pengalaman** berbeda." }
```
Beat: kiri → kanan → kesimpulan. Maksimal 5 poin per sisi, masing-masing sekitar 6 kata.

### `custom` — HTML bebas dengan sistem beat
```json
{ "recipe":"custom","beats":2,
  "html":"<div class='col'><div class='display words' data-b='0' style='font-size:120px'>Halo</div><div class='text' data-b='1' style='font-size:40px'>dunia</div></div>" }
```
Atribut beat: `data-b="n"` (muncul di beat n), `data-u="n"` (hilang setelah beat n), `data-d="n"` (meredup setelah beat n). Teks di dalam `html` tidak bisa diedit di mode edit, karena tidak ada field data yang dirujuk; untuk teks yang perlu sering diubah user, pakai resep bawaan atau resep kustom dengan `data-k`. Kelas siap pakai: `col`, `center`, `stack`, `flow`, `display`, `serif`, `text`, `mono`, `kicker`, `heading`, `words` (animasi per kata, isi teks polos), `sub` (muncul sedikit terlambat), `acc`. Untuk logika atau animasi canvas, pakai resep kustom (`custom-scenes.md`).

---

## 4. Transisi (`enter`)
| Nama | Rasanya | Pakai untuk |
|---|---|---|
| `fade` | netral, lembut | default, adegan tenang |
| `tear` | layar sobek bergerigi dari tengah | memecah ilusi (setelah `boring`), kejutan |
| `slam` | adegan baru menghantam, layar bergetar | angka besar, pernyataan keras |
| `wash` | sapuan warna aksen kiri→kanan | ganti bab |
| `line` | garis tipis membelah lalu membuka | awal kronologi, data |
| `portal-in` | lingkaran membuka dari tengah | masuk lebih dalam, fokus |
| `portal-out` | adegan lama menyusut jadi titik | kembali, penutup |
| `daybreak` | kilat cahaya putih hangat | pencerahan, skala besar, masa depan |
| `fold` | halaman lama berputar seperti dibalik | perbandingan, "halaman baru" |
| `flaps` | tirai venesia | daftar, langkah |
| `cut` | potong langsung | ketegasan, ritme cepat |

| `shatter` | layar retak bercahaya lalu pecah jadi pecahan kaca 3D | membongkar mitos, kejutan besar |
| `burn` | adegan lama terbakar dengan tepi bara | transformasi, api/panas, "yang lama habis" |
| `glitch` | RGB split + irisan melompat + garis pindai | teknologi, disrupsi, masalah |
| `warp` | lompatan hiperspasi | masa depan, kecepatan, bab baru |
| `liquid` | meleleh seperti tinta di air | mimpi, ide, transisi emosional |
| `cube` | kubus 3D berputar | ganti topik/perspektif |
| `filmburn` | bocoran cahaya film sampai putih | flashback, nostalgia |
| `melt` | layar meleleh per kolom | runtuhnya cara lama |
| `ripple` | gelombang tetesan air dari tengah | dampak yang menyebar |
| `gridflip` | 24 ubin membalik bergelombang | banyak bagian, transformasi bertahap |
| `doorway` | dua pintu terbuka ke arah penonton | babak baru, peluang |
| `blocks` | larut kotak-kotak digital | data, teknologi |
| `dots` | tirai polkadot | ringan, kreatif |
| `clock` | sapuan jarum jam | waktu, tenggat |
| `orbs` | tiga lingkaran (motif logo) membuka adegan | bab brand, edukasi |
| `iris` | iris film klasik dengan cincin | jeda dramatis |
| `blinds` | tirai horizontal 3D | korporat, langkah |
| `swap` | tukar kartu 3D | perbandingan |
| `zoomblur` | tembus zoom blur | fokus ke detail |
| `wind` | tertiup angin per irisan | perubahan cepat |
| `split` | terbelah atas-bawah + garis cahaya | peluncuran, penutup |
| `hexagon` | sarang lebah bercahaya | teknologi, data |
| `diagonal` | sapuan diagonal bercahaya | rapi, korporat |
| `tvoff` | TV tabung dimatikan | retro, humor |
| `slide` | dorong ke samping + motion blur | kronologi, ritme cepat |

Mulai dari `shatter` ke bawah adalah transisi sinematik. Yang paling "besar" (perlu dipakai hemat): shatter, burn, glitch, warp, liquid, filmburn, melt, ripple, gridflip, doorway, wind, tvoff, zoomblur. Detail, efek teks (`textfx`), efek adegan (`fx`), dan odometer ada di **`references/effects.md`**.
Mundur (←) selalu memakai fade cepat. Pengguna dengan *reduced motion* otomatis mendapat fade.

## 5. Latar (`bg`)
`aurora` (gumpalan cahaya bergerak, emosional) · `stars` (bintang melaju, `warp` mengatur kecepatan) · `dust` (debu melayang, default tenang) · `grid` (lantai grid perspektif, teknologi/data) · `paper` (tekstur kertas statis, untuk palet terang) · `mesh` (gradasi mesh lembut bergerak, korporat/brand) · `dotgrid` (kisi titik dengan gelombang cahaya, teknologi) · `waves` (lapisan gelombang di bawah, tenang) · `solid` / `none` (warna polos).

## 6. Palet & font
| Palet | bg | ink | accent | suasana |
|---|---|---|---|---|
| `nocturne` | #0d0f13 | #f4efe3 | #f27a3a | default; malam, krem, oranye |
| `paper` | #f4efe3 | #151412 | #292ba3 | kertas, ultramarine; refleksi |
| `ultra` | #0b2346 | #ffffff | #ffc312 | biru tua korporat yang berani |
| `ember` | #15110a | #fff3e2 | #ff8a3d | hangat, kutipan, manusiawi |
| `forest` | #0d1f17 | #eaf5ee | #7cf0b5 | alam, keberlanjutan |
| `wine` | #2a0a17 | #fff0f3 | #ff5d7a | dramatis, emosional |
| `mono` | #0a0a0a | #ffffff | #ffffff | minimal hitam-putih |
| `blank` | #ffffff | #000000 | #2b5cff | putih polos |
| `cendekia` | #04131f | #eaf6fd | #60bbe8 (accent2 #2182b5) | brand Cendekia, gelap: navy, biru, biru langit |
| `cendekia-deep` | #0b3a52 | #ffffff | #60bbe8 (accent2 #9fdcff) | brand Cendekia, biru tua kaya untuk adegan kontras |
| `cendekia-light` | #f5f9fc | #12445e | #2182b5 (accent2 #60bbe8) | brand Cendekia, terang untuk perbandingan dan tabel |

**Palet brand lain:** pilih palet terdekat lalu timpa dengan warna logo, misalnya `"theme":{"palette":"cendekia","colors":{"accent":"#…","accent2":"#…"}}`. Ambil warnanya langsung dari file logo (sampling piksel), jangan ditebak. Semua efek cahaya ikut berubah warna (lihat effects.md).

Warna merek: `"theme":{"palette":"nocturne","colors":{"accent":"#E30613"}}`. Kunci yang bisa ditimpa: `bg`, `ink`, `dim`, `accent`, `accent2`.
Font default: display **Unbounded** (300/800), teks **Geist**, mono **Geist Mono**, serif **Newsreader** miring. Font bisa ditimpa lewat `theme.fonts` (string CSS font-family).

## 7. Kanvas & tata letak
Kanvas 1920×1080 px. Margin aman 120 px kiri/kanan. Area judul `heading` di y≈130. Konten utama di y 300–900. Catatan grafik di y≈950. HUD di kanan bawah. Ukuran huruf minimal yang masih terbaca dari belakang ruangan: 28 px.
