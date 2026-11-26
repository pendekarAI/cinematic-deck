# Efek fantastis — katalog, kapan dipakai, dan sumbernya

Semua efek di bawah sudah ada di `assets/engine.html` dan dipanggil dari `deck.json`. Tidak ada library eksternal. Tekniknya dipelajari dari sumber-sumber di bagian akhir, lalu ditulis ulang khusus untuk deck ini.

**Aturan emas:** efek besar terasa fantastis karena **jarang**. Pakai transisi "besar" (`shatter`, `burn`, `glitch`, `warp`, `liquid`, `filmburn`, `melt`, `ripple`, `gridflip`, `doorway`) hanya di titik belok cerita, kira-kira 1 dari 3 adegan. Jangan pakai efek besar yang sama dua kali berturut-turut. Validator akan memberi peringatan.

## Daftar isi
1. Transisi besar (`enter`)
2. Efek teks (`textfx`)
3. Efek adegan (`fx`)
3b. Adegan cerita & tampilan film (paket 4)
4. Penghitung odometer
5. Resep pemakaian per suasana
6. Memeriksa efek (mode freeze)
7. Sumber riset

---

## 1. Transisi besar (`enter`)
| Nama | Yang terlihat | Cocok untuk | Durasi |
|---|---|---|---|
| `shatter` | Retakan bercahaya muncul, lalu layar pecah menjadi ~24 pecahan kaca yang berputar dan jatuh ke arah penonton | "Ilusi pecah", membongkar mitos, setelah pertanyaan provokatif | 1,7 dtk |
| `burn` | Adegan lama terbakar dari titik-titik acak dengan tepi bara menyala | Transformasi, "yang lama habis", api/panas/sangrai, perubahan besar | 1,9 dtk |
| `glitch` | Pemisahan RGB, irisan horizontal melompat-lompat, garis pindai | Teknologi, data, gangguan/disrupsi, "sesuatu yang salah" | 0,9 dtk |
| `warp` | Lompatan hiperspasi: garis bintang memanjang dari tengah, kilat putih | Masa depan, kecepatan, lompatan skala, masuk ke bab baru | 1,6 dtk |
| `liquid` | Adegan meleleh seperti tinta di air, lalu adegan baru mengendap jernih | Mimpi, ide, kreativitas, transisi emosional yang lembut | 1,7 dtk |
| `cube` | Kubus 3D berputar ke sisi berikutnya | Ganti topik atau perspektif ("sisi lain dari…") | 1,25 dtk |
| `filmburn` | Bocoran cahaya film oranye-putih menyapu layar sampai *overexposed*, lalu adegan baru muncul | Kenangan, "flashback", nostalgia, momen emosional | 1,75 dtk |
| `melt` | Layar meleleh turun dalam kolom-kolom tidak rata (gaya layar Doom) | Runtuhnya cara lama, krisis, "game over" | 1,6 dtk |
| `ripple` | Tetesan air: gelombang melingkar mendistorsi layar, adegan baru melebar dari tengah | Dampak menyebar, efek domino, ide yang menular | 1,65 dtk |
| `gridflip` | Layar terbelah jadi 24 ubin yang membalik satu per satu secara diagonal | Banyak bagian/tim/fitur, transformasi bertahap | 1,5 dtk |
| `doorway` | Adegan terbelah jadi dua pintu yang terbuka ke arah penonton, cahaya dari celahnya | Membuka peluang, babak baru, "selamat datang di…" | 1,55 dtk |
| `blocks` | Kotak-kotak acak (dengan piksel warna aksen) melarutkan adegan lama | Data, digital, piksel, teknologi | 1,35 dtk |
| `dots` | Tirai polkadot: lingkaran tumbuh dari tengah sampai menutup layar | Ringan, kreatif, pop, anak muda | 1,35 dtk |
| `clock` | Sapuan jarum jam dengan jarum cahaya | Waktu, tenggat, linimasa, "satu tahun kemudian" | 1,45 dtk |
| `orbs` | Tiga lingkaran beda ukuran (motif logo) tumbuh dan membuka adegan baru, dengan cincin bercahaya | Pembuka bab untuk brand berlogo lingkaran, edukasi, komunitas | 1,55 dtk |
| `iris` | Iris film klasik: adegan menutup jadi titik di layar hitam dengan cincin cahaya, lalu membuka lagi | Jeda dramatis, "sementara itu…", pergantian babak | 1,55 dtk |
| `blinds` | Tirai horizontal 3D, bilah demi bilah berputar dari atas ke bawah | Laporan, langkah berurutan, korporat | 1,35 dtk |
| `swap` | Dua kartu bertukar tempat dalam ruang 3D | Membandingkan, "di sisi lain", sebelum/sesudah | 1,35 dtk |
| `zoomblur` | Tembus zoom dengan jejak blur radial | Fokus ke detail, "masuk lebih dalam" | 1,35 dtk |
| `wind` | Adegan tertiup angin: 30 irisan horizontal terbang ke kiri dengan motion blur | Perubahan cepat, "tinggalkan yang lama" | 1,45 dtk |
| `split` | Layar terbelah atas-bawah dengan garis cahaya, adegan baru maju dari belakang | Pembukaan besar, peluncuran, penutup | 1,4 dtk |
| `hexagon` | Sarang lebah heksagon bercahaya menyebar dari tengah | Teknologi, data, jaringan, sains | 1,45 dtk |
| `diagonal` | Sapuan diagonal dengan tepi cahaya | Transisi rapi korporat, dinamis tapi tenang | 1,3 dtk |
| `tvoff` | Layar TV tabung dimatikan (jadi garis lalu titik), adegan baru menyala | Retro, "matikan cara lama", humor | 1,35 dtk |
| `slide` | Adegan baru mendorong yang lama ke samping (paralaks + motion blur) | Kronologi, langkah berikutnya, ritme cepat | 1,1 dtk |

