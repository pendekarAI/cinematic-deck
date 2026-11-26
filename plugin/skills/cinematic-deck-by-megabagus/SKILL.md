---
name: cinematic-deck-by-megabagus
description: Ubah slide apa pun (PPTX, PDF, outline teks, catatan rapat, atau sekadar topik) menjadi presentasi sinematik layar penuh dalam satu file HTML — gaya "The Last Boring Slide": dibuka dengan sampul sinematik (judul raksasa di atas seni latar bergerak) lalu berlanjut ke adegan dengan tipografi raksasa, angka yang menghitung atau berputar seperti odometer, grafik yang tumbuh lalu "jujur" berubah skala, partikel yang membentuk teks, zoom perbandingan skala, adegan cerita bergerak (grafik yang menembus atap slide, perahu berjangkar saat laut naik, roda umpan balik, kawanan ribuan agen, domino 1,5×, kalender yang membengkak, lentera lalu matahari terbit, "pilih semua", meleset satu derajat, dua dunia dengan garis yang bisa diseret, kurva eksponensial "Anda di sini"), tampilan film bloom/halation/aberasi kromatik, transisi pecah kaca/terbakar/film terbakar/glitch/hiperspasi/meleleh/tetesan air/pintu terbuka/ubin membalik/kubus 3D, teks papan bandara/neon/terdekode/terketik, bingkai sinemaskop, kilau lensa anamorfik, berkas cahaya, hujan/salju/bara, light leak, confetti, grain film, catatan pembicara dan mode presenter. Gunakan skill ini setiap kali user ingin presentasi yang "spektakuler", "sinematik", "wow", "tidak membosankan", "kayak keynote", ingin "mempercantik/meng-upgrade/mengubah tampilan" slide, atau mengirim file .pptx/.pdf dan ingin hasilnya jauh lebih memukau — walau tidak menyebut kata sinematik. Juga untuk permintaan bahasa Inggris seperti "turn my slides into a stunning cinematic presentation" atau "make this deck look amazing".
---

# Cinematic Deck

Repo: https://github.com/pendekarAI/cinematic-deck · versi terbaru, galeri, contoh, dan lisensi ada di sana.

**Lisensi: non-komersial.** Kode memakai PolyForm Noncommercial 1.0.0 dan panduan memakai CC BY-NC 4.0. Pemakaian komersial skill ini **maupun deck hasilnya** (deck untuk klien, pekerjaan berbayar, presentasi penjualan/promosi perusahaan, kursus berbayar, menjual template) memerlukan izin tertulis dari pemilik, Mega Bagus Herlambang. Saat menyerahkan deck, jangan hapus catatan hak cipta di dalam file HTML. Jika user menyebut deck akan dipakai untuk bisnis atau klien, sampaikan dengan sopan bahwa pemakaian komersial perlu izin dan berikan cara memintanya (issue "Izin komersial" di repo atau megabagus.id). Jangan menolak membuatkan deck-nya.

Skill ini mengubah isi slide biasa menjadi **satu file HTML** berisi rangkaian *adegan* 1920×1080 (diskalakan ke layar apa pun). Setiap adegan terungkap per klik (*beat*), bukan sekaligus. Mesinnya sudah jadi di `assets/engine.html`; tugasmu adalah **menyutradarai**: membaca sumber, menemukan ceritanya, memilih resep adegan, menulis `deck.json`, lalu membangun dan memeriksa hasilnya.

## Kenapa gaya ini terasa spektakuler

Gaya ini diturunkan dari presentasi referensi "The Last Boring Slide". Yang membuatnya berhasil bukan efeknya, tapi enam keputusan berikut. Pegang alasannya, bukan sekadar aturannya:

