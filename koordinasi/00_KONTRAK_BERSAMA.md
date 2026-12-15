# 00 - KONTRAK BERSAMA KELOMPOK (MODUL 6 - MODUL 9)
## Topik Tugas Besar: Kasus 28 - Penutupan Portal Siskamling (Minimum Spanning Tree) Zona Inti Kota Baru Parahyangan (KBP)

> **PENTING UNTUK ANGGOTA & AI MASING-MASING:**
> File ini adalah **Single Source of Truth (Kontrak Bersama)**. Semua nama konstanta, predikat, struktur/fungtor, fakta, rules, dan angka WAJIB mengikuti dokumen ini agar kontribusi dari **Kemal, Arsel, Richard, dan Afzal** di Modul 6, 7, 8, dan 9 **100% sinkron, bebas error sintaks, dan langsung bisa digabung**.
>
> **Cara pakai untuk AI masing-masing anggota:**
> Upload / paste file `00_KONTRAK_BERSAMA.md` ini bersamaan dengan file tugas pribadi kamu (`01_TUGAS_KEMAL.md` / `02_TUGAS_ARSEL.md` / `03_TUGAS_RICHARD.md` / `04_TUGAS_AFZAL.md`), lalu minta AI mengerjakan porsi kamu di Modul 6 sampai Modul 9 sesuai kontrak.

---

## 1. Matriks Pembagian Tugas Lintas Modul (Semua Anggota Berkontribusi di Tiap Modul!)

Semua anggota berkontribusi di **Modul 6, 7, 8, dan 9**, dan **bisa kerja paralel sekaligus** karena skema data sudah dikunci di kontrak ini:

| Modul | **Kemal** | **Arsel** | **Richard** | **Afzal** |
| :--- | :--- | :--- | :--- | :--- |
| **Modul 6** *(Logika Proposisi)* | **Task02:** Definisi Isu, tempel Fishbone, narasi 6M + gabung & cek akhir `Task_Kelompok_Modul6.py` | **Task03a (Facts 1-5):** Bahasa natural & kode `assertz` 5 akar masalah pertama | **Task03a (Facts 6-10) & Task03b (3 Rules):** 5 akar masalah kedua + 3 Rules proposisional + Lesson learnt Rules | **Task04 (3 Queries & Verifikasi):** 3 Queries + 1 uji negatif, eksekusi terminal, screenshot, & Lesson learnt Inferensi |
| **Modul 7** *(FOL & Struktur)* | **Tugas A (5 Facts Predikat n-ary):** Transformasi 5 proposisi -> Predikat n-ary + tabel perbandingan | **Tugas A (5 Facts Struktur/Fungtor):** Pemodelan 5 `ruas_jalan/4` berbobot meter + validasi angka Tubes | **Tugas B (3 Rules 2-Variabel):** Implementasi 3 Rules relasional, uji query multipel solusi, & gabung `Task_Kelompok_Modul7.py` | **Tugas C (3 Analisis HOTS):** Loss of Information, Trade-Off Variabel vs Konstanta, & Batasan Temporal/Spasial KBP |
| **Modul 8** *(Inferensi & Streamlit)* | **Tugas A (Hoax Pemilu 3-Langkah):** Formulasi FOL, `TugasA_Hoax.py`, uji `sulit_diberantas(akun1)`, & analisis rantai | **Tugas B (Tahap 1 & 2):** Buat `prolog_kb.pl` resmi (10 Facts, 5 Rules), Tabel Argumen 3 Langkah, & Formulasi FOL 5 Rules | **Tugas B (Tahap 4 - Streamlit):** Buat `app_inferensi_streamlit.py` (fix path & bug `[{}]`), jalankan, & ambil 3 Screenshot wajib | **Tugas B (Tahap 3 & 4 - Analisis):** Identifikasi jenis inferensi & rantai penalaran detail untuk 5 query Streamlit + 1 query kustom |
| **Modul 9** *(Unifikasi & Resolusi)* | **Tugas A (Bagian 1):** Sajikan Rule 2 langkah & Facts dari KB Modul 8 + Langkah 1 Unifikasi Goal & MGU | **Tugas A (Bagian 2):** Langkah 2 Unifikasi Body ke Rule 1 (standardizing apart) + Langkah 3 Unifikasi ke 3 Facts + Lesson learnt | **Tugas B (Bagian 1):** Konversi Rule 1, Rule 2, & 3 Facts ke Clausal Form (`C1`-`C5`) + Negasi Goal (`C6`) | **Tugas B (Bagian 2):** 5 langkah Resolusi bertahap (`C6+C2` hingga Kotak Kosong `□`) + MGU tiap langkah + Lesson learnt |

