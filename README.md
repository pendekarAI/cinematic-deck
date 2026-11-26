# Cinematic Deck by Megabagus

**Ubah slide apa pun menjadi presentasi sinematik, dalam satu file HTML.**

Kirim PPTX, PDF, outline, catatan rapat, atau cukup topiknya. Claude membaca isinya, menemukan ceritanya, lalu menyutradarai setiap slide menjadi *adegan*: sampul dengan seni latar bergerak, angka yang menghitung, grafik yang tumbuh lalu "jujur" berubah skala, partikel yang membentuk teks, dan transisi pecah kaca, terbakar, atau hiperspasi. Hasilnya satu file `.html` yang bisa dibuka di browser mana pun. *Gratis untuk pemakaian non-komersial; pemakaian komersial perlu izin ([Lisensi](#lisensi)).* Tidak perlu PowerPoint, tidak perlu internet (kecuali untuk font), dan tulisannya bisa diedit langsung di slide.

> [!IMPORTANT]
> **Dibuat untuk Claude.** Claude Opus dan Sonnet bisa dipakai. Untuk hasil terbaik, set effort ke **high** (di Claude Code, ketik `/effort high`).

<table>
<tr>
<td width="33%"><img src="docs/galeri/sampul-ridge.jpg" width="100%" alt="Sampul ridge"><br><sub><b>Sampul</b> · ridge</sub></td>
<td width="33%"><img src="docs/galeri/sampul-orbit.jpg" width="100%" alt="Sampul orbit"><br><sub><b>Sampul</b> · orbit</sub></td>
<td width="33%"><img src="docs/galeri/sampul-wave.jpg" width="100%" alt="Sampul wave"><br><sub><b>Sampul</b> · wave</sub></td>
</tr>
<tr>
<td width="33%"><img src="docs/galeri/transisi-shatter.jpg" width="100%" alt="Transisi shatter"><br><sub><b>Transisi</b> · shatter (pecah kaca)</sub></td>
<td width="33%"><img src="docs/galeri/transisi-burn.jpg" width="100%" alt="Transisi burn"><br><sub><b>Transisi</b> · burn (terbakar)</sub></td>
<td width="33%"><img src="docs/galeri/transisi-warp.jpg" width="100%" alt="Transisi warp"><br><sub><b>Transisi</b> · warp (hiperspasi)</sub></td>
</tr>
<tr>
<td width="33%"><img src="docs/galeri/adegan-kebun.jpg" width="100%" alt="Adegan kebun"><br><sub><b>Adegan khusus</b> · zona ketinggian</sub></td>
<td width="33%"><img src="docs/galeri/adegan-sangrai.jpg" width="100%" alt="Adegan sangrai"><br><sub><b>Adegan khusus</b> · bar sangrai</sub></td>
<td width="33%"><img src="docs/galeri/adegan-partikel.jpg" width="100%" alt="Adegan partikel"><br><sub><b>Partikel</b> · membentuk teks</sub></td>
</tr>
<tr>
<td width="33%"><img src="docs/galeri/adegan-kartu.jpg" width="100%" alt="Adegan kartu"><br><sub><b>Daftar</b> · kartu per klik</sub></td>
<td width="33%"><img src="docs/galeri/transisi-cube.jpg" width="100%" alt="Transisi cube"><br><sub><b>Transisi</b> · cube 3D</sub></td>
<td width="33%"><img src="docs/galeri/transisi-liquid.jpg" width="100%" alt="Transisi liquid"><br><sub><b>Transisi</b> · liquid (meleleh)</sub></td>
</tr>
<tr>
<td width="33%"><img src="docs/galeri/teks-flap.jpg" width="100%" alt="Teks flap"><br><sub><b>Teks</b> · flap (papan bandara)</sub></td>
<td width="33%"><img src="docs/galeri/efek-flare.jpg" width="100%" alt="Kilau lensa anamorfik"><br><sub><b>Efek</b> · kilau lensa anamorfik</sub></td>
<td width="33%"><img src="docs/galeri/transisi-filmburn.jpg" width="100%" alt="Transisi filmburn"><br><sub><b>Transisi</b> · filmburn (film terbakar)</sub></td>
</tr>
<tr>
<td width="33%"><img src="docs/galeri/transisi-doorway.jpg" width="100%" alt="Transisi doorway"><br><sub><b>Transisi</b> · doorway (pintu terbuka)</sub></td>
<td width="33%"><img src="docs/galeri/transisi-melt.jpg" width="100%" alt="Transisi melt"><br><sub><b>Transisi</b> · melt (kolom meleleh)</sub></td>
<td width="33%"><img src="docs/galeri/transisi-dots.jpg" width="100%" alt="Transisi dots"><br><sub><b>Transisi</b> · dots (tirai polkadot)</sub></td>
</tr>
<tr>
<td width="33%"><img src="docs/galeri/biru-sampul.jpg" width="100%" alt="Sampul bubbles palet cendekia"><br><sub><b>Palet brand biru</b> · sampul bubbles</sub></td>
<td width="33%"><img src="docs/galeri/biru-hexagon.jpg" width="100%" alt="Transisi hexagon"><br><sub><b>Transisi</b> · hexagon (sarang lebah)</sub></td>
<td width="33%"><img src="docs/galeri/biru-burn.jpg" width="100%" alt="Burn biru"><br><sub><b>Burn</b> · ikut warna palet</sub></td>
</tr>
<tr>
<td width="33%"><img src="docs/galeri/biru-orbs.jpg" width="100%" alt="Transisi orbs"><br><sub><b>Transisi</b> · orbs (motif logo)</sub></td>
<td width="33%"><img src="docs/galeri/biru-kartu.jpg" width="100%" alt="Kartu dengan jaringan"><br><sub><b>Efek</b> · network (plexus)</sub></td>
<td width="33%"><img src="docs/galeri/biru-grafik.jpg" width="100%" alt="Grafik dengan HUD"><br><sub><b>Efek</b> · HUD + latar gelombang</sub></td>
</tr>
<tr>
<td width="33%"><img src="docs/galeri/cerita-menara.jpg" width="100%" alt="Adegan tower"><br><sub><b>Adegan cerita</b> · tower (grafik menembus slide)</sub></td>
<td width="33%"><img src="docs/galeri/cerita-jangkar.jpg" width="100%" alt="Adegan anchor"><br><sub><b>Adegan cerita</b> · anchor (laut naik)</sub></td>
<td width="33%"><img src="docs/galeri/cerita-putaran.jpg" width="100%" alt="Adegan loop"><br><sub><b>Adegan cerita</b> · loop (roda umpan balik)</sub></td>
</tr>
<tr>
<td width="33%"><img src="docs/galeri/cerita-domino.jpg" width="100%" alt="Adegan dominoes"><br><sub><b>Adegan cerita</b> · dominoes (1,5× tiap langkah)</sub></td>
<td width="33%"><img src="docs/galeri/cerita-kalender.jpg" width="100%" alt="Adegan calendar"><br><sub><b>Adegan cerita</b> · calendar (hari selebar isinya)</sub></td>
<td width="33%"><img src="docs/galeri/cerita-lentera.jpg" width="100%" alt="Adegan lamp"><br><sub><b>Adegan cerita</b> · lamp (matahari terbit)</sub></td>
</tr>
<tr>
<td width="33%"><img src="docs/galeri/cerita-bidik.jpg" width="100%" alt="Adegan aim"><br><sub><b>Adegan cerita</b> · aim (meleset 1°)</sub></td>
<td width="33%"><img src="docs/galeri/cerita-dua-arah.jpg" width="100%" alt="Adegan divide"><br><sub><b>Adegan cerita</b> · divide (garis bisa diseret)</sub></td>
<td width="33%"><img src="docs/galeri/cerita-kurva.jpg" width="100%" alt="Adegan curve"><br><sub><b>Adegan cerita</b> · curve ("Anda di sini")</sub></td>
</tr>
</table>

**Efek yang tersedia:**
Total lebih dari 100 efek:
- **11 adegan cerita** (metafora yang bergerak per klik): `tower` grafik yang menembus atap slide, `anchor` perahu berjangkar saat laut naik, `loop` roda umpan balik, `swarm` satu agen menjadi ribuan + penghitung waktu nyata, `dominoes` domino 1,5× tiap langkah, `calendar` hari selebar isinya, `lamp` lentera lalu matahari terbit, `selectall` salinan berlipat lalu "Pilih Semua", `aim` meleset satu derajat pada sumbu logaritmik, `divide` dua dunia dengan garis yang bisa diseret, `curve` kurva eksponensial "Anda di sini".
- **6 tampilan film (`post`):** film, dream, crisp, noir, neon, dawn. Isinya bloom, halation, aberasi kromatik, kurva tone, dan grading warna per adegan.
- **36 transisi.**
  - *Sinematik:* shatter, burn, filmburn, glitch, warp, liquid, melt, ripple, gridflip, doorway, cube, blocks, dots, clock, orbs, iris, blinds, swap, zoomblur, wind, split, hexagon, diagonal, tvoff, slide.
  - *Klasik:* fade, tear, slam, wash, line, portal-in, portal-out, daybreak, fold, flaps, cut.
- **14 efek teks:** shine, scramble, type, glitch, marker, flap, blur, neon, wave, gradient, reveal, outline, pop, underline.
- **16 efek adegan:** light leak, god rays, kilau lensa anamorfik, letterbox sinemaskop, hujan/salju/bara, push, rack focus, tilt 3D, marquee raksasa, confetti, gelembung, jaringan plexus, hujan kode, kilau bintang, cincin sonar, bingkai HUD.
- **8 latar:** aurora, stars, dust, grid, paper, mesh, dotgrid, waves.
- **5 seni sampul:** ridge, orbit, wave, bubbles, network.
- **Lainnya:** odometer, lampu sorot, logo di sampul.

Semua efek cahaya mengikuti warna palet. Palet `cendekia`, `cendekia-deep`, dan `cendekia-light` membuat seluruh deck berwarna brand biru; contohnya ada di [`examples/tema-biru-brand`](examples/tema-biru-brand). Kesebelas adegan cerita dipakai bersama di [`examples/kisah-eksponensial`](examples/kisah-eksponensial). Katalog lengkap: [effects.md](plugin/skills/cinematic-deck-by-megabagus/references/effects.md).

## Cara kerjanya

1. **Install skill-nya** (sekali saja, lihat di bawah).
2. **Minta ke Claude dalam satu kalimat**, lampirkan file Anda jika ada:

```text
Ubah presentasi-penjualan.pptx ini jadi presentasi sinematik yang spektakuler.
```

> Buatkan deck sinematik 12 adegan tentang laporan tahunan 2025 divisi keuangan, palet biru korporat.

> Turn my slides into a stunning cinematic presentation.

3. **Claude menyutradarai.** Claude mengambil isi sumber (termasuk data grafik asli dan catatan pembicara dari PPTX), menulis ulang menjadi satu ide per layar, memilih jenis adegan dan efek yang cocok, membangun file HTML, lalu memeriksa sendiri hasilnya: tidak ada teks yang keluar layar, tidak ada error, dan efeknya terlihat.

Prinsip yang dipegang skill ini:
- **Detik pertama sudah sinematik.** Slide pertama selalu sampul bergerak, tidak pernah template putih.
- **Satu ide per layar, satu langkah per klik.** Detail pindah ke catatan pembicara.
- **Data diperlihatkan terjadi.** Angka menghitung, grafik tumbuh, ukuran dibandingkan lewat zoom.
- **Efek besar dipakai hemat**, kira-kira 1 dari 3 adegan, di titik penting cerita, supaya tetap terasa fantastis.
- **Jujur pada data.** Angka di layar harus berasal dari sumber.

## Install

**Sebagai plugin Claude Code (disarankan).** Di terminal:

```sh
claude plugin marketplace add pendekarAI/cinematic-deck
claude plugin install cinematic-deck-by-megabagus@megabagus-cinematic-deck
```

Setelah itu skill bisa dipakai dari folder mana pun. Panggil langsung dengan `/cinematic-deck-by-megabagus:cinematic-deck-by-megabagus`, atau cukup minta "buat presentasi sinematik". Untuk memperbarui ke versi terbaru:

```sh
claude plugin marketplace update megabagus-cinematic-deck
```

**Manual.** Salin folder [`plugin/skills/cinematic-deck-by-megabagus`](plugin/skills/cinematic-deck-by-megabagus) ke `~/.claude/skills/`.

**Kebutuhan:** Python 3 (hanya pustaka standar) untuk skrip build dan ekstraksi PPTX, plus browser modern (Chrome, Edge, Firefox, atau Safari) untuk menampilkan deck.

## Mengendalikan presentasi

| Tombol | Fungsi |
|---|---|
| → / spasi / klik | lanjut |
| ← | kembali |
| F | layar penuh |
| N / P | catatan pembicara / catatan di jendela kedua |
| O | semua adegan |
| A | putar otomatis |
| M | suara whoosh nyala/mati |
| . | layar hitam |
| L | lampu sorot mengikuti mouse |
| **E** | **mode edit**: klik tulisan, ketik, Ctrl+B untuk warna aksen; tekan E lagi untuk menyimpan file baru |
| ? | bantuan |

## Isi repo

| Path | Isi |
|---|---|
| [`plugin/skills/cinematic-deck-by-megabagus/SKILL.md`](plugin/skills/cinematic-deck-by-megabagus/SKILL.md) | Instruksi utama untuk Claude: alur kerja, prinsip, pemetaan isi → adegan |
| [`…/assets/engine.html`](plugin/skills/cinematic-deck-by-megabagus/assets/engine.html) | Mesin presentasi satu file. Buka langsung di browser untuk demo semua efek |
| [`…/references/recipes.md`](plugin/skills/cinematic-deck-by-megabagus/references/recipes.md) | Skema 24 jenis adegan (termasuk 11 adegan cerita), `post`, transisi, latar, palet |
| [`…/references/effects.md`](plugin/skills/cinematic-deck-by-megabagus/references/effects.md) | Katalog efek fantastis dan sumber risetnya |
| [`…/references/storytelling.md`](plugin/skills/cinematic-deck-by-megabagus/references/storytelling.md) | Cara menulis ulang slide membosankan menjadi adegan |
| [`…/references/custom-scenes.md`](plugin/skills/cinematic-deck-by-megabagus/references/custom-scenes.md) | Membuat adegan khusus (`Cinema.recipe`) |
| [`…/scripts/extract_pptx.py`](plugin/skills/cinematic-deck-by-megabagus/scripts/extract_pptx.py) | PPTX → outline JSON + gambar (termasuk data chart & catatan) |
| [`…/scripts/build_deck.py`](plugin/skills/cinematic-deck-by-megabagus/scripts/build_deck.py) | deck.json → HTML, dengan validasi |
| [`examples/kisah-eksponensial`](examples/kisah-eksponensial) | 13 adegan yang memakai kesebelas adegan cerita + tampilan film. Buka [`kisah-eksponensial.html`](examples/kisah-eksponensial/kisah-eksponensial.html) |
| [`examples/tema-biru-brand`](examples/tema-biru-brand) | Contoh palet brand biru (cendekia) dengan semua efek paket 3. Buka [`tema-biru-brand.html`](examples/tema-biru-brand/tema-biru-brand.html) |
| [`examples/perjalanan-kopi`](examples/perjalanan-kopi) | Contoh nyata: PPTX 5 slide → 10 adegan, dengan 3 adegan khusus. Buka [`perjalanan-kopi-sinematik.html`](examples/perjalanan-kopi/perjalanan-kopi-sinematik.html) |

Membangun ulang contoh:

```sh
python plugin/skills/cinematic-deck-by-megabagus/scripts/build_deck.py examples/perjalanan-kopi/deck.json -o examples/perjalanan-kopi/perjalanan-kopi-sinematik.html --recipes examples/perjalanan-kopi/custom.js
```

## Lisensi

> [!WARNING]
> **Tidak boleh dipakai untuk kepentingan komersial tanpa izin tertulis dari pemilik.** Larangan ini berlaku untuk skill, kode, panduan, **dan deck yang dibuat dengan skill ini**.

**Boleh, gratis:** pemakaian pribadi, belajar, riset, hobi, pendidikan non-berbayar, lembaga nirlaba, dan instansi pemerintah. Kredit dan file lisensi wajib ikut disertakan.

**Perlu izin:**
- deck untuk klien atau pekerjaan berbayar,
- presentasi penjualan, pitching, atau promosi perusahaan,
- pelatihan atau kursus berbayar,
- menjual deck atau template,
- memasukkan skill atau kodenya ke produk atau layanan berbayar.

**Minta izin komersial:** buka [issue berjudul "Izin komersial"](https://github.com/pendekarAI/cinematic-deck/issues/new?title=Izin%20komersial), atau hubungi lewat [megabagus.id](https://megabagus.id).

**Lisensi per bagian:**
- **Kode** (`engine.html`, `scripts/`, `custom.js`, manifest plugin, dan engine yang tertanam di setiap deck): [PolyForm Noncommercial 1.0.0](LICENSES/PolyForm-Noncommercial-1.0.0.txt).
- **Panduan, prompt, dan gambar galeri** (semua file `.md`, `docs/galeri/`): [CC BY-NC 4.0](LICENSES/CC-BY-NC-4.0.txt).
- **Isi milik Anda** di dalam deck (teks, data, gambar) tetap milik Anda.
- **Font** dimuat dari Google Fonts (Unbounded, Geist, Geist Mono, Newsreader), berlisensi [SIL OFL 1.1](LICENSES/OFL-1.1.txt).

Detail ada di [LICENSE](LICENSE). Teknik efek dipelajari dari sumber terbuka yang dicantumkan di [effects.md](plugin/skills/cinematic-deck-by-megabagus/references/effects.md#7-sumber-riset), lalu ditulis ulang.

Dibuat oleh [megabagus](https://github.com/pendekarAI).