1. **Satu ide per layar, satu langkah per klik.** Penonton membaca lebih cepat daripada presenter bicara. Kalau semua teks muncul sekaligus, mereka berhenti mendengarkan. Karena itu, detail dipindah ke catatan pembicara.
2. **Detik pertama sudah sinematik.** Slide pertama adalah yang dilihat penonton paling lama: saat orang masuk ruangan, saat presenter bersiap, dan di thumbnail ketika file dibagikan. Karena itu adegan pertama **selalu** resep `cover`: judul raksasa di atas seni latar yang bergerak (`ridge` pegunungan dan matahari, `orbit`, `wave`, atau foto). Slide pertama tidak boleh putih polos atau terlihat seperti template kantor. Penutup memakai `cover` lagi dengan seni latar yang sama, sebagai bingkai pembuka dan penutup.
3. **Data diperlihatkan *terjadi*, bukan ditempel.** Angka menghitung naik. Batang grafik tumbuh. Lalu muncul titik data yang memaksa sumbu grafik menyusut ("grafik jujur"). Ukuran dibandingkan lewat zoom-out.
4. **Tipografi besar dan rata kiri, dengan banyak ruang kosong.** Warnanya sedikit dan hangat. Grain halus dan vinyet membuat gambar terasa seperti film, bukan seperti dokumen.
5. **Transisi punya arti.** Sobekan berarti ilusi pecah. Portal berarti masuk lebih dalam. Fajar berarti pencerahan atau lonjakan skala. Ini bukan hiasan yang dipilih acak.
6. **Layar tidak membacakan naskah.** Yang tampil di layar adalah *momen*. Kalimat lengkap disimpan di catatan pembicara.

## Alur kerja

### 1. Ambil isi sumber
- **.pptx**: `python -I scripts/extract_pptx.py "<file.pptx>" -o "<folder-kerja>/src"`. Hasilnya `outline.json` (judul, poin dengan level, tabel, data chart asli, gambar, catatan) dan folder `media/`. Baca outline yang dicetak ke layar.
- **.pdf / .docx**: gunakan skill `pdf` / `docx` atau ekstraksi teks biasa.
- **Google Slides / Keynote / Canva**: minta user mengekspor ke PPTX atau PDF.
- **Outline teks / catatan / topik saja**: langsung ke langkah 2. Jika hanya ada topik, susun isinya, dan tanyakan angka/fakta yang tidak kamu ketahui pasti.
- Jika ada versi lain dari deck yang sama (HTML lama, desain asli), cari di sana posisi, warna, dan aset grafis aslinya (misalnya letak tahap pada sebuah bar atau gradien warna). Jangan menebak tata letak diagram.
- Catat setiap angka, nama, dan tanggal **persis**. Jangan mengarang data: grafik atau penghitung palsu akan mempermalukan presenter di depan audiens. Jika sumber tidak punya angka, pakai resep yang tidak butuh angka.

### 2. Temukan tulang ceritanya
Baca `references/storytelling.md`. Tulis untuk dirimu sendiri satu kalimat inti ("penonton harus pulang dengan keyakinan bahwa …"). Lalu susun alur: **Hook → Ketegangan → Bukti/Pengungkapan → Belokan → Penutup**. Urutan slide sumber boleh diubah kalau cerita jadi lebih kuat, tapi jangan membuang isi penting: pindahkan ke catatan.

### 3. Petakan isi ke resep adegan
Satu slide sumber bisa menjadi 0, 1, atau 2 adegan. Target umum: 8–16 adegan untuk 10–20 menit bicara.

| Isi di sumber | Resep | Kenapa |
|---|---|---|
| Slide judul (selalu adegan pertama) | `cover` | Sampul sinematik: kicker, judul raksasa, subjudul, nama & tanggal, seni latar bergerak |
| Agenda / daftar isi | `list`, atau buang ke catatan | Agenda jarang perlu layar sendiri; jika perlu, jadikan kartu bab |
| Satu klaim, pesan, atau pertanyaan | `statement` | Kalimat raksasa, kata muncul satu per satu |
| Satu angka penting (KPI, persen, total) | `counter` | Angka menghitung dari nol sehingga penonton menunggu hasilnya |
| Deret angka, grafik, atau tabel kecil | `chart` (bar/line), `twist` untuk outlier | Data tumbuh; twist mengubah skala grafik |
| Sejarah, kronologi, roadmap | `timeline` | Kamera bergeser dari titik ke titik |
| 3–6 poin paralel (fitur, langkah, prinsip) | `list` | Kartu masuk satu per satu, kartu aktif menyala |
| Perbandingan orde besaran | `scale` | Lingkaran bertumpuk, kamera zoom-out |
| Sebelum vs sesudah, A vs B | `compare` | Dua kolom ditambah kesimpulan |
| Kutipan atau testimoni | `quote` | Huruf serif miring yang besar |
| Foto yang kuat | `image` | Layar penuh dengan efek Ken Burns |
| Tahun atau kata simbolis | `particles` | Ribuan partikel membentuk teks lalu berubah wujud |
| Data yang melonjak / tidak muat grafik | `tower` | Titik terakhir menembus atap slide; kamera naik, lalu mundur |
| Asumsi lama, bias, "melepaskan" | `anchor` | Laut naik, rantai menahan perahu, lalu dilepas |
| Umpan balik, flywheel, otomatisasi | `loop` | Roda gigi, gigi menyala, putaran makin cepat |
| Skala orang/agen/pengguna | `swarm` | Satu titik → ribuan, angka menghitung, penghitung waktu nyata |
| Efek majemuk, langkah kecil → hasil besar | `dominoes` | Tiap domino 1,5×; kamera terus mundur |
| Percepatan dalam waktu | `calendar` | Hari selebar isinya; satu hari berisi setahun |
| Wawasan, pengetahuan, jangkauan | `lamp` | Lentera di padang gelap, lalu matahari terbit |
| Replikasi, ekspansi | `selectall` | Ikon berlipat ganda, lalu "Pilih Semua" |
| Arah/tujuan, kesalahan kecil membesar | `aim` | Meleset 1° pada sumbu jarak logaritmik |
| Dua skenario / sebelum-sesudah visual | `divide` | Satu gambar dua nada, garis bisa diseret |
| Rangkuman "kita masih di awal" | `curve` | Turun ke kaki kurva eksponensial, lalu menengadah |
| Diagram khusus | `custom` atau resep kustom | Lihat `references/custom-scenes.md` |
| Penutup / tanya jawab | `cover` dengan `art` yang sama seperti pembuka, `align:"center"` | Bingkai penutup yang setara megahnya dengan pembuka |