> **Koordinator Gabung per Modul (biar rapi saat disatukan ke `.docx`):**
> - Penggabung Modul 6: **Kemal** | Penggabung Modul 7: **Richard** | Penggabung Modul 8: **Arsel** | Penggabung Modul 9: **Afzal**
> - Setelah tiap modul digabung dan dicek, hasil final dibagikan ke grup agar **semua anggota mengisi `.docx` masing-masing** untuk dikumpulkan.

---

## 2. Fakta Acuan Tugas Besar (Kasus 28 - Zona Inti KBP)

Semua angka dan nama di bawah ini diambil langsung dari `fishbone_kbp_kasus_28_final.drawio` dan `Dokumen_Tubes.docx` (JANGAN diubah/dikarang):

- **Judul Kasus:** Penutupan Portal Siskamling (Minimum Spanning Tree) - Jaringan Komunikasi Patroli Zona Inti Kota Baru Parahyangan (KBP).
- **Ukuran Graf:** 26 simpul aktif (`n00` sampai `n25`), 36 sisi (`|V| = 26`, `|E| = 36`), graf tak berarah, berbobot positif simetris dalam satuan **meter**.
- **Pos Komando Utama:** `n00` (Gerbang Utara Jl. Gelap Nyawang, utara La Pantry).
- **Jadwal Event Jam Malam:** `23.00 - 05.00 WIB` (2 portal sekunder ditutup).
- **Portal Sekunder (Shortcut MST Siang):**
  - **Gate 1 (`gate_1`):** ruas `n04` - `n06` (Kancahnangkub Utara - simpang Jl. Kancahnangkub Kidul), panjang **115 meter**.
    - Jalur pengganti termurah saat malam: `n05` - `n06`, panjang **355 meter** (selisih +240 meter).
    - Dampak topologi: ruas `n03` - `n04` berubah menjadi *bridge* baru (`n04` berderajat 1).
  - **Gate 2 (`gate_2`):** ruas `n08` - `n16` (tikungan Jl. Gelap Nyawang / Bumi Pancasona - sudut barat laut Tatar Jingga), panjang **240 meter**.
    - Jalur pengganti termurah saat malam: `n08` - `n10`, panjang **265 meter** (selisih +25 meter).
    - Dampak topologi: `n08` terpisah sendirian (komponen 1 node) sebelum disambung ulang.
- **Total Bobot MST:**
  - MST Siang (`t0`): **5.175 meter** (25 sisi).
  - MST Malam (`t2`, setelah Gate 1 & Gate 2 ditutup dan diperbaiki): **5.440 meter** (tambahan total **+265 meter**).
  - Pemecahan komponen saat 2 gate ditutup: MST siang terpecah menjadi **3 komponen** (19 + 6 + 1 node).
- **Bobot Kembar (Tie-Break):** Siklus segitiga `n09-n10-n11` punya sisi `(n09, n10) = 210 m` dan `(n09, n11) = 210 m`, sedangkan `(n10, n11) = 145 m`.
- **Penghalang Geometri:** Danau dan aliran air (sisi dilarang melintasi air).
- **Jalur Arteri Alternatif:** Boulevard Tengah, Jl. Bandung Tempo Dulu, dan Jl. Guru Gantangan.

---

## 3. Kamus Simbol Resmi (WAJIB SAMA PERSIS!)

### A. Konvensi Penamaan Prolog
1. **Konstanta / Atom:** WAJIB `snake_case` huruf kecil semua, diawali huruf (contoh: `gate_1`, `n04`, `n06`, `ruas_n05_n06`).
2. **Variabel:** WAJIB diawali huruf KAPITAL (contoh: `X`, `Y`, `Z`, `P1`, `P2`).
3. **String di `prolog.assertz(...)`:**
   - **DILARANG** memberi tanda titik (`.`) di akhir string!
   - Untuk Rule yang mengandung `:-`, bungkus dengan tanda kurung `(...)`.
   - Untuk operator tidak sama dengan (`\=`), pakai raw string Python `r"..."` agar tidak dimakan escape character.
4. **File `.pl` (`prolog_kb.pl`):**
   - Di dalam file `.pl` eksternal, setiap Fact dan Rule **WAJIB diakhiri tanda titik (`.`)**.

### B. Konstanta Resmi (Modul 7 - Modul 9)
- **Simpul / Node:** `n00`, `n03`, `n04`, `n05`, `n06`, `n08`, `n09`, `n10`, `n11`, `n16`
- **Portal / Ruas Khusus:** `gate_1`, `gate_2`, `ruas_n05_n06`, `ruas_n08_n10`, `ruas_n09_n10`
- **Sektor / Zona:** `utara_gelap_nyawang`, `barat_kancahnangkub`, `timur_tatar_jingga`, `arteri_boulevard`
- **Status / Kategori:** `tertutup`, `terbuka`, `ya`, `tidak`, `shortcut`, `arteri`, `tie_break`

---

