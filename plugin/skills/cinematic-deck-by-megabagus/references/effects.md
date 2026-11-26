# Efek fantastis — katalog, kapan dipakai, dan sumbernya

Semua efek di bawah sudah ada di `assets/engine.html` dan dipanggil dari `deck.json`. Tidak ada library eksternal. Tekniknya dipelajari dari sumber-sumber di bagian akhir, lalu ditulis ulang khusus untuk deck ini.

**Aturan emas:** efek besar terasa fantastis karena **jarang**. Pakai transisi "besar" (`shatter`, `burn`, `glitch`, `warp`, `liquid`) hanya di titik belok cerita, kira-kira 1 dari 3 adegan. Jangan pakai efek besar yang sama dua kali berturut-turut. Validator akan memberi peringatan.

## Daftar isi
1. Transisi besar (`enter`)
2. Efek teks (`textfx`)
3. Efek adegan (`fx`)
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

## 4. Penghitung odometer
Di resep `counter`, tambahkan `"style": "odometer"` (untuk semua item) atau di item tertentu. Setiap digit berputar seperti meteran mekanis dan berhenti satu per satu dengan sedikit pantulan. Paling bagus untuk angka ≤ 7 digit. Kombinasi favorit: `odometer` + `fx.burst` dengan `burstDelay` ≈ 2,1 detik.

## 5. Resep pemakaian per suasana
- **Laporan korporat:** `cover` (wave/orbit) + `lightleak` ringan → `counter` odometer + `burst` untuk pencapaian → `chart` dengan `glitch` sebelum twist → penutup `cover` + `shine`.
- **Teknologi / startup:** `warp` ke bab masa depan, `textfx: scramble` di klaim utama, `glitch` sekali di slide "masalah", `cube` untuk "sisi lain".
- **Cerita / edukasi / produk alam:** `cover` ridge + `lightleak`, `burn` di momen transformasi (misal: sangrai, perubahan), `liquid` untuk refleksi, `type` di kutipan.
- **Motivasi / pidato:** `marquee` satu kata nilai inti di belakang statement, `marker` di kata kunci, `shatter` saat membongkar mitos, `burst` di penutup ajakan.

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
- FLIP / View Transitions (referensi bila nanti menambah "magic move"): https://developer.chrome.com/docs/modern-web-guidance/guides/ui-behaviors/same-document-transitions