Transisi klasik tetap tersedia: `fade`, `tear`, `slam`, `wash`, `line`, `portal-in`, `portal-out`, `daybreak`, `fold`, `flaps`, `cut` (lihat recipes.md §4).
Warna bara `burn` bisa diganti per adegan: `"colors":{"burnColor":"#7cf0b5"}`.

## 2. Efek teks (`textfx`)
Dipasang per adegan dengan `"textfx": "<nama>"`. Efek berlaku pada teks utama adegan: judul, kalimat statement, keterangan. Untuk `statement`, efek juga bisa dipasang per baris lewat `{ "text": "...", "fx": "glitch" }`.
| Nama | Yang terlihat | Cocok untuk |
|---|---|---|
| `scramble` | Huruf acak "mendekode" menjadi kalimat asli (efek terminal/hacker) | Pengungkapan, rahasia, data, teknologi |
| `type` | Diketik huruf demi huruf dengan kursor berkedip | Kutipan, pesan pribadi, "catatan", tanya-jawab |
| `glitch` | Kata muncul dengan RGB split dan irisan, lalu sesekali "berkedut" lagi | Peringatan, disrupsi, tema siber |
| `marker` | Kata **aksen** disapu stabilo warna aksen | Menekankan kata kunci, slide ringkasan, palet terang |
| `shine` | Kilau cahaya menyapu judul setiap ~7 detik | Sampul (default di `cover`), judul penutup |
| `flap` | Papan Solari bandara: setiap huruf berputar acak lalu berhenti di huruf aslinya | Pengumuman, tujuan/destinasi, jadwal, "keberangkatan" |
| `blur` | Huruf demi huruf muncul dari kabur ke tajam (efek *rack focus*) | Kalimat reflektif, sampul elegan, kutipan |
| `neon` | Tulisan menyala seperti lampu neon: berkedip saat dinyalakan, lalu sesekali bergetar | Malam, hiburan, energi, kafe/kuliner, penutup yang berkesan |
| `wave` | Huruf-huruf jatuh dan memantul ke tempatnya | Ceria, edukasi anak, produk konsumen |
| `gradient` | Isi huruf bergradasi `ink` → `accent` → `accent2` yang mengalir pelan | Judul brand, teknologi, slogan |
| `reveal` | Blok warna menyapu teks lalu membukanya (block reveal) | Judul bab, kartu, pengumuman tegas |
| `outline` | Teks muncul sebagai garis tepi warna aksen, lalu terisi penuh | Pernyataan kuat, poster, penutup |
| `pop` | Kata demi kata membesar dari nol dan memantul | Ceria, angka/kata kunci singkat |
| `underline` | Garis bawah warna aksen tergambar di bawah kata `**aksen**` | Menekankan kata kunci dengan halus |
| `none` | Matikan (misalnya `shine` default di cover) | — |
Satu deck cukup memakai 2–3 jenis efek teks. Efek `scramble`/`type` paling kuat di kalimat ≤ 10 kata.

