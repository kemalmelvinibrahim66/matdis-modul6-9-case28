# 02 - PANDUAN TUGAS: ARSEL (MODUL 6, 8, 9)

> **File Referensi Wajib:** Baca `00_KONTRAK_BERSAMA.md` terlebih dahulu sebelum mengerjakan.
> **Peran:** Pemilik utuh **Task03a Modul 6**, **Tugas B Tahap 1-2 Modul 8**, dan **Tugas A Modul 9** + Koordinator Gabung Modul 8.
> **Catatan Dosen:** Pastikan `prolog_kb.pl` menyertakan fakta pembanding `ruas_non_mst_barat`, `ruas_lintas_danau`, dan rule negasi `\+` sesuai `00_KONTRAK_BERSAMA.md` agar tidak semua query bernilai `True`.

---

## Ringkasan Porsi Tugas Arsel (3 Sub-Task Utuh)

| Modul | Sub-Task Utuh yang Dipegang Arsel | Deliverable |
| :--- | :--- | :--- |
| **Modul 6** | **Task03a utuh (Semua 10 Facts Proposisional + catatan CWA)** | 10 akar masalah (bahasa natural + `assertz`) + catatan fakta tidak di-assertz bernilai `False` |
| **Modul 8** | **Tugas B — Tahap 1 & 2 utuh (`prolog_kb.pl` & FOL)** + Gabung Modul 8 | File `modul8/prolog_kb.pl` (13 Facts + 6 Rules termasuk `\+`), Tabel 3 Langkah, & Formulasi FOL |
| **Modul 9** | **Tugas A utuh (Analisis Rantai Unifikasi 2 Langkah)** | Unifikasi `gate_1` (berhasil + MGU) + catatan pembanding `ruas_non_mst_barat` (gagal/`False`) + Lesson learnt |

---

## Detail Pekerjaan per Modul

### 1. Modul 6 — Task03a Utuh (10 Facts Proposisional)
- Tulis seluruh **10 akar masalah** dari Fishbone Kasus 28 dalam bahasa natural + kode `prolog.assertz(...)` (tanpa titik `.`) persis sesuai `00_KONTRAK_BERSAMA.md` Bagian 4 (Modul 6):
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
- Tambahkan catatan singkat mengenai **Closed World Assumption**: fakta kondisi ideal seperti `gate_1_terbuka_malam` sengaja tidak dimasukkan ke KB sehingga otomatis bernilai **`False`** pada jam malam.
- Setor ke `modul6/` untuk digabung Kemal.

### 2. Modul 8 — Tugas B Tahap 1 & 2 Utuh (`prolog_kb.pl` & FOL) + Koordinator Gabung M8
- Buat file `modul8/prolog_kb.pl` **persis sama** dengan blok Prolog di `00_KONTRAK_BERSAMA.md` Bagian 4 (Modul 8) — berisi **13 Facts** (termasuk `ruas_non_mst_barat` & `ruas_lintas_danau`) dan **6 Rules** (termasuk Rule 4 dan Rule 6 yang memakai negasi `\+`).
- Susun **Tabel Struktur Argumen 3 Langkah** (`Table 3` di `.docx` Modul 8):
  - Premis 1: `∀x ((DitutupJamMalam(x) ∧ TermasukMstSiang(x)) → JalurMstTerputus(x))`
  - Premis 2: `∀x ((JalurMstTerputus(x) ∧ PortalSekunder(x)) → KomponenTerpisah(x))`
  - Premis 3: `∀x ((KomponenTerpisah(x) ∧ ∃y MemilikiPengganti(x, y)) → WajibSubtreeRepair(x))`
  - Fakta Spesifik: `DitutupJamMalam(gate_1)`, `TermasukMstSiang(gate_1)`, `PortalSekunder(gate_1)`, `MemilikiPengganti(gate_1, ruas_n05_n06)`
  - Kesimpulan Logis: `WajibSubtreeRepair(gate_1)`
- Susun **Formulasi FOL lengkap untuk keenam Rules** (termasuk notasi negasi `¬` untuk `\+ jalur_terhalang_danau(Y)` dan `\+ termasuk_mst_siang(X)`).
- Gabungkan hasil Kemal (Tugas A), Richard (Streamlit + 3 SS), dan Afzal (Analisis 5 Inferensi) ke `modul8/laporan_modul8.md`.