**Warna brand.** Jika user memberi logo atau menyebut brand, ambil warna langsung dari file logo (sampling piksel, misalnya dengan System.Drawing atau Python), lalu pakai palet brand. Untuk Cendekia Digital Global sudah tersedia `cendekia`, `cendekia-deep`, dan `cendekia-light`. Untuk brand lain, isi `theme.colors` (`accent`, `accent2`, dan bila perlu `bg`, `ink`). Semua efek cahaya ikut warna palet, jadi deck tidak akan "jatuh" ke oranye. Tampilkan logo di sampul lewat `logo` (pakai `logoChip:true` bila logonya gelap). Jangan memasukkan logo atau aset milik user ke repo publik.

**Memilih seni latar sampul (`art`)** sesuai isi: `ridge` untuk perjalanan, alam, pertanian, pertumbuhan, atau "dari hulu ke hilir". `orbit` untuk teknologi, sains, data, masa depan, ekosistem. `wave` untuk tema umum, keuangan, kreatif, atau korporat yang elegan. `bubbles` untuk brand berlogo lingkaran, edukasi, kesehatan. `network` untuk digital, komunitas, kolaborasi. `image` (foto) jika sumber punya foto yang kuat. Pilih palet yang serasi dengan topik, misalnya `ember` untuk kopi/kuliner, `forest` untuk lingkungan, dan `ultra` untuk korporat.

**Template putih `boring`** adalah gimmick opsional ("template membosankan yang pecah"). Pakai **hanya** jika user memintanya secara eksplisit, dan tidak pernah sebagai adegan pertama. Taruh setelah sampul, misalnya sebagai "contoh slide lama" sebelum disobek dengan transisi `tear`.

**Adegan cerita** (`tower` … `curve`, paket 4) adalah metafora bergerak, bukan sekadar tata letak. Pakai 3–5 saja per deck di inti argumen, masing-masing dengan `captions` pendek per beat. Angka di dalamnya harus dari sumber; bila hanya ilustrasi, isi `source: "Data ilustrasi"`. **`post`** (`film`, `dream`, `crisp`, `noir`, `neon`, `dawn`) memberi bloom, halation, aberasi kromatik, dan grading warna seperti film; pasang di 2–5 adegan kunci (mis. `film` di sampul & penutup, `crisp` di grafik).

Skema lengkap setiap resep, transisi, latar, palet, dan `post` ada di **`references/recipes.md`**. Baca sebelum menulis JSON.