## 3. Efek adegan (`fx`)
```json
"fx": { "lightleak": 0.8, "tilt": true, "marquee": "KOPI", "burst": [1], "burstDelay": 2.1 }
```
| Kunci | Yang terlihat | Catatan |
|---|---|---|
| `lightleak` | Bocoran cahaya film yang hangat dari tepi layar, berdenyut pelan, dengan garis kilau melintas | `true` atau angka 0–1 untuk intensitas. Hanya aktif di latar gelap. Cantik untuk sampul, kutipan, dan penutup |
| `tilt` | Konten miring 3D halus mengikuti mouse, latar bergeser berlawanan (paralaks) | Cocok untuk `list`, `cover`, `quote`. Otomatis mati di mode edit |
| `marquee` | Teks raksasa bergaris tepi berjalan pelan di belakang konten | Isi 1–2 kata tema. Opsi `marqueeTop` (px, default 640) dan `marqueeSpeed` (detik per putaran, default 70) |
| `burst` | Ledakan confetti dari bawah tengah | `true` (= beat pertama) atau daftar beat `[1,3]`. Gunakan `burstDelay` (detik) agar meledak saat angka selesai menghitung. Posisi: `burstX`, `burstY`. **Hanya untuk kabar gembira** (target tercapai, peluncuran, penghargaan) |
| `grain`, `vignette` | Kekuatan grain film dan vinyet | Angka 0–1 |
| `letterbox` | Bingkai hitam sinemaskop (2.39:1) meluncur masuk dari atas dan bawah | `true` atau tinggi bar dalam px (default 110). Paling terasa di adegan terang/foto (`image`, `cover`, `quote`). Jangan dipakai di adegan yang punya judul di atas atau catatan di bawah (`list`, `chart`, `timeline`, `compare`) |
| `godrays` | Berkas cahaya volumetrik yang bergoyang pelan dari satu titik | `true` atau 0–1. Titik asal `raysX`/`raysY` (default kanan atas, di luar layar), warna `raysColor` (default `accent2`) |
| `flare` | Kilau lensa anamorfik: garis cahaya horizontal panjang dan "hantu" lensa | Posisi `flareX`/`flareY` (default 1380,300), warna `flareColor` (default biru `#5fb8ff`). Cocok untuk sampul, teknologi, masa depan |
| `weather` | Cuaca partikel di atas adegan: `"rain"` (hujan miring), `"snow"` (salju melayang), `"embers"` (bara api naik berkedip) | Hujan untuk masa sulit, salju untuk akhir tahun/tenang, bara untuk api, energi, sangrai |
| `push` | Kamera maju sangat pelan (dolly-in) selama adegan tampil | `true` (6%) atau angka, misalnya 0.1. Membuat adegan diam terasa hidup. Bagus untuk `quote`, `statement`, `image` |
| `focus` | *Rack focus*: latar mulai kabur lalu menajam. `"dof"` membuat latar tetap kabur (depth of field) | `true` atau `"dof"` |

| `bubbles` | Gelembung transparan bergradasi (motif lingkaran logo) naik pelan di belakang teks | `true` atau 0–1. Cocok untuk brand berlogo lingkaran, edukasi, kesehatan |
| `network` | Jaringan titik dan garis (plexus) yang bergerak di belakang teks | Teknologi, digital, komunitas, kolaborasi. `networkCount` (default 70) |
| `coderain` | Hujan karakter biner/kode berwarna aksen di latar | Teknologi, data, keamanan. `coderainChars` mengganti karakter (default `"01"`). Paling bagus dengan `bg:"none"` |
| `sparkles` | Kilau bintang empat sudut berkelip di belakang teks | Pencapaian, perayaan, sampul elegan |
| `rings` | Cincin sonar memancar dari satu titik (`ringsX`, `ringsY`) | Jangkauan, dampak, sinyal, angka penting |
| `hud` | Bingkai HUD teknologi: sudut siku, garis pindai, skala, label (isi string untuk label pojok kanan atas, misalnya `"DATA // 2026"`) | Dashboard, data, teknologi |

