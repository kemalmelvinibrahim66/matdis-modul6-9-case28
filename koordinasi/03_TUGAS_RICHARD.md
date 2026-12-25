# 03 - PANDUAN TUGAS: RICHARD (MODUL 6, 7, 8)

> **File Referensi Wajib:** Baca `00_KONTRAK_BERSAMA.md` terlebih dahulu sebelum mengerjakan.
> **Peran:** Pemilik utuh **Task03b Modul 6**, **Tugas B Modul 7**, dan **Tugas B Tahap 4 (Streamlit) Modul 8** + Koordinator Gabung Modul 7.
> **Catatan Dosen:** Pastikan di Modul 6, 7, dan 8 ada pengujian kondisi **`False`** dan negasi **`\+`** sesuai `00_KONTRAK_BERSAMA.md`.

---

## Ringkasan Porsi Tugas Richard (3 Sub-Task Utuh)

| Modul | Sub-Task Utuh yang Dipegang Richard | Deliverable |
| :--- | :--- | :--- |
| **Modul 6** | **Task03b utuh (3 Rules Proposisional + Lesson learnt)** | 3 Rules (2 kondisi malam `True` + 1 kondisi pembanding `mst_utuh_tanpa_repair` yang `False`) |
| **Modul 7** | **Tugas B utuh (3 Rules Relasional 2-Variabel)** + Gabung Modul 7 | Kode 3 Rules + gabung `modul7/Task_Kelompok_Modul7.py` + uji query `True` & `False` |
| **Modul 8** | **Tugas B — Tahap 4 utuh (Aplikasi UI Streamlit)** | `modul8/app_inferensi_streamlit.py` (5 inferensi `True`, `\+`, `False`) + 3 Screenshot wajib |

---

## Detail Pekerjaan per Modul

### 1. Modul 6 — Task03b Utuh (3 Rules Proposisional + Lesson Learnt)
- Implementasikan 3 Rules resmi dari `00_KONTRAK_BERSAMA.md` (bungkus dalam `(...)`, tanpa titik `.`):
  ```python
  prolog.assertz("(disrupsi_mst_malam :- gate_1_ditutup_malam, gate_1_masuk_mst_siang)")
  prolog.assertz("(butuh_subtree_repair :- disrupsi_mst_malam, mst_terpecah_3_komponen, tersedia_jalur_arteri)")
  prolog.assertz("(mst_utuh_tanpa_repair :- gate_1_terbuka_malam, node_0_pos_komando)")
  ```
- Jelaskan kenapa Rule 3 (`mst_utuh_tanpa_repair`) sengaja dibuat sebagai pembanding: karena `gate_1_terbuka_malam` tidak ada di KB (`False`), rule ini akan menghasilkan `False` saat diuji pada jam malam.
- Tulis **Lesson learnt Task03_Implementasi Rules**, lalu setor ke `modul6/` untuk digabung Kemal.

### 2. Modul 7 — Tugas B Utuh (3 Rules Relasional 2-Variabel) + Koordinator Gabung M7
- Implementasikan 3 Rules relasional resmi (WAJIB pakai raw string `r"..."` untuk `X \= Y`):
  ```python
  prolog.assertz("(perlu_pengganti(X, Y) :- status_portal(X, tertutup), bagian_mst_siang(X, ya), jalur_alternatif(X, Y))")
  prolog.assertz("(lebih_pendek(X, Y) :- ruas_jalan(X, _, panjang(P1), _), ruas_jalan(Y, _, panjang(P2), _), P1 < P2)")
  prolog.assertz(r"(ruas_terhubung_node(X, Y) :- ruas_jalan(X, ujung(_, N), _, _), ruas_jalan(Y, ujung(_, N), _, _), X \= Y)")
  ```
- Gabungkan dengan Facts FOL (Kemal) menjadi `modul7/Task_Kelompok_Modul7.py`, jalankan query campuran **`True` dan `False`**:
  - `perlu_pengganti(X, Y)` -> `[('gate_1', 'ruas_n05_n06'), ('gate_2', 'ruas_n08_n10')]` (`True`)
  - `perlu_pengganti(ruas_n05_n06, Y)` -> `[]` (**`False`** karena terbuka & bukan MST siang)
  - `lebih_pendek(gate_1, ruas_n05_n06)` -> **`True`** (115 < 355)
  - `lebih_pendek(ruas_n05_n06, gate_1)` -> **`False`** (355 tidak < 115)
  - `ruas_terhubung_node(X, Y)` -> pasangan ruas yang berbagi simpul ujung.
