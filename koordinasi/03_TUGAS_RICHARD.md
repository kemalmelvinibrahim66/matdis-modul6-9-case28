# 03 - PANDUAN TUGAS LINTAS MODUL: RICHARD

> **File Referensi Wajib:** Baca `00_KONTRAK_BERSAMA.md` terlebih dahulu sebelum mengerjakan.
> **Peran:** Kontributor di **Modul 6, 7, 8, dan 9** + Koordinator Gabung Modul 7.
> **Bisa langsung dikerjakan paralel** tanpa menunggu anggota lain karena semua simbol dan skema sudah dikunci di Kontrak Bersama.

---

## Ringkasan Porsi Tugas Richard (4 Modul)

| Modul | Bagian yang Dikerjakan Richard | Deliverable |
| :--- | :--- | :--- |
| **Modul 6** | **Task03a (Facts 6-10) & Task03b (3 Rules Proposisional)** | 5 akar masalah kedua (natural + `assertz`) + 3 Rules proposisional + Lesson learnt Rules |
| **Modul 7** | **Tugas B (3 Rules Relasional 2-Variabel)** + Gabung Modul 7 | Kode 3 Rules + uji query multipel solusi + gabung `Task_Kelompok_Modul7.py` + screenshot |
| **Modul 8** | **Tugas B — Tahap 4 (Aplikasi UI Streamlit)** | `app_inferensi_streamlit.py` (dengan fix path & bug `[{}]`) + 3 Screenshot wajib |
| **Modul 9** | **Tugas B — Bagian 1 (Konversi Clausal Form / CNF & Negasi Goal)** | Konversi Rule 1, Rule 2, 3 Facts ke `C1`-`C5` beserta langkah ekuivalensi + `C6` (Negasi Goal) |

---

## Detail Pekerjaan per Modul

### 1. Modul 6 — Task03a (Facts 6-10) & Task03b (3 Rules Proposisional)
- Tulis 5 akar masalah kedua dalam bahasa natural + `prolog.assertz(...)` (tanpa titik `.`):
  6. `jalur_terhalang_danau` — Keberadaan danau dan aliran air di sisi barat, timur, dan selatan membatasi penarikan sisi hanya di jalur darat.
  7. `tersedia_jalur_arteri` — Ruas Boulevard Tengah dan Jl. Guru Gantangan tersedia sebagai jalur arteri alternatif non-bridge antar-kluster.
  8. `node_0_pos_komando` — Node 0 di Gerbang Utara Jl. Gelap Nyawang menjadi pusat pemantauan konektivitas jaringan patroli.
  9. `terdapat_bobot_kembar` — Sisi N09-N10 dan N09-N11 pada siklus segitiga memiliki bobot identik sebesar 210 meter.
  10. `node_04_derajat_satu` — Penutupan Gate 1 membuat simpul N04 hanya berderajat satu dan menjadikan ruas N03-N04 sebagai bridge baru.
- Implementasikan 3 Rules resmi (bungkus dalam kurung `(...)`, tanpa titik `.`):
  ```python
  prolog.assertz("(disrupsi_mst_malam :- gate_1_ditutup_malam, gate_1_masuk_mst_siang)")
  prolog.assertz("(butuh_subtree_repair :- disrupsi_mst_malam, mst_terpecah_3_komponen, tersedia_jalur_arteri)")
  prolog.assertz("(butuh_tie_break_deterministik :- terdapat_bobot_kembar, node_0_pos_komando)")
  ```
- Tulis penjelasan singkat tiap rule + **Lesson learnt Task03_Implementasi Rules**, lalu kirim ke Kemal (Penggabung Modul 6).

### 2. Modul 7 — Tugas B (3 Rules Relasional 2-Variabel) + Penggabung Modul 7
- Implementasikan 3 Rules relasional resmi (WAJIB pakai raw string `r"..."` untuk `X \= Y`):
  ```python
  prolog.assertz("(perlu_pengganti(X, Y) :- status_portal(X, tertutup), bagian_mst_siang(X, ya), jalur_alternatif(X, Y))")
  prolog.assertz("(lebih_pendek(X, Y) :- ruas_jalan(X, _, panjang(P1), _), ruas_jalan(Y, _, panjang(P2), _), P1 < P2)")
  prolog.assertz(r"(ruas_terhubung_node(X, Y) :- ruas_jalan(X, ujung(_, N), _, _), ruas_jalan(Y, ujung(_, N), _, _), X \= Y)")
  ```
- Gabungkan dengan 5 Facts n-ary (Kemal) dan 5 Facts Struktur (Arsel) menjadi `Task_Kelompok_Modul7.py`, jalankan query ketiga rule untuk membuktikan multipel solusi:
  - `perlu_pengganti(X, Y)` -> `[('gate_1', 'ruas_n05_n06'), ('gate_2', 'ruas_n08_n10')]`
  - `lebih_pendek(gate_1, ruas_n05_n06)` -> `True`
  - `ruas_terhubung_node(X, Y)` -> pasangan ruas yang berbagi simpul ujung (misal `gate_1` dan `ruas_n05_n06` di `n06`).