### 3. Modul 9 — Tugas A Utuh (Analisis Rantai Unifikasi 2 Langkah)
Target resmi dari `prolog_kb.pl` Modul 8:
- **Rule 1:** `jalur_mst_terputus(X) :- ditutup_jam_malam(X), termasuk_mst_siang(X).`
- **Rule 2:** `komponen_terpisah(X) :- jalur_mst_terputus(X), portal_sekunder(X).`
- **Facts:** `ditutup_jam_malam(gate_1).`, `termasuk_mst_siang(gate_1).`, `portal_sekunder(gate_1).`
- **Goal Utama:** `?- komponen_terpisah(gate_1).`

Jabarkan secara utuh:
1. **Langkah 1 (Unifikasi Goal dengan Head Rule 2):** `komponen_terpisah(gate_1)` vs `komponen_terpisah(X)` -> **MGU 1:** `{ X / gate_1 }`. Sub-goal: `jalur_mst_terputus(gate_1)`, `portal_sekunder(gate_1)`.
2. **Langkah 2 (Unifikasi Sub-goal 1 dengan Head Rule 1):** Rename variabel Rule 1 jadi `Y` (*standardizing apart*) -> **MGU 2:** `{ Y / gate_1 }`. Sub-goal: `ditutup_jam_malam(gate_1)`, `termasuk_mst_siang(gate_1)`.
3. **Langkah 3 (Unifikasi Body dengan 3 Facts di KB):** Ketiga sub-goal cocok identik -> MGU `{}` -> **`True`**.
4. **Catatan Pembanding (`False`):** Jelaskan singkat bahwa untuk Goal `?- komponen_terpisah(ruas_non_mst_barat).`, Langkah 1 & 2 berhasil mengikat `{ X / ruas_non_mst_barat }`, tetapi Langkah 3 **gagal** saat mencocokkan `termasuk_mst_siang(ruas_non_mst_barat)` karena tidak ada faktanya di KB, sehingga menghasilkan **`False`**.
5. **Lesson learnt Tugas A**, lalu setor ke `modul9/` untuk digabung Afzal.

---

## Prompt Siap Pakai untuk AI Arsel
```text
Baca file koordinasi/00_KONTRAK_BERSAMA.md dan koordinasi/02_TUGAS_ARSEL.md.
Tolong kerjakan seluruh porsi tugas Arsel (3 sub-task utuh):
1. Modul 6 (Task03a utuh): Susun 10 Facts proposisional lengkap (bahasa natural + kode assertz tanpa titik) plus catatan singkat Closed World Assumption (fakta tidak di-assertz bernilai False).
2. Modul 8 (Tugas B Tahap 1 & 2 utuh): Buat modul8/prolog_kb.pl persis sesuai Kontrak Bersama (13 Facts + 6 Rules termasuk negasi \+), uji muat di pyswip, lalu susun Tabel Struktur Argumen 3 Langkah dan Formulasi FOL 6 Rules.
3. Modul 9 (Tugas A utuh): Susun Analisis Rantai Unifikasi 2 Langkah lengkap untuk komponen_terpisah(gate_1) (semua MGU) plus catatan singkat pembanding mengapa komponen_terpisah(ruas_non_mst_barat) gagal unifikasi (False), dan Lesson learnt.
Gunakan bahasa Indonesia yang natural seperti tulisan mahasiswa, dan dilarang memakai em-dash, en-dash, serta titik koma (;).
```

---

## Checklist Selesai (Arsel)
- [ ] Modul 6: 10 Facts utuh + catatan CWA disetor ke `modul6/`.
- [ ] Modul 8: `modul8/prolog_kb.pl` identik dengan kontrak & teruji + Tabel 3 Langkah + FOL 6 Rules selesai.
- [ ] Modul 9: Tugas A utuh (Unifikasi `gate_1` + pembanding `False` + Lesson learnt) disetor ke `modul9/`.
- [ ] Seluruh teks bebas em-dash, en-dash, dan `;`.