- Gabungkan juga Tugas C (3 Analisis HOTS dari Afzal) ke `modul7/laporan_modul7.md`.

### 3. Modul 8 — Tugas B Tahap 4 Utuh (UI Streamlit + 3 Screenshot)
- Install dependensi: `pip install -r requirements.txt`.
- Buat `modul8/app_inferensi_streamlit.py` yang memuat `modul8/prolog_kb.pl` (salin persis dari `00_KONTRAK_BERSAMA.md` jika Arsel belum push) dengan **2 perbaikan bug wajib**:
  1. **Path absolut Windows:**
     ```python
     import os
     KB_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "prolog_kb.pl")
     prolog.consult(KB_FILE.replace("\\", "/"))
     ```
  2. **Fix dict kosong `[{}]` di `run_query(query)`** agar query `wajib_subtree_repair(gate_1)` menampilkan `"Kesimpulan: VALID. Proposisi terbukti benar (True)."` dan bukan hasil kosong.
- Pasang **5 tombol inferensi resmi** dari `00_KONTRAK_BERSAMA.md` (termasuk `tidak_perlu_repair(X)` untuk negasi `\+` dan `wajib_subtree_repair(ruas_non_mst_barat)` untuk hasil **`False`**).
- Jalankan `streamlit run modul8/app_inferensi_streamlit.py` dan simpan **3 Screenshot WAJIB** di `modul8/screenshots/`:
  1. `01_tampilan_kb.png` — Tampilan umum Knowledge Base (`prolog_kb.pl`).
  2. `02_inferensi_3_langkah.png` — Bukti pengujian **Inferensi 2 (`wajib_subtree_repair(gate_1)`)** (dan boleh tampilkan juga hasil `False` untuk `ruas_non_mst_barat`).
  3. `03_query_kustom.png` — Bukti pengujian **Query Kustom (`alihkan_patroli(X, Y)`)**.
- Setor ke `modul8/` untuk digabung Arsel.

---

## Prompt Siap Pakai untuk AI Richard
```text
Baca file koordinasi/00_KONTRAK_BERSAMA.md dan koordinasi/03_TUGAS_RICHARD.md.
Tolong kerjakan seluruh porsi tugas Richard (3 sub-task utuh):
1. Modul 6 (Task03b utuh): Susun kode 3 Rules proposisional (termasuk rule pembanding mst_utuh_tanpa_repair yang bernilai False pada jam malam), penjelasan implikasi, dan Lesson learnt Rules.
2. Modul 7 (Tugas B utuh): Buat dan jalankan modul7/Task_Kelompok_Modul7.py (menggabungkan Facts FOL dan 3 Rules 2-variabel dari Kontrak Bersama, pakai raw string untuk X \= Y), uji query True dan False dan pastikan sesuai ekspektasi.
3. Modul 8 (Tugas B Tahap 4 utuh): Buat modul8/app_inferensi_streamlit.py dengan 5 inferensi resmi (termasuk uji negasi \+ tidak_perlu_repair(X) dan uji False wajib_subtree_repair(ruas_non_mst_barat)), lengkap dengan fix path Windows dan fix bug dict kosong [{}] di run_query().
Gunakan bahasa Indonesia yang natural seperti tulisan mahasiswa, dan dilarang memakai em-dash, en-dash, serta titik koma (;).
```

---

## Checklist Selesai (Richard)
- [ ] Modul 6: 3 Rules (termasuk rule pembanding `False`) + Lesson learnt disetor ke `modul6/`.
- [ ] Modul 7: `modul7/Task_Kelompok_Modul7.py` jalan tanpa error + output query `True` & `False` lengkap.
- [ ] Modul 8: `modul8/app_inferensi_streamlit.py` jalan lancar + 3 Screenshot tersimpan di `modul8/screenshots/`.
- [ ] Seluruh teks bebas em-dash, en-dash, dan `;`.