**Warna efek mengikuti palet.** Semua efek cahaya (light leak, burn, filmburn, bara, flare, confetti, orbs, hexagon, HUD, dan lainnya) mengambil warna dari `accent` dan `accent2` palet adegan. Dengan palet `cendekia`, semuanya biru. Dengan `ember`, semuanya hangat. Untuk brand lain, cukup isi `theme.colors` dengan warna brand, dan seluruh efek ikut menyesuaikan.

Maksimal 2 overlay cahaya/cuaca/ambien (`lightleak`, `godrays`, `flare`, `weather`, `bubbles`, `network`, `coderain`, `sparkles`, `rings`) per adegan, karena lebih dari itu membuat gambar keruh. Validator akan memberi peringatan.

**Alat presenter:** tekan **L** untuk lampu sorot. Layar menjadi gelap kecuali lingkaran terang yang mengikuti mouse, berguna untuk menunjuk bagian grafik.

## 3b. Adegan cerita & tampilan film (paket 4)
Adegan cerita adalah **resep** (bukan efek tempelan): satu metafora visual yang bergerak per beat. Skema lengkap di `recipes.md` §3b. Pakai paling banyak 3–5 per deck, di bagian inti argumen.

| Resep | Metafora di layar | Cocok untuk |
|---|---|---|
| `tower` | grafik normal yang titik terakhirnya menembus atap slide; kamera naik lalu mundur | pertumbuhan yang "tidak muat lagi", lonjakan |
| `anchor` | perahu berjangkar; laut naik, rantai tetap, perahu tenggelam; lalu lepas | asumsi lama, bias, melepaskan cara lama |
| `loop` | roda gigi, satu gigi menyala, roda kecil 2×, lingkaran umpan balik makin cepat | flywheel, otomatisasi, efek berantai |
| `swarm` | satu titik menjadi ribuan yang mengalir + penghitung waktu nyata | skala, jaringan, tim besar, agen |
| `dominoes` | domino 1,5× lebih besar tiap langkah; kamera terus mundur | efek majemuk, langkah kecil → hasil besar |
| `calendar` | 365 hari; tiap hari selebar isinya; satu hari membuka berisi setahun | percepatan, "setahun dalam sehari" |
| `lamp` | lentera menerangi kolam kecil; matahari terbit menerangi semua | wawasan, pengetahuan, kecerdasan |
| `selectall` | ikon yang berlipat ganda; kotak seleksi; "Pilih Semua" | replikasi, ekspansi, pasar |
| `aim` | dua garis beda 1°, sumbu jarak logaritmik; meleset 17 cm → ribuan AU | arah/tujuan, kesalahan kecil yang membesar |
| `divide` | satu pemandangan dua nada, garis yang bisa diseret presenter | sebelum/sesudah, dua skenario |
| `curve` | meluncur turun ke kaki kurva eksponensial, lalu menengadah ke dindingnya | rangkuman, "kita masih di awal" |

**Tampilan film (`post`)** menambah bloom, halation, aberasi kromatik, kurva tone, dan grading warna per adegan (`film`, `dream`, `crisp`, `noir`, `neon`, `dawn`, atau objek kustom). Semuanya filter SVG/CSS di atas adegan, tanpa WebGL. Pemakaian yang baik: `film` di sampul dan penutup, `crisp` di grafik, `dream`/`dawn` di momen harapan, `noir` sekali untuk kilas balik.

Catatan kejujuran: angka di `tower`, `calendar`, dan `swarm` harus berasal dari sumber. Bila hanya model atau ilustrasi, tulis `source: "Data ilustrasi"`.

## 4. Penghitung odometer
Di resep `counter`, tambahkan `"style": "odometer"` (untuk semua item) atau di item tertentu. Setiap digit berputar seperti meteran mekanis dan berhenti satu per satu dengan sedikit pantulan. Paling bagus untuk angka ≤ 7 digit. Kombinasi favorit: `odometer` + `fx.burst` dengan `burstDelay` ≈ 2,1 detik.