- Gabungkan juga Tugas C dari Afzal untuk paket final Modul 7.

### 3. Modul 8 — Tugas B Tahap 4 (UI Streamlit + 3 Screenshot)
- Install Streamlit (`pip install streamlit`) jika belum terpasang.
- Buat `app_inferensi_streamlit.py` yang memuat `prolog_kb.pl` (salin persis dari `00_KONTRAK_BERSAMA.md` jika Arsel belum mengirim file fisiknya) dengan **2 perbaikan bug wajib**:
  1. **Path absolut Windows:**
     ```python
     import os
     KB_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "prolog_kb.pl")
     prolog.consult(KB_FILE.replace("\\", "/"))
     ```
  2. **Fix dict kosong `[{}]` di `run_query(query)`** agar query `wajib_subtree_repair(gate_1)` menampilkan `"Kesimpulan: VALID. Proposisi terbukti benar (True)."` dan bukan hasil kosong.
- Pasang 5 tombol inferensi resmi dari `00_KONTRAK_BERSAMA.md`.
- Jalankan `streamlit run app_inferensi_streamlit.py` dan ambil **3 Screenshot WAJIB**:
  1. Tampilan umum Knowledge Base (`prolog_kb.pl`).
  2. Bukti pengujian **Inferensi 3 (`wajib_subtree_repair(gate_1)`)** (rantai 3 langkah).
  3. Bukti pengujian **Query Kustom** (`alihkan_patroli(X, Y)`).
- Kirim `app_inferensi_streamlit.py` + 3 screenshot ke Arsel (Penggabung Modul 8).

### 4. Modul 9 — Tugas B Bagian 1 (Konversi Clausal Form / CNF & Negasi Goal)
- Tunjukkan langkah konversi implikasi `(A ∧ B) → C` menjadi `¬(A ∧ B) ∨ C` = `¬A ∨ ¬B ∨ C` (hukum implikasi + De Morgan):
  - **C1 (dari Rule 1):** `¬ditutup_jam_malam(X) ∨ ¬termasuk_mst_siang(X) ∨ jalur_mst_terputus(X)`
  - **C2 (dari Rule 2):** `¬jalur_mst_terputus(X) ∨ ¬portal_sekunder(X) ∨ komponen_terpisah(X)`
  - **C3 (Fact 1):** `ditutup_jam_malam(gate_1)`
  - **C4 (Fact 2):** `termasuk_mst_siang(gate_1)`
  - **C5 (Fact 3):** `portal_sekunder(gate_1)`
- Tambahkan **Langkah a (Negasi Goal)** untuk pembuktian lewat sangkalan:
  - **C6 (Negasi Goal):** `¬komponen_terpisah(gate_1)`
- Kirim hasil ke Afzal (Penggabung Modul 9) untuk disambung dengan 5 langkah Resolusi.

---

## Prompt Siap Pakai untuk AI Richard
```text
Baca file 00_KONTRAK_BERSAMA.md dan 03_TUGAS_RICHARD.md.
Tolong kerjakan seluruh porsi tugas Richard di Modul 6, 7, 8, dan 9:
1. Modul 6: Susun Facts 6-10 (natural + assertz) serta 3 Rules proposisional + Lesson learnt Rules.
2. Modul 7: Buat dan jalankan Task_Kelompok_Modul7.py (menggabungkan Facts n-ary, Facts Struktur, dan 3 Rules 2-variabel dari Kontrak Bersama, pakai raw string untuk X \= Y), pastikan semua query keluar sesuai ekspektasi.
3. Modul 8: Buat app_inferensi_streamlit.py dengan 5 inferensi resmi dari Kontrak Bersama, lengkap dengan fix path Windows (forward slash) dan fix bug dict kosong [{}] di run_query(). Uji juga 5 query + query kustom alihkan_patroli(X, Y).
4. Modul 9: Susun Tugas B Bagian 1 (langkah konversi Rule 1, Rule 2, dan 3 Facts ke Clausal Form CNF C1-C5 serta penambahan Negasi Goal C6).
Gunakan bahasa Indonesia yang natural seperti tulisan mahasiswa, dan dilarang memakai em-dash, en-dash, serta titik koma (;).
```

---

## Checklist Selesai (Richard)
- [ ] Modul 6: Facts 6-10 + 3 Rules + Lesson learnt dikirim ke Kemal.
- [ ] Modul 7: `Task_Kelompok_Modul7.py` jalan tanpa error + output query lengkap.
- [ ] Modul 8: `app_inferensi_streamlit.py` jalan lancar + 3 Screenshot Streamlit dikirim ke Arsel.
- [ ] Modul 9: Konversi CNF (`C1`-`C5`) + Negasi Goal (`C6`) dikirim ke Afzal.
- [ ] Seluruh teks bebas em-dash, en-dash, dan `;`.
