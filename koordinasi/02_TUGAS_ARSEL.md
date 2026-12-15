# 02 - PANDUAN TUGAS: ARSEL (MODUL 6, 8, 9)

> **File Referensi Wajib:** Baca `00_KONTRAK_BERSAMA.md` terlebih dahulu sebelum mengerjakan.
> **Peran:** Pemilik utuh **Task03a Modul 6**, **Tugas B Tahap 1-2 Modul 8**, dan **Tugas A Modul 9** + Koordinator Gabung Modul 8.
> **Bisa langsung dikerjakan paralel** tanpa menunggu anggota lain karena semua simbol sudah dikunci di Kontrak Bersama.

---

## Ringkasan Porsi Tugas Arsel (3 Sub-Task Utuh)

| Modul | Sub-Task Utuh yang Dipegang Arsel | Deliverable |
| :--- | :--- | :--- |
| **Modul 6** | **Task03a utuh (Semua 10 Facts Proposisional)** | 10 akar masalah dalam bahasa natural + kode `prolog.assertz(...)` untuk seluruh 10 Facts |
| **Modul 8** | **Tugas B — Tahap 1 & 2 utuh (`prolog_kb.pl` & FOL)** + Gabung Modul 8 | File `modul8/prolog_kb.pl` resmi, Tabel Struktur Argumen 3 Langkah, & Formulasi FOL 5 Rules |
| **Modul 9** | **Tugas A utuh (Analisis Rantai Unifikasi 2 Langkah)** | Rule 2 langkah + Langkah 1 (Goal), Langkah 2 (Body ke Rule 1), Langkah 3 (3 Facts) + semua MGU + Lesson learnt |

*(Arsel tidak pegang Modul 7 agar beban seimbang dengan Kemal & Richard.)*

---

## Detail Pekerjaan per Modul

### 1. Modul 6 — Task03a Utuh (10 Facts Proposisional)
- Tulis seluruh **10 akar masalah** dari Fishbone Kasus 28 dalam bahasa natural + kode `prolog.assertz(...)` (tanpa titik `.` di akhir string) persis sesuai daftar di `00_KONTRAK_BERSAMA.md` Bagian 4 (Modul 6):
  1. `gate_1_ditutup_malam`
  2. `gate_2_ditutup_malam`
  3. `gate_1_masuk_mst_siang`
  4. `gate_2_masuk_mst_siang`
  5. `mst_terpecah_3_komponen`
  6. `jalur_terhalang_danau`
  7. `tersedia_jalur_arteri`
  8. `node_0_pos_komando`
  9. `terdapat_bobot_kembar`
  10. `node_04_derajat_satu`
- Setor ke `modul6/` untuk digabung Kemal.

### 2. Modul 8 — Tugas B Tahap 1 & 2 Utuh (`prolog_kb.pl` & FOL) + Koordinator Gabung M8
- Buat file `modul8/prolog_kb.pl` **persis sama** dengan blok Prolog di `00_KONTRAK_BERSAMA.md` Bagian 4 (Modul 8) — 10 Facts dan 5 Rules, lalu uji muat di `pyswip`.
- Susun **Tabel Struktur Argumen 3 Langkah** (`Table 3` di `.docx` Modul 8):
  - Premis 1: `∀x ((DitutupJamMalam(x) ∧ TermasukMstSiang(x)) → JalurMstTerputus(x))`
  - Premis 2: `∀x ((JalurMstTerputus(x) ∧ PortalSekunder(x)) → KomponenTerpisah(x))`
  - Premis 3: `∀x ((KomponenTerpisah(x) ∧ ∃y MemilikiPengganti(x, y)) → WajibSubtreeRepair(x))`
  - Fakta Spesifik: `DitutupJamMalam(gate_1)`, `TermasukMstSiang(gate_1)`, `PortalSekunder(gate_1)`, `MemilikiPengganti(gate_1, ruas_n05_n06)`
  - Kesimpulan Logis: `WajibSubtreeRepair(gate_1)`
- Susun **Formulasi FOL lengkap untuk kelima Rules** (`jalur_mst_terputus`, `komponen_terpisah`, `wajib_subtree_repair`, `cut_edge_layak`, `alihkan_patroli`) memakai notasi `∀`, `→`, `∧`.
- Gabungkan hasil Kemal (Tugas A), Richard (Streamlit + 3 SS), dan Afzal (Analisis 5 Inferensi) ke `modul8/laporan_modul8.md`.