## 5. Resep pemakaian per suasana
- **Film / dokumenter:** `cover` + `flare`, `letterbox` + `push` di adegan foto, `filmburn` untuk flashback, `textfx: blur` di kalimat reflektif, `weather: rain` di bagian masa sulit.
- **Perjalanan / pariwisata / acara:** `textfx: flap` untuk destinasi atau jadwal, `doorway` untuk "babak baru", `clock` untuk perpindahan waktu, `godrays` di sampul.
- **Brand biru / edukasi / teknologi (palet `cendekia`):** sampul `art:"bubbles"` + `logo` + `sparkles` + `flare`, transisi `orbs` untuk bab pertama, `hexagon` untuk data, `blinds` atau `diagonal` untuk ritme korporat, `textfx: gradient` di slogan, `network` atau `hud` di latar data, penutup `art:"network"`. Contoh lengkapnya: `examples/tema-biru-brand` di repo.
- **Kuliner / kafe / hiburan malam:** `textfx: neon` di penutup, `weather: embers` untuk api atau sangrai, `dots` untuk transisi yang ringan.
- **Laporan korporat:** `cover` (wave/orbit) + `lightleak` ringan → `counter` odometer + `burst` untuk pencapaian → `chart` dengan `glitch` sebelum twist → penutup `cover` + `shine`.
- **Teknologi / startup:** `warp` ke bab masa depan, `textfx: scramble` di klaim utama, `glitch` sekali di slide "masalah", `cube` untuk "sisi lain".
- **Cerita / edukasi / produk alam:** `cover` ridge + `lightleak`, `burn` di momen transformasi (misal: sangrai, perubahan), `liquid` untuk refleksi, `type` di kutipan.
- **Motivasi / pidato:** `marquee` satu kata nilai inti di belakang statement, `marker` di kata kunci, `shatter` saat membongkar mitos, `burst` di penutup ajakan.
- **Talk tentang masa depan / pertumbuhan / strategi (paket 4):** `tower` untuk data yang meledak → `anchor` untuk asumsi lama → `dominoes` atau `loop` untuk mekanismenya → `calendar` untuk percepatan → `aim` + `divide` untuk "arah itu penting" → `curve` sebagai rangkuman. Beri `post: "film"` di sampul dan penutup, `crisp` di grafik. Contoh lengkap: `assets/examples/eksponensial/deck.json` dan `examples/kisah-eksponensial` di repo.

## 6. Memeriksa efek (mode freeze)
Transisi berlangsung kurang dari 2 detik, jadi sulit dinilai dari screenshot biasa. Tambahkan parameter URL untuk membekukan transisi di tengah jalan:
```
file:///…/deck.html?freeze=<idAdegan>,<transisi>,<0..1>
```
Contoh: `?freeze=sangrai,burn,0.45`. Ambil screenshot headless (lihat SKILL.md langkah 6) di 2–3 titik progres (misalnya 0,1 / 0,45 / 0,8). Efek teks (scramble/type) diperiksa lewat JavaScript: tunggu ~1 detik setelah beat, baca `textContent`.

