# 01 - PANDUAN TUGAS: KEMAL (MODUL 6, 7, 8)

> **File Referensi Wajib:** Baca `00_KONTRAK_BERSAMA.md` terlebih dahulu sebelum mengerjakan.
> **Peran:** Pemilik utuh **Task02 Modul 6**, **Tugas A Modul 7**, dan **Tugas A Modul 8** + Koordinator Gabung Modul 6.
> **Catatan Dosen:** Pastikan ada fakta/uji pembanding yang bernilai **`False`** (tidak semua `True`) sesuai `00_KONTRAK_BERSAMA.md`.

---

## Ringkasan Porsi Tugas Kemal (3 Sub-Task Utuh)

| Modul | Sub-Task Utuh yang Dipegang Kemal | Deliverable |
| :--- | :--- | :--- |
| **Modul 6** | **Task02 (Definisi Isu & Fishbone)** + Gabung Modul 6 | Narasi isu KBP 6M + gambar `assets/fishbone_kbp_kasus_28_final.png` + gabung `modul6/Task_Kelompok_Modul6.py` |
| **Modul 7** | **Tugas A utuh (Facts FOL + Pembanding `False`)** | Facts Predikat n-ary (termasuk `terbuka`/`tidak`) + 5 Facts Struktur/Fungtor `ruas_jalan/4` + tabel Proposisi vs FOL |
| **Modul 8** | **Tugas A utuh (Hoax Pemilu 3-Langkah)** | File `modul8/TugasA_Hoax.py` (uji `akun1` = `True` & akun pembanding `akun2` = `False`) + FOL + analisis |

---

## Detail Pekerjaan per Modul

### 1. Modul 6 — Task02 (Definisi Isu & Fishbone) + Koordinator Gabung M6
- Tulis narasi Definisi Isu Kontemporer: **Penutupan Portal Siskamling (Minimum Spanning Tree) - Disrupsi Konektivitas Jaringan Patroli Malam Zona Inti Kota Baru Parahyangan (KBP)**.
- Gunakan gambar `assets/fishbone_kbp_kasus_28_final.png`.
- Ringkas 6 cabang Fishbone (26 simpul aktif, 36 sisi, Gate 1 `n04-n06` 115 m, Gate 2 `n08-n16` 240 m, jam malam 23.00-05.00 WIB, MST siang 5.175 m pecah jadi 3 komponen 19+6+1 node, lalu disambung ulang menjadi 5.440 m via `n05-n06` 355 m dan `n08-n10` 265 m; sementara penutupan sisi non-MST tidak memutus MST).
- Gabungkan hasil Arsel (10 Facts), Richard (3 Rules), dan Afzal (3 Queries `True` & `False`) menjadi `modul6/Task_Kelompok_Modul6.py` & `modul6/laporan_modul6.md`, lalu verifikasi jalan tanpa error.

### 2. Modul 7 — Tugas A Utuh (Facts Predikat n-ary + 5 Facts Struktur/Fungtor)
- **Bagian 1 (Predikat n-ary — sertakan fakta pembanding `terbuka`/`tidak` agar ada kasus `False`):**
  ```python
  prolog.assertz("status_portal(gate_1, tertutup)")
  prolog.assertz("status_portal(gate_2, tertutup)")
  prolog.assertz("status_portal(ruas_n05_n06, terbuka)")
  prolog.assertz("bagian_mst_siang(gate_1, ya)")
  prolog.assertz("bagian_mst_siang(gate_2, ya)")
  prolog.assertz("bagian_mst_siang(ruas_n05_n06, tidak)")
  prolog.assertz("jalur_alternatif(gate_1, ruas_n05_n06)")
  prolog.assertz("jalur_alternatif(gate_2, ruas_n08_n10)")
  ```