### 3. Modul 9 — Tugas A Utuh (Analisis Rantai Unifikasi 2 Langkah)
Target resmi dari `prolog_kb.pl` Modul 8:
- **Rule 1:** `jalur_mst_terputus(X) :- ditutup_jam_malam(X), termasuk_mst_siang(X).`
- **Rule 2:** `komponen_terpisah(X) :- jalur_mst_terputus(X), portal_sekunder(X).`
- **Facts:** `ditutup_jam_malam(gate_1).`, `termasuk_mst_siang(gate_1).`, `portal_sekunder(gate_1).`
- **Goal:** `?- komponen_terpisah(gate_1).`

Jabarkan secara utuh dan runtut:
1. **Langkah 1 (Unifikasi Goal dengan Head Rule 2):**
   - Cocokkan `komponen_terpisah(gate_1)` dengan `komponen_terpisah(X)` -> **MGU 1:** `{ X / gate_1 }`.
   - Sub-goal baru: `jalur_mst_terputus(gate_1)` dan `portal_sekunder(gate_1)`.
2. **Langkah 2 (Unifikasi Sub-goal 1 dengan Head Rule 1):**
   - Rename variabel Rule 1 jadi `Y` (*standardizing apart*): `jalur_mst_terputus(Y) :- ditutup_jam_malam(Y), termasuk_mst_siang(Y).`
   - Cocokkan `jalur_mst_terputus(gate_1)` dengan `jalur_mst_terputus(Y)` -> **MGU 2:** `{ Y / gate_1 }`.
   - Sub-goal baru: `ditutup_jam_malam(gate_1)` dan `termasuk_mst_siang(gate_1)`.
3. **Langkah 3 (Unifikasi Body dengan 3 Facts di KB):**
   - `ditutup_jam_malam(gate_1)` cocok dengan Fact 1 -> MGU `{}`.
   - `termasuk_mst_siang(gate_1)` cocok dengan Fact 2 -> MGU `{}`.
   - `portal_sekunder(gate_1)` cocok dengan Fact 3 -> MGU `{}`.
4. **Kesimpulan + Lesson learnt Tugas A**, lalu setor ke `modul9/` untuk digabung Afzal.

---

## Prompt Siap Pakai untuk AI Arsel
```text
Baca file koordinasi/00_KONTRAK_BERSAMA.md dan koordinasi/02_TUGAS_ARSEL.md.
Tolong kerjakan seluruh porsi tugas Arsel (3 sub-task utuh):
1. Modul 6 (Task03a utuh): Susun 10 Facts proposisional lengkap (bahasa natural + kode assertz tanpa titik) sesuai Kontrak Bersama.
2. Modul 8 (Tugas B Tahap 1 & 2 utuh): Buat modul8/prolog_kb.pl persis sesuai Kontrak Bersama, uji muat di pyswip, lalu susun Tabel Struktur Argumen 3 Langkah dan Formulasi FOL 5 Rules.
3. Modul 9 (Tugas A utuh): Susun Analisis Rantai Unifikasi 2 Langkah lengkap (sajikan Rule & Facts, Langkah 1 Unifikasi Goal, Langkah 2 Unifikasi Body ke Rule 1 dengan standardizing apart, Langkah 3 Unifikasi ke 3 Facts, semua MGU, dan Lesson learnt).
Gunakan bahasa Indonesia yang natural seperti tulisan mahasiswa, dan dilarang memakai em-dash, en-dash, serta titik koma (;).
```

---

## Checklist Selesai (Arsel)
- [ ] Modul 6: 10 Facts utuh (natural + kode `assertz`) disetor ke `modul6/`.
- [ ] Modul 8: `modul8/prolog_kb.pl` identik dengan kontrak & teruji + Tabel 3 Langkah + FOL 5 Rules selesai.
- [ ] Modul 9: Tugas A utuh (Unifikasi 2 Langkah + MGU + Lesson learnt) disetor ke `modul9/`.
- [ ] Seluruh teks bebas em-dash, en-dash, dan `;`.
