# 01 - PANDUAN TUGAS LINTAS MODUL: KEMAL

> **File Referensi Wajib:** Baca `00_KONTRAK_BERSAMA.md` terlebih dahulu sebelum mengerjakan.
> **Peran:** Kontributor di **Modul 6, 7, 8, dan 9** + Koordinator Gabung Modul 6.
> **Bisa langsung dikerjakan paralel** tanpa menunggu anggota lain karena semua simbol dan skema sudah dikunci di Kontrak Bersama.

---

## Ringkasan Porsi Tugas Kemal (4 Modul)

| Modul | Bagian yang Dikerjakan Kemal | Deliverable |
| :--- | :--- | :--- |
| **Modul 6** | **Task02 (Definisi Isu & Fishbone)** + Gabung & cek akhir `Task_Kelompok_Modul6.py` | Teks narasi isu KBP + gambar Fishbone + file final gabungan Modul 6 |
| **Modul 7** | **Tugas A — Bagian 1 (5 Facts Predikat n-ary)** | Potongan kode `assertz` 5+ Facts n-ary + tabel perbandingan Proposisi (M6) vs FOL (M7) |
| **Modul 8** | **Tugas A (Validitas Kebijakan Hoax Pemilu 3-Langkah)** | File `TugasA_Hoax.py` (terverifikasi `True`) + Formulasi FOL + analisis rantai 3 langkah |
| **Modul 9** | **Tugas A — Bagian 1 (Setup Rule 2 Langkah & Unifikasi Goal)** | Penulisan Rule 1, Rule 2, 3 Facts, Goal + Langkah 1 Unifikasi Goal dengan Head Rule 2 + MGU |

---

## Detail Pekerjaan per Modul

### 1. Modul 6 — Task02 (Definisi Isu & Fishbone) + Penggabung Modul 6
- Sebutkan isu kontemporer kelompok: **Penutupan Portal Siskamling (Minimum Spanning Tree) - Disrupsi Konektivitas Jaringan Patroli Malam Zona Inti Kota Baru Parahyangan (KBP)**.
- Tempel gambar `fishbone_kbp_kasus_28_final.png`.
- Narasikan masalah berdasarkan 6M Fishbone (26 simpul aktif, 36 sisi, penutupan Gate 1 `n04-n06` 115 m dan Gate 2 `n08-n16` 240 m pukul 23.00-05.00 WIB memecah MST siang 5.175 m menjadi 3 komponen 19+6+1 node, lalu disambung ulang menjadi 5.440 m via `n05-n06` 355 m dan `n08-n10` 265 m).
- Setelah Arsel (Facts 1-5), Richard (Facts 6-10 + 3 Rules), dan Afzal (3 Queries) selesai, gabungkan menjadi `Task_Kelompok_Modul6.py` dan pastikan berjalan dengan exit code 0.

### 2. Modul 7 — Tugas A Bagian 1 (5 Facts Predikat n-ary)
- Ubah 5 fakta proposisional Modul 6 menjadi predikat n-ary sesuai `00_KONTRAK_BERSAMA.md`:
  ```python
  prolog.assertz("status_portal(gate_1, tertutup)")
  prolog.assertz("status_portal(gate_2, tertutup)")
  prolog.assertz("bagian_mst_siang(gate_1, ya)")
  prolog.assertz("bagian_mst_siang(gate_2, ya)")
  prolog.assertz("jalur_alternatif(gate_1, ruas_n05_n06)")
  prolog.assertz("jalur_alternatif(gate_2, ruas_n08_n10)")
  prolog.assertz("pos_komando(n00, utara_gelap_nyawang)")
  ```
- Buat tabel perbandingan 2 kolom: **Format Proposisi (Modul 6)** vs **Format Predikat n-ary FOL (Modul 7)** beserta penjelasan singkat kenapa predikat n-ary lebih fleksibel.
- Kirim potongan kode + tabel ke Richard (Penggabung Modul 7).

