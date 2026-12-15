# 02 - PANDUAN TUGAS LINTAS MODUL: ARSEL

> **File Referensi Wajib:** Baca `00_KONTRAK_BERSAMA.md` terlebih dahulu sebelum mengerjakan.
> **Peran:** Kontributor di **Modul 6, 7, 8, dan 9** + Koordinator Gabung Modul 8.
> **Bisa langsung dikerjakan paralel** tanpa menunggu anggota lain karena semua simbol dan skema sudah dikunci di Kontrak Bersama.

---

## Ringkasan Porsi Tugas Arsel (4 Modul)

| Modul | Bagian yang Dikerjakan Arsel | Deliverable |
| :--- | :--- | :--- |
| **Modul 6** | **Task03a — Facts 1 sampai 5** | 5 akar masalah pertama (bahasa natural + kode `assertz`) dari cabang Man, Methods, Material |
| **Modul 7** | **Tugas A — Bagian 2 (5 Facts Struktur/Fungtor)** | Potongan kode 5 `ruas_jalan/4` berbobot meter + penjelasan fungtor untuk graf berbobot |
| **Modul 8** | **Tugas B — Tahap 1 & 2 (`prolog_kb.pl` & FOL)** + Gabung Modul 8 | File `prolog_kb.pl` resmi, Tabel Struktur Argumen 3 Langkah, & Formulasi FOL 5 Rules |
| **Modul 9** | **Tugas A — Bagian 2 (Unifikasi Body & Facts)** | Langkah 2 (Unifikasi ke Head Rule 1 + standardizing apart) & Langkah 3 (Unifikasi 3 Facts) + MGU + Lesson learnt |

---

## Detail Pekerjaan per Modul

### 1. Modul 6 — Task03a (Facts 1 sampai 5)
- Tulis 5 akar masalah pertama dalam bahasa natural + kode `prolog.assertz(...)` (tanpa titik `.` di akhir):
  1. `gate_1_ditutup_malam` — Petugas menutup Gate 1 (N04-N06) pada jam malam 23.00-05.00 WIB.
  2. `gate_2_ditutup_malam` — Petugas menutup Gate 2 (N08-N16) pada jam malam 23.00-05.00 WIB.
  3. `gate_1_masuk_mst_siang` — Ruas Gate 1 sepanjang 115 m terpilih di MST siang karena lebih pendek dari jalur pengganti 355 m.
  4. `gate_2_masuk_mst_siang` — Ruas Gate 2 sepanjang 240 m terpilih di MST siang karena lebih pendek dari jalur pengganti 265 m.
  5. `mst_terpecah_3_komponen` — Penghapusan dua sisi gate dari MST siang memecah graf 26 simpul menjadi 3 komponen (19, 6, dan 1 simpul).
- Kirim ke Kemal (Penggabung Modul 6).

### 2. Modul 7 — Tugas A Bagian 2 (5 Facts Struktur / Fungtor)
- Definisikan 5 Facts data kuantitatif graf berbobot menggunakan struktur `ujung/2`, `panjang/1`, dan `tipe/1` persis seperti di `00_KONTRAK_BERSAMA.md`:
  ```python
  prolog.assertz("ruas_jalan(gate_1, ujung(n04, n06), panjang(115), tipe(shortcut))")
  prolog.assertz("ruas_jalan(gate_2, ujung(n08, n16), panjang(240), tipe(shortcut))")
  prolog.assertz("ruas_jalan(ruas_n05_n06, ujung(n05, n06), panjang(355), tipe(arteri))")
  prolog.assertz("ruas_jalan(ruas_n08_n10, ujung(n08, n10), panjang(265), tipe(arteri))")
  prolog.assertz("ruas_jalan(ruas_n09_n10, ujung(n09, n10), panjang(210), tipe(tie_break))")
  ```
- Jelaskan secara ringkas fungsi masing-masing fungtor (`ujung`, `panjang`, `tipe`) dan bagaimana data meter tersebut mendukung pemodelan MST berbobot Kasus 28.
- Kirim potongan kode + penjelasan ke Richard (Penggabung Modul 7).