### 4. Tulis `deck.json`
- Adegan pertama = `cover`, dan isinya harus terlihat selesai tanpa diklik: judul, subjudul, kicker, serta nama/tanggal jika ada di sumber. Validator memberi peringatan jika adegan pertama bukan `cover`.
- Bahasa di layar mengikuti bahasa sumber/user; set `"lang"` (`"id"` / `"en"`), yang juga mengatur format angka dan teks tombol.
- Teks layar: ≤ 12 kata per baris `statement`, ≤ 6 kartu `list`, ≤ 5 poin per sisi `compare`. Tandai 1–3 kata kunci dengan `**tebal**` agar berwarna aksen.
- `notes` diisi per beat: kalimat yang diucapkan, ditambah arahan panggung dalam kurung, misalnya "(diam dua detik)". Isi sumber yang tidak tampil di layar dipindah ke sini.
- Ritme: jangan memakai transisi yang sama dua kali berturut-turut (kecuali `fade`). Kira-kira satu dari tiga adegan dibuat tenang. Pakai satu palet utama, ditambah 1–2 adegan berpalet kontras di titik belok cerita.
- **Efek fantastis** (baca `references/effects.md`): pilih 2–4 momen puncak deck dan beri masing-masing satu efek yang maknanya cocok. Contohnya `burn` untuk transformasi, `shatter` untuk membongkar mitos, `warp` untuk lompatan ke masa depan, `glitch` untuk masalah teknologi, `counter` odometer + `burst` untuk pencapaian, `textfx: scramble` untuk pengungkapan, `lightleak` atau `flare` di sampul, `filmburn` untuk flashback, `textfx: flap` untuk jadwal atau destinasi, `letterbox` + `push` di adegan foto. Efek besar di setiap adegan justru terasa murahan; kontras antara adegan tenang dan momen besar itulah yang membuatnya fantastis.
- Gambar dari PPTX: salin folder `media/` ke sebelah file HTML hasil, lalu rujuk dengan path relatif (`"src": "media/s04_image.png"`).

### 5. Bangun
```
python -I scripts/build_deck.py deck.json -o "<folder-output>/<nama>.html" [--recipes custom.js]
```
Semua `ERROR` wajib diperbaiki. Pertimbangkan setiap `WARN`; peringatan teks terlalu panjang hampir selalu benar.

### 6. Periksa sendiri sebelum menyerahkan
Buka file di browser (pane browser bawaan bisa membuka file lokal), lalu:
1. `await Cinema.audit()` harus `[]`. Fungsi ini menelusuri setiap beat dan melaporkan teks yang keluar dari layar atau terlalu mepet tepi (`OUTSIDE` / `TIGHT`). Perbaiki dengan memendekkan teks atau mengisi `size`.
2. Tidak ada error di console.
3. Screenshot 3–5 adegan kunci dalam ukuran penuh 1920×1080. Cara paling andal di Windows (tidak tergantung lebar pane browser) adalah Edge/Chrome headless. URL `#id-beat` langsung melompat ke beat itu dalam kondisi akhir:
   ```
   msedge --headless=new --disable-gpu --hide-scrollbars --window-size=1920,1080 --virtual-time-budget=6000 --user-data-dir="<scratch>\prof" --screenshot="<scratch>\sangrai-6.png" "file:///<path>/deck.html#sangrai-6"
   ```
   Lalu baca PNG-nya. Label yang digambar di canvas (grafik, lingkaran skala, adegan kustom) **tidak** tercakup audit, jadi periksa lewat mata. Perhatikan juga baris yang menyisakan satu kata, warna yang tenggelam, dan elemen yang bertabrakan.
4. Untuk setiap transisi besar, ambil screenshot di tengah jalan dengan `?freeze=<id>,<transisi>,0.45` di URL. Pastikan efeknya benar-benar terlihat: retakan, bara, dan garis bintang jelas, bukan gelap di atas gelap.
5. Coba tekan → beberapa kali untuk memastikan transisi berjalan dan tidak ada error di console.

### 7. Serahkan
- Berikan path file HTML (dan folder `media/` bila ada) serta daftar tombol presenter di bawah.
- Bila user ingin link yang bisa dibagikan, publish lewat Artifact tool (ikuti quickstart-nya; gambar lokal ikut dikirim lewat `files`).
- Sebutkan dengan jujur: data yang kamu ubah urutannya, isi yang dipindah ke catatan, dan angka yang perlu dicek user.

## Kontrol presenter (sampaikan ke user)
→ / spasi / klik: lanjut · ←: kembali · **F** layar penuh · **N** catatan pembicara · **P** catatan di jendela kedua · **O** semua adegan · **A** putar otomatis · **M** suara whoosh · **.** layar hitam · **L** lampu sorot · **E** mode edit · **?** bantuan. URL `#id-adegan-2` membuka adegan tertentu pada beat ke-2.