## 4. Kontrak Data per Modul (Saling Menyambung)

### MODUL 6 (Logika Proposisi)
**10 Facts Proposisional:**
- *Porsi Arsel (Facts 1-5):*
  1. `gate_1_ditutup_malam` (Man/Methods: Petugas menutup Gate 1 pukul 23.00-05.00 WIB)
  2. `gate_2_ditutup_malam` (Man/Methods: Petugas menutup Gate 2 pukul 23.00-05.00 WIB)
  3. `gate_1_masuk_mst_siang` (Material: Panjang Gate 1 115 m lebih pendek dari alternatif 355 m)
  4. `gate_2_masuk_mst_siang` (Material: Panjang Gate 2 240 m lebih pendek dari alternatif 265 m)
  5. `mst_terpecah_3_komponen` (Methods: Penghapusan 2 sisi gate memecah MST siang jadi 19 + 6 + 1 node)
- *Porsi Richard (Facts 6-10):*
  6. `jalur_terhalang_danau` (Environment: Danau dan aliran air membatasi penarikan sisi darat)
  7. `tersedia_jalur_arteri` (Environment/Material: Boulevard dan Guru Gantangan tersedia sebagai jalur alternatif non-bridge)
  8. `node_0_pos_komando` (Machine: Node 0 di Gerbang Jl. Gelap Nyawang menjadi pusat pemantauan)
  9. `terdapat_bobot_kembar` (Measurement: Sisi N09-N10 dan N09-N11 sama-sama 210 m)
  10. `node_04_derajat_satu` (Machine/Topologi: Penutupan Gate 1 membuat N03-N04 jadi bridge baru)

**3 Rules Proposisional (Porsi Richard):**
1. `disrupsi_mst_malam :- gate_1_ditutup_malam, gate_1_masuk_mst_siang`
2. `butuh_subtree_repair :- disrupsi_mst_malam, mst_terpecah_3_komponen, tersedia_jalur_arteri`
3. `butuh_tie_break_deterministik :- terdapat_bobot_kembar, node_0_pos_komando`

**3 Queries (Porsi Afzal):**
1. `disrupsi_mst_malam` -> `True`
2. `butuh_subtree_repair` -> `True`
3. `butuh_tie_break_deterministik` -> `True`
*(Opsional tambahan uji negatif: `gate_1_terbuka_malam` -> `False`)*

---

### MODUL 7 (First-Order Logic)
**5 Facts Predikat n-ary (Porsi Kemal):**
1. `status_portal(gate_1, tertutup)`
2. `status_portal(gate_2, tertutup)`
3. `bagian_mst_siang(gate_1, ya)`
4. `bagian_mst_siang(gate_2, ya)`
5. `jalur_alternatif(gate_1, ruas_n05_n06)` dan `jalur_alternatif(gate_2, ruas_n08_n10)` *(boleh tambah `pos_komando(n00, utara_gelap_nyawang)`)*

**5 Facts dengan Struktur/Fungtor (Porsi Arsel):**
1. `ruas_jalan(gate_1, ujung(n04, n06), panjang(115), tipe(shortcut))`
2. `ruas_jalan(gate_2, ujung(n08, n16), panjang(240), tipe(shortcut))`
3. `ruas_jalan(ruas_n05_n06, ujung(n05, n06), panjang(355), tipe(arteri))`
4. `ruas_jalan(ruas_n08_n10, ujung(n08, n10), panjang(265), tipe(arteri))`
5. `ruas_jalan(ruas_n09_n10, ujung(n09, n10), panjang(210), tipe(tie_break))`

**3 Rules Relasional 2-Variabel (Porsi Richard):**
1. `perlu_pengganti(X, Y) :- status_portal(X, tertutup), bagian_mst_siang(X, ya), jalur_alternatif(X, Y)`
2. `lebih_pendek(X, Y) :- ruas_jalan(X, _, panjang(P1), _), ruas_jalan(Y, _, panjang(P2), _), P1 < P2`
3. `ruas_terhubung_node(X, Y) :- ruas_jalan(X, ujung(_, N), _, _), ruas_jalan(Y, ujung(_, N), _, _), X \= Y`

---

### MODUL 8 (`prolog_kb.pl` & Streamlit)
**File Eksternal Resmi: `prolog_kb.pl` (Porsi Arsel - dipakai Richard di Streamlit & Afzal/Kemal di Modul 9):**