## 7. Sumber riset
- gl-transitions: koleksi transisi GLSL open-source, dengan kelompok *burn*, *dissolve*, dan *glitch* (inspirasi `burn`, `glitch`): https://unpkg.com/gl-transitions@1.76.1/skills/gl-transitions/references/catalog.md · https://github.com/gl-transitions/gl-transitions
- Codrops, *SVG Filter Effects: Creating Texture with feTurbulence* (noise sebagai masker/distorsi): https://tympanus.net/codrops/2019/02/19/svg-filter-effects-creating-texture-with-feturbulence/
- Smashing Magazine, *A Deep Dive Into The Wonderful World Of SVG Displacement Filtering* (inspirasi `liquid`): https://www.smashingmagazine.com/2021/09/deep-dive-wonderful-world-svg-displacement-filtering/
- Codrops, *CSS Glitch Effect* (irisan clip-path + timing steps): https://tympanus.net/codrops/2017/12/21/css-glitch-effect/ · RGB split: https://alvarotrigo.com/fullPage/css-glitch-effect/
- Efek pecahan dengan clip-path & delay berjenjang (inspirasi `shatter`): https://www.besthub.dev/articles/implementing-a-fragmented-shard-effect-with-css-clip-path-and-javascript-fd106ef041ae · Remotion shatter (fisika jatuh 3D): https://www.remotion.dev/docs/effects/shatter
- Text scramble / decode (kelas `TextScramble`): https://dev.to/cruip_com/making-a-text-scramble-animation-with-javascript-2nb3 · https://gist.github.com/Marty-f13/b1fdcf9d9f92600ce0c6903c57fd1971
- Odometer (digit bergulir): https://frontendmasters.com/blog/?p=8762 · https://github.hubspot.com/odometer
- Light leak (overlay cahaya film): https://remotion.dev/docs/effects/light-leak
- Kinetic typography & split text (30–50 ms per huruf terasa mengalir; batasi 2–3 per halaman): https://studiomeyer.io/en/blog/kinetische-typografie · https://webflow.com/blog/web-design-trends-2026
- Transisi Keynote (Cube untuk ganti topik; sesuaikan transisi dengan tujuan): https://support.apple.com/guide/keynote-ipad/tanff5ae749e/ipados · https://community.jamf.com/tech-thoughts-180/make-your-presentation-move-53408
- **Paket efek 2** (filmburn, melt, ripple, gridflip, doorway, blocks, dots, clock) diturunkan dari katalog lengkap 125 transisi gl-transitions: *FilmBurn*, *DoomScreenTransition*, *WaterDrop/ripple*, *GridFlip/PuzzleRight*, *doorway*, *BlockDissolve/randomsquares*, *PolkaDotsCurtain*, *Radial*: https://unpkg.com/gl-transitions@1.76.1/skills/gl-transitions/references/catalog.md
- Transisi Keynote "Doorway" dan "Mosaic flip" (manual Keynote): https://www.manualsdir.com/manuals/548598/apple-keynote-3.html?page=143
- Papan split-flap / Solari: https://www.clicktorelease.com/blog/split-flap-display.html · https://github.com/baspete/Split-Flap · https://en.wikipedia.org/wiki/Split-flap_display
- Neon sign (text-shadow berlapis, kedip parsial lebih realistis): https://css-tricks.com/?p=340420 · https://dev.to/amirlotfi/how-to-create-neon-text-using-vanilla-css-19k7
- Blur reveal per huruf (Codrops, *Blurry Text Reveal*): https://tympanus.net/codrops/2024/04/23/blurry-text-reveal-on-scroll · stagger per huruf: https://tympanus.net/codrops/2020/06/17/making-stagger-reveal-animations-for-text/
- Letterbox 2.39:1, kilau lensa anamorfik, dan *god rays* (efek kamera sinematik): https://sbox.game/shy/cineshaders · https://www.manula.com/manuals/fxhome/hitfilm-pro/7/en/topic/lights-flares · https://framer.university/blog/how-to-create-an-animated-god-rays-effect-in-framer · efek live di canvas: https://web.dev/articles/manipulating-live-effects
- **Paket efek 3** (orbs, iris, blinds, swap, zoomblur, wind, split, hexagon, diagonal, tvoff, slide) diturunkan dari keluarga gl-transitions *CircleCrop/circleopen*, *windowblinds*, *swap*, *CrossZoom*, *wind*, *HorizontalOpen*, *hexagonalize*, *directionalwipe*, *old_tv_lost_signal*, *Directional* (katalog di atas). Motif `orbs`, `bubbles`, dan palet `cendekia` diambil dari logo Cendekia Digital Global (navy `#166284`, biru `#2182b5`, biru langit `#60bbe8`).
- Block reveal teks (Codrops, stagger/reveal): https://tympanus.net/codrops/2020/06/17/making-stagger-reveal-animations-for-text/
- **Paket 4** (adegan cerita + `post`): idenya diambil dari presentasi WebGL "The Last Boring Slide" (adegan menara grafik, perahu berjangkar, roda umpan balik, kawanan agen, domino 1,5×, kalender, lentera, *select all*, sudut satu derajat, dua dunia, kurva "you are here", serta lapisan bloom/halation/aberasi/grading). Kodenya tidak disalin: setiap adegan ditulis ulang dari nol dengan Canvas 2D, CSS, dan filter SVG agar tetap satu file ringan dan mengikuti palet. Fakta fisika di contoh: domino bisa merobohkan domino ±1,5× lebih besar (eksperimen Lorne Whitehead, 1983); meleset = tan(sudut) × jarak.
- Bloom dan aberasi kromatik dengan filter SVG (`feComponentTransfer` untuk ambang terang, `feGaussianBlur`, `feComposite arithmetic`, `feOffset` per kanal): https://developer.mozilla.org/en-US/docs/Web/SVG/Element/feComponentTransfer · https://developer.mozilla.org/en-US/docs/Web/SVG/Element/feComposite
- FLIP / View Transitions (referensi bila nanti menambah "magic move"): https://developer.chrome.com/docs/modern-web-guidance/guides/ui-behaviors/same-document-transitions
