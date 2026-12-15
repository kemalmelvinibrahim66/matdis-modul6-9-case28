# 03 - PANDUAN TUGAS: RICHARD (MODUL 6, 7, 8)

> **File Referensi Wajib:** Baca `00_KONTRAK_BERSAMA.md` terlebih dahulu sebelum mengerjakan.
> **Peran:** Pemilik utuh **Task03b Modul 6**, **Tugas B Modul 7**, dan **Tugas B Tahap 4 (Streamlit) Modul 8** + Koordinator Gabung Modul 7.
> **Bisa langsung dikerjakan paralel** tanpa menunggu anggota lain karena semua simbol sudah dikunci di Kontrak Bersama.

---

## Ringkasan Porsi Tugas Richard (3 Sub-Task Utuh)

| Modul | Sub-Task Utuh yang Dipegang Richard | Deliverable |
| :--- | :--- | :--- |
| **Modul 6** | **Task03b utuh (3 Rules Proposisional + Lesson learnt)** | Kode `assertz` 3 Rules proposisional + penjelasan implikasi + Lesson learnt Rules |
| **Modul 7** | **Tugas B utuh (3 Rules Relasional 2-Variabel)** + Gabung Modul 7 | Kode 3 Rules + gabung `modul7/Task_Kelompok_Modul7.py` + uji query multipel solusi + screenshot |
| **Modul 8** | **Tugas B — Tahap 4 utuh (Aplikasi UI Streamlit)** | `modul8/app_inferensi_streamlit.py` (fix path & bug `[{}]`) + 3 Screenshot wajib di `modul8/screenshots/` |

*(Richard tidak pegang Modul 9 agar fokus penuh pada implementasi Python & Streamlit di Modul 6-8.)*

---

## Detail Pekerjaan per Modul

### 1. Modul 6 — Task03b Utuh (3 Rules Proposisional + Lesson Learnt)
- Implementasikan 3 Rules resmi dari `00_KONTRAK_BERSAMA.md` (bungkus dalam `(...)`, tanpa titik `.`):
  ```python
  prolog.assertz("(disrupsi_mst_malam :- gate_1_ditutup_malam, gate_1_masuk_mst_siang)")
  prolog.assertz("(butuh_subtree_repair :- disrupsi_mst_malam, mst_terpecah_3_komponen, tersedia_jalur_arteri)")
  prolog.assertz("(butuh_tie_break_deterministik :- terdapat_bobot_kembar, node_0_pos_komando)")
  ```
- Tulis penjelasan singkat masing-masing rule dalam bahasa natural + **Lesson learnt Task03_Implementasi Rules**.
- Setor ke `modul6/` untuk digabung Kemal.

### 2. Modul 7 — Tugas B Utuh (3 Rules Relasional 2-Variabel) + Koordinator Gabung M7
- Implementasikan 3 Rules relasional resmi (WAJIB pakai raw string `r"..."` untuk `X \= Y`):
  ```python
  prolog.assertz("(perlu_pengganti(X, Y) :- status_portal(X, tertutup), bagian_mst_siang(X, ya), jalur_alternatif(X, Y))")
  prolog.assertz("(lebih_pendek(X, Y) :- ruas_jalan(X, _, panjang(P1), _), ruas_jalan(Y, _, panjang(P2), _), P1 < P2)")
  prolog.assertz(r"(ruas_terhubung_node(X, Y) :- ruas_jalan(X, ujung(_, N), _, _), ruas_jalan(Y, ujung(_, N), _, _), X \= Y)")
  ```
- Gabungkan dengan 10+ Facts FOL (Kemal) menjadi `modul7/Task_Kelompok_Modul7.py`, jalankan query ketiga rule untuk membuktikan multipel solusi:
  - `perlu_pengganti(X, Y)` -> `[('gate_1', 'ruas_n05_n06'), ('gate_2', 'ruas_n08_n10')]`
  - `lebih_pendek(gate_1, ruas_n05_n06)` -> `True`
  - `ruas_terhubung_node(X, Y)` -> pasangan ruas yang berbagi simpul ujung (misal `gate_1` dan `ruas_n05_n06` di `n06`).
- Gabungkan juga Tugas C (3 Analisis HOTS dari Afzal) ke `modul7/laporan_modul7.md`.

### 3. Modul 8 — Tugas B Tahap 4 Utuh (UI Streamlit + 3 Screenshot)
- Install Streamlit (`pip install -r requirements.txt`).
- Buat `modul8/app_inferensi_streamlit.py` yang memuat `modul8/prolog_kb.pl` (salin persis dari `00_KONTRAK_BERSAMA.md` jika Arsel belum push) dengan **2 perbaikan bug wajib**:
  1. **Path absolut Windows:**
     ```python
     import os
     KB_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "prolog_kb.pl")
     prolog.consult(KB_FILE.replace("\\", "/"))
     ```
  2. **Fix dict kosong `[{}]` di `run_query(query)`** agar query `wajib_subtree_repair(gate_1)` menampilkan `"Kesimpulan: VALID. Proposisi terbukti benar (True)."` dan bukan hasil kosong.
- Pasang 5 tombol inferensi resmi dari `00_KONTRAK_BERSAMA.md`.
- Jalankan `streamlit run modul8/app_inferensi_streamlit.py` dan simpan **3 Screenshot WAJIB** di `modul8/screenshots/`:
  1. `01_tampilan_kb.png` — Tampilan umum Knowledge Base (`prolog_kb.pl`).
  2. `02_inferensi_3_langkah.png` — Bukti pengujian **Inferensi 3 (`wajib_subtree_repair(gate_1)`)**.
  3. `03_query_kustom.png` — Bukti pengujian **Query Kustom (`alihkan_patroli(X, Y)`)**.
- Setor ke `modul8/` untuk digabung Arsel.

---

## Prompt Siap Pakai untuk AI Richard
```text
Baca file koordinasi/00_KONTRAK_BERSAMA.md dan koordinasi/03_TUGAS_RICHARD.md.
Tolong kerjakan seluruh porsi tugas Richard (3 sub-task utuh):
1. Modul 6 (Task03b utuh): Susun kode 3 Rules proposisional, penjelasan implikasi, dan Lesson learnt Rules.
2. Modul 7 (Tugas B utuh): Buat dan jalankan modul7/Task_Kelompok_Modul7.py (menggabungkan 10+ Facts FOL dan 3 Rules 2-variabel dari Kontrak Bersama, pakai raw string untuk X \= Y), pastikan semua query keluar sesuai ekspektasi.
3. Modul 8 (Tugas B Tahap 4 utuh): Buat modul8/app_inferensi_streamlit.py dengan 5 inferensi resmi dari Kontrak Bersama, lengkap dengan fix path Windows (forward slash) dan fix bug dict kosong [{}] di run_query(). Uji juga 5 query + query kustom alihkan_patroli(X, Y).
Gunakan bahasa Indonesia yang natural seperti tulisan mahasiswa, dan dilarang memakai em-dash, en-dash, serta titik koma (;).
```

---

## Checklist Selesai (Richard)
- [ ] Modul 6: 3 Rules + penjelasan + Lesson learnt disetor ke `modul6/`.
- [ ] Modul 7: `modul7/Task_Kelompok_Modul7.py` jalan tanpa error + output query lengkap.
- [ ] Modul 8: `modul8/app_inferensi_streamlit.py` jalan lancar + 3 Screenshot tersimpan di `modul8/screenshots/`.
- [ ] Seluruh teks bebas em-dash, en-dash, dan `;`.