### 3. Modul 8 — Tugas A (Validitas Kebijakan Pemberantasan Hoax - Rantai 3 Langkah)
- Buat file `TugasA_Hoax.py` (ingat: tanpa titik `.` di `assertz`, bungkus rule `:-` dalam tanda kurung `(...)`):
  - Premis 1: `∀x (Anonim(x) → SulitDilacak(x))` -> `prolog.assertz("(sulit_dilacak(X) :- anonim(X))")`
  - Premis 2: `∀x (SebarHoax(x) → Anonim(x))` -> `prolog.assertz("(anonim(X) :- sebar_hoax(X))")`
  - Premis 3: `∀x (SulitDilacak(x) → SulitDiberantas(x))` -> `prolog.assertz("(sulit_diberantas(X) :- sulit_dilacak(X))")`
  - Fakta: `prolog.assertz("sebar_hoax(akun1)")`
  - Query: `list(prolog.query("sulit_diberantas(akun1)"))` -> wajib `True`.
- Tuliskan Formulasi FOL, output eksekusi (+ screenshot), dan analisis rantai penalaran 3 langkah (*Hypothetical Syllogism* + *Modus Ponens*).
- Kirim hasil ke Arsel (Penggabung Modul 8).

### 4. Modul 9 — Tugas A Bagian 1 (Setup Rule 2 Langkah & Unifikasi Goal)
- Sajikan target dari `prolog_kb.pl` Modul 8:
  - **Rule 1:** `jalur_mst_terputus(X) :- ditutup_jam_malam(X), termasuk_mst_siang(X).`
  - **Rule 2:** `komponen_terpisah(X) :- jalur_mst_terputus(X), portal_sekunder(X).`
  - **Facts:** `ditutup_jam_malam(gate_1).`, `termasuk_mst_siang(gate_1).`, `portal_sekunder(gate_1).`
  - **Goal:** `?- komponen_terpisah(gate_1).`
- Jabarkan **Langkah 1 (Unifikasi Goal dengan Head Rule 2)**:
  - `komponen_terpisah(gate_1)` dicocokkan dengan `komponen_terpisah(X)`.
  - Nama predikat dan aritas sama -> **MGU Langkah 1:** `{ X / gate_1 }`.
  - Hasil substitusi pada Body Rule 2 menghasilkan 2 sub-goal baru: `jalur_mst_terputus(gate_1)` dan `portal_sekunder(gate_1)` (yang akan dilanjutkan oleh Arsel di Langkah 2 & 3).
- Kirim hasil ke Afzal (Penggabung Modul 9).

---

## Prompt Siap Pakai untuk AI Kemal
```text
Baca file 00_KONTRAK_BERSAMA.md dan 01_TUGAS_KEMAL.md.
Tolong kerjakan seluruh porsi tugas Kemal di Modul 6, 7, 8, dan 9:
1. Modul 6: Susun narasi Task02 (Definisi Isu KBP Kasus 28 berdasarkan Fishbone 6M).
2. Modul 7: Susun kode 5+ Facts predikat n-ary dan tabel perbandingan Proposisi (M6) vs FOL (M7).
3. Modul 8: Buat dan jalankan TugasA_Hoax.py (verifikasi sulit_diberantas(akun1) = True), lalu susun Formulasi FOL dan analisis rantai inferensi 3 langkahnya.
4. Modul 9: Susun Tugas A Bagian 1 (sajikan Rule 2 langkah & Facts resmi dari kontrak + Langkah 1 Unifikasi Goal dengan Head Rule 2 beserta MGU).
Gunakan bahasa Indonesia yang natural seperti tulisan mahasiswa, dan dilarang memakai em-dash, en-dash, serta titik koma (;).
```

---

## Checklist Selesai (Kemal)
- [ ] Modul 6: Narasi Task02 selesai & file Fishbone siap ditempel.
- [ ] Modul 7: Kode 5+ Facts n-ary & tabel perbandingan dikirim ke Richard.
- [ ] Modul 8: `TugasA_Hoax.py` berjalan (`True`) + laporan Tugas A dikirim ke Arsel.
- [ ] Modul 9: Setup Rule 2 langkah + Langkah 1 Unifikasi Goal & MGU dikirim ke Afzal.
- [ ] Seluruh teks bebas em-dash, en-dash, dan `;`.