## Mengedit tulisan tanpa coding (sampaikan ke user)
User awam tidak perlu menyentuh `deck.json`:
1. Buka file HTML di Chrome/Edge, lalu tekan **E**. Semua tulisan yang bisa diubah diberi garis putus-putus biru.
2. Klik tulisan, lalu ketik. Seleksi kata dan tekan **Ctrl+B** untuk memberi atau mencabut warna aksen. **Esc** keluar dari kotak teks. Dengan ←/→ (saat tidak sedang di kotak teks) user bisa pindah adegan/beat untuk mengedit tulisan yang muncul belakangan. Jika panel **N** terbuka, catatan pembicara juga bisa diketik.
3. Tekan **E** lagi (atau **Ctrl+S**). Browser mengunduh file HTML baru yang sudah berisi perubahan, biasanya ke folder Downloads dengan akhiran "(1)" jika namanya sama. File baru itu menggantikan file lama.

Yang **tidak** bisa diedit dengan cara ini: tulisan yang digambar di canvas (label/angka grafik, label lingkaran `scale`, teks partikel, isi resep kustom yang tidak diberi `data-k`), gambar, urutan adegan, dan transisi. Ubah lewat `deck.json` lalu build ulang, atau minta Claude.
Saat menulis resep kustom, beri `data-k="<field>"` pada setiap elemen teks yang berasal dari data adegan agar ikut bisa diedit (lihat `references/custom-scenes.md`).

## Batasan yang perlu jujur disampaikan
- Referensi aslinya memakai WebGL/three.js dengan shader khusus per adegan. Semua idenya (menara grafik, perahu berjangkar, roda, kawanan, domino, kalender, lentera, select-all, sudut satu derajat, dua dunia, kurva, plus bloom/halation/grading) sudah ditulis ulang di mesin ini dengan Canvas 2D + CSS + filter SVG: ringan, satu file, mengikuti palet, dan bisa diisi konten apa pun. Hasilnya bergaya 2.5D, bukan 3D penuh. Adegan 3D khusus bisa ditambahkan lewat resep kustom (`references/custom-scenes.md`).
- Font diambil dari Google Fonts (Unbounded, Geist, Geist Mono, Newsreader). Tanpa internet, tampilan jatuh ke font sistem.
- Hasilnya HTML, bukan PPTX. Jika user butuh .pptx, pakai skill `pptx` dan jelaskan bahwa gerakan sinematiknya tidak ikut.

## Sumber & pembaruan
Skill ini dipasang sebagai plugin dari repo [pendekarAI/cinematic-deck](https://github.com/pendekarAI/cinematic-deck) (marketplace `megabagus-cinematic-deck`). Perbaikan dan efek baru dikerjakan di repo itu, lalu dipasang dengan `claude plugin marketplace update megabagus-cinematic-deck`. Jika user meminta perubahan pada skill ini, ubah file di clone repo (`plugin/skills/cinematic-deck-by-megabagus/`), commit, dan push. Jangan mengubah salinan di cache plugin. Contoh hasil lengkap ada di `examples/perjalanan-kopi/` di repo.

## Isi skill
- `assets/engine.html`: mesin, sekaligus demo (buka langsung untuk melihat semua resep).
- `assets/example-deck.json`: deck etalase yang sengaja memakai hampir semua efek (validator memberi peringatan "terlalu banyak transisi besar"). Deck nyata harus lebih hemat, seperti contoh kopi.
- `assets/examples/eksponensial/deck.json`: contoh 13 adegan yang memakai kesebelas adegan cerita dan `post` dengan palet `cendekia`.
- `assets/examples/kopi/`: contoh nyata dari PPTX 5 slide → 10 adegan, termasuk tiga resep kustom (`custom.js`: profil gunung dengan zona ketinggian, bar sangrai dengan gradien warna asli, stempel). Tiru polanya ketika sumber punya diagram khusus.
- `scripts/extract_pptx.py`: PPTX → outline.json + media (hanya pustaka standar Python).
- `scripts/build_deck.py`: deck.json → HTML, dengan validasi.
- `references/recipes.md`: skema semua resep, transisi, latar, dan palet.
- `references/storytelling.md`: cara menulis ulang slide membosankan menjadi adegan, dengan contoh sebelum/sesudah.
- `references/custom-scenes.md`: API `Cinema.recipe` untuk adegan khusus.
- `references/effects.md`: katalog 100+ efek (36 transisi, 14 efek teks, 16 efek adegan, 11 adegan cerita, 6 preset tampilan film, 8 latar, 5 seni sampul, odometer, lampu sorot), kapan memakainya, cara memeriksanya, dan sumber risetnya.