### 3. Modul 8 — Tugas B Tahap 1 & 2 (`prolog_kb.pl` & FOL) + Penggabung Modul 8
- Buat file `prolog_kb.pl` **persis sama** dengan blok Prolog di `00_KONTRAK_BERSAMA.md` Bagian 4 (Modul 8) — berisi 10 Facts dan 5 Rules.
- Susun **Tabel Struktur Argumen 3 Langkah** (`Table 3` di `.docx` Modul 8):
  - Premis 1: `∀x ((DitutupJamMalam(x) ∧ TermasukMstSiang(x)) → JalurMstTerputus(x))`
  - Premis 2: `∀x ((JalurMstTerputus(x) ∧ PortalSekunder(x)) → KomponenTerpisah(x))`
  - Premis 3: `∀x ((KomponenTerpisah(x) ∧ ∃y MemilikiPengganti(x, y)) → WajibSubtreeRepair(x))`
  - Fakta Spesifik: `DitutupJamMalam(gate_1)`, `TermasukMstSiang(gate_1)`, `PortalSekunder(gate_1)`, `MemilikiPengganti(gate_1, ruas_n05_n06)`
  - Kesimpulan Logis: `WajibSubtreeRepair(gate_1)`
- Susun **Formulasi FOL lengkap untuk kelima Rules** (`jalur_mst_terputus`, `komponen_terpisah`, `wajib_subtree_repair`, `cut_edge_layak`, `alihkan_patroli`) memakai notasi `∀`, `→`, `∧`.
- Kumpulkan juga hasil Kemal (Tugas A), Richard (Streamlit + 3 SS), dan Afzal (Analisis 5 Inferensi) untuk menyusun paket final Modul 8.

### 4. Modul 9 — Tugas A Bagian 2 (Unifikasi Body ke Rule 1 & Facts)
- Melanjutkan Langkah 1 dari Kemal (di mana sub-goal menjadi `jalur_mst_terputus(gate_1)` dan `portal_sekunder(gate_1)`):
  - **Langkah 2 (Unifikasi Sub-goal 1 dengan Head Rule 1):**
    - Rename variabel Rule 1 menjadi `Y` (*standardizing apart*): `jalur_mst_terputus(Y) :- ditutup_jam_malam(Y), termasuk_mst_siang(Y).`
    - Cocokkan `jalur_mst_terputus(gate_1)` dengan `jalur_mst_terputus(Y)` -> **MGU Langkah 2:** `{ Y / gate_1 }`.
    - Sub-goal baru dari Body Rule 1: `ditutup_jam_malam(gate_1)` dan `termasuk_mst_siang(gate_1)`.
  - **Langkah 3 (Unifikasi Body dengan 3 Facts di KB):**
    - `ditutup_jam_malam(gate_1)` cocok dengan Fact `ditutup_jam_malam(gate_1)` -> MGU `{}`.
    - `termasuk_mst_siang(gate_1)` cocok dengan Fact `termasuk_mst_siang(gate_1)` -> MGU `{}`.
    - Kembali ke sub-goal kedua Rule 2: `portal_sekunder(gate_1)` cocok dengan Fact `portal_sekunder(gate_1)` -> MGU `{}`.
  - Tulis kesimpulan + **Lesson learnt Tugas A**.
- Kirim ke Afzal (Penggabung Modul 9).

---

## Prompt Siap Pakai untuk AI Arsel
```text
Baca file 00_KONTRAK_BERSAMA.md dan 02_TUGAS_ARSEL.md.
Tolong kerjakan seluruh porsi tugas Arsel di Modul 6, 7, 8, dan 9:
1. Modul 6: Susun 5 Facts pertama (bahasa natural + kode assertz tanpa titik).
2. Modul 7: Susun 5 Facts Struktur/Fungtor ruas_jalan/4 sesuai Kontrak Bersama + penjelasan singkat perannya untuk graf berbobot KBP.
3. Modul 8: Buat file prolog_kb.pl persis sesuai Kontrak Bersama, uji muat di pyswip, lalu susun Tabel Struktur Argumen 3 Langkah dan Formulasi FOL 5 Rules.
4. Modul 9: Susun Tugas A Bagian 2 (Langkah 2 Unifikasi Body ke Head Rule 1 dengan standardizing apart, Langkah 3 Unifikasi ke 3 Facts, MGU tiap langkah, dan Lesson learnt Tugas A).
Gunakan bahasa Indonesia yang natural seperti tulisan mahasiswa, dan dilarang memakai em-dash, en-dash, serta titik koma (;).
```

---

## Checklist Selesai (Arsel)
- [ ] Modul 6: Facts 1-5 (natural + kode `assertz`) dikirim ke Kemal.
- [ ] Modul 7: 5 Facts Struktur `ruas_jalan/4` + penjelasan dikirim ke Richard.
- [ ] Modul 8: `prolog_kb.pl` identik dengan kontrak & teruji di SWI-Prolog + Tabel 3 Langkah + FOL 5 Rules selesai.
- [ ] Modul 9: Langkah 2 & 3 Unifikasi Body/Facts + MGU + Lesson learnt dikirim ke Afzal.
- [ ] Seluruh teks bebas em-dash, en-dash, dan `;`.