- **Bagian 2 (5 Facts Struktur/Fungtor untuk graf berbobot):**
  ```python
  prolog.assertz("ruas_jalan(gate_1, ujung(n04, n06), panjang(115), tipe(shortcut))")
  prolog.assertz("ruas_jalan(gate_2, ujung(n08, n16), panjang(240), tipe(shortcut))")
  prolog.assertz("ruas_jalan(ruas_n05_n06, ujung(n05, n06), panjang(355), tipe(arteri))")
  prolog.assertz("ruas_jalan(ruas_n08_n10, ujung(n08, n10), panjang(265), tipe(arteri))")
  prolog.assertz("ruas_jalan(ruas_n09_n10, ujung(n09, n10), panjang(210), tipe(tie_break))")
  ```
- Sertakan tabel perbandingan **Proposisi (Modul 6)** vs **FOL (Modul 7)** dan jelaskan peran fakta pembanding (`ruas_n05_n06`) serta fungtor `ujung/2`, `panjang/1`, `tipe/1`.
- Setor ke `modul7/` untuk digabung Richard.

### 3. Modul 8 — Tugas A Utuh (Validitas Kebijakan Hoax Pemilu - Rantai 3 Langkah)
- Buat file `modul8/TugasA_Hoax.py` (tanpa titik `.` di `assertz`, bungkus rule `:-` dalam `(...)`):
  - Premis 1: `∀x (Anonim(x) → SulitDilacak(x))` -> `prolog.assertz("(sulit_dilacak(X) :- anonim(X))")`
  - Premis 2: `∀x (SebarHoax(x) → Anonim(x))` -> `prolog.assertz("(anonim(X) :- sebar_hoax(X))")`
  - Premis 3: `∀x (SulitDilacak(x) → SulitDiberantas(x))` -> `prolog.assertz("(sulit_diberantas(X) :- sulit_dilacak(X))")`
  - Fakta: `prolog.assertz("sebar_hoax(akun1)")`
  - Query 1 (`True`): `list(prolog.query("sulit_diberantas(akun1)"))` -> `True`.
  - Query 2 (`False` pembanding): `list(prolog.query("sulit_diberantas(akun2)"))` -> `False` (karena tidak ada fakta `sebar_hoax(akun2)` di KB).
- Susun Formulasi FOL, bukti output (+ screenshot), dan analisis rantai penalaran 3 langkah (*Hypothetical Syllogism* + *Modus Ponens*).
- Setor ke `modul8/` untuk digabung Arsel.

---

## Prompt Siap Pakai untuk AI Kemal
```text
Baca file koordinasi/00_KONTRAK_BERSAMA.md dan koordinasi/01_TUGAS_KEMAL.md.
Tolong kerjakan seluruh porsi tugas Kemal (3 sub-task utuh):
1. Modul 6 (Task02): Susun narasi Definisi Isu KBP Kasus 28 berdasarkan Fishbone 6M.
2. Modul 7 (Tugas A utuh): Susun kode Facts predikat n-ary (termasuk pembanding ruas_n05_n06 berstatus terbuka/tidak), 5 Facts Struktur/Fungtor ruas_jalan/4 sesuai Kontrak Bersama, tabel perbandingan Proposisi vs FOL, dan penjelasan fungtor untuk graf berbobot.
3. Modul 8 (Tugas A utuh): Buat dan jalankan modul8/TugasA_Hoax.py (verifikasi sulit_diberantas(akun1) = True dan pembanding sulit_diberantas(akun2) = False), lalu susun Formulasi FOL dan analisis rantai 3 langkahnya.
Gunakan bahasa Indonesia yang natural seperti tulisan mahasiswa, dan dilarang memakai em-dash, en-dash, serta titik koma (;).
```

---

## Checklist Selesai (Kemal)
- [ ] Modul 6: Narasi Task02 selesai & siap digabung dengan Arsel, Richard, Afzal.
- [ ] Modul 7: Tugas A utuh (Facts n-ary termasuk pembanding + 5 Struktur + tabel) disetor ke `modul7/`.
- [ ] Modul 8: `modul8/TugasA_Hoax.py` berjalan (`akun1` = `True`, `akun2` = `False`) + teks Tugas A disetor ke `modul8/`.
- [ ] Seluruh teks bebas em-dash, en-dash, dan `;`.