```prolog
% =================================================================
% FILE: prolog_kb.pl
% Tema: Kasus 28 - Penutupan Portal Siskamling (MST Zona Inti KBP)
% =================================================================

% --- 1. FACTS (10 Facts, syarat minimal 8 Facts) ---
portal_sekunder(gate_1).
portal_sekunder(gate_2).
ditutup_jam_malam(gate_1).
ditutup_jam_malam(gate_2).
termasuk_mst_siang(gate_1).
termasuk_mst_siang(gate_2).
memiliki_pengganti(gate_1, ruas_n05_n06).
memiliki_pengganti(gate_2, ruas_n08_n10).
jalur_darat_aman(ruas_n05_n06).
jalur_darat_aman(ruas_n08_n10).

% --- 2. RULES (5 Rules FOL, syarat minimal 5 Rules) ---
% Rule 1 (Langkah 1):
jalur_mst_terputus(X) :-
    ditutup_jam_malam(X),
    termasuk_mst_siang(X).

% Rule 2 (Langkah 2):
komponen_terpisah(X) :-
    jalur_mst_terputus(X),
    portal_sekunder(X).

% Rule 3 (Langkah 3):
wajib_subtree_repair(X) :-
    komponen_terpisah(X),
    memiliki_pengganti(X, _).

% Rule 4 (Relasional 2 Variabel):
cut_edge_layak(X, Y) :-
    wajib_subtree_repair(X),
    memiliki_pengganti(X, Y),
    jalur_darat_aman(Y).

% Rule 5 (Kebijakan Patroli):
alihkan_patroli(X, Y) :-
    komponen_terpisah(X),
    cut_edge_layak(X, Y).
```

**5 Inferensi Resmi di Aplikasi Streamlit (Kode: Richard | Analisis: Afzal):**
1. `jalur_mst_terputus(X)` -> Modus Ponens + Konjungsi (Hasil: `gate_1`, `gate_2`)
2. `komponen_terpisah(X)` -> Hypothetical Syllogism 2 Langkah (Hasil: `gate_1`, `gate_2`)
3. `wajib_subtree_repair(gate_1)` -> **Rantai Inferensi 3 Langkah** (Hasil: `True`)
4. `cut_edge_layak(X, Y)` -> Gabungan Rantai + Relasional 2 Variabel (Hasil: `(gate_1, ruas_n05_n06)`, `(gate_2, ruas_n08_n10)`)
5. `ditutup_jam_malam(ruas_n05_n06)` -> Uji Fakta Negatif (Hasil: `False`)
*(Query Kustom untuk Screenshot 3 Streamlit: `alihkan_patroli(X, Y)`)*

---

### MODUL 9 (Unifikasi & Resolusi)
**Target Rule Rantai 2 Langkah (diambil PERSIS dari `prolog_kb.pl` Modul 8):**
- **Rule 1:** `jalur_mst_terputus(X) :- ditutup_jam_malam(X), termasuk_mst_siang(X).`
- **Rule 2:** `komponen_terpisah(X) :- jalur_mst_terputus(X), portal_sekunder(X).`
- **Facts:** `ditutup_jam_malam(gate_1).`, `termasuk_mst_siang(gate_1).`, `portal_sekunder(gate_1).`
- **Goal:** `?- komponen_terpisah(gate_1).`

**Clausal Form (CNF) Resmi (Konversi: Richard | Resolusi: Afzal):**
- **C1:** `¬ditutup_jam_malam(X) ∨ ¬termasuk_mst_siang(X) ∨ jalur_mst_terputus(X)`
- **C2:** `¬jalur_mst_terputus(X) ∨ ¬portal_sekunder(X) ∨ komponen_terpisah(X)`
- **C3:** `ditutup_jam_malam(gate_1)`
- **C4:** `termasuk_mst_siang(gate_1)`
- **C5:** `portal_sekunder(gate_1)`
- **C6 (Negasi Goal):** `¬komponen_terpisah(gate_1)`

---

## 5. Aturan Teknis & Anti-Error (WAJIB DIPATUHI SEMUA ANGGOTA)

1. **Lingkungan:** SWI-Prolog terpasang (`swipl` di PATH), `pip install pyswip`, `pip install streamlit`.
2. **Perbaikan Bug Template Dosen:**
   - Di `prolog.assertz(...)`: **JANGAN** pakai titik penutup `.` dan bungkus rule `:-` dalam tanda kurung `(...)`.
   - Di `app_inferensi_streamlit.py`: gunakan path absolut dengan forward slash `KB_FILE.replace("\\", "/")`, dan tangani return `[{}]` di `run_query()` agar query `True` tanpa variabel tidak tampil kosong.
3. **Aturan Gaya Penulisan Laporan (`.docx`):**
   - Bahasa Indonesia natural seperti tulisan mahasiswa, langsung ke inti, tidak kaku.
   - **DILARANG** memakai em-dash (`—`), en-dash (`–`), atau titik koma (`;`) di teks jawaban `.docx` (pakai koma, titik, atau tanda hubung biasa `-`).
4. **Verifikasi Sebelum Kirim ke Grup:**
   - Semua kode `.py` dan `.pl` WAJIB sudah dijalankan di terminal dan menghasilkan exit code 0.
