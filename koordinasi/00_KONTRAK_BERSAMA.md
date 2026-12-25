# 00 - KONTRAK BERSAMA KELOMPOK (MODUL 6 - MODUL 9)
## Topik Tugas Besar: Kasus 28 - Penutupan Portal Siskamling (Minimum Spanning Tree) Zona Inti Kota Baru Parahyangan (KBP)

> **PENTING UNTUK ANGGOTA & AI MASING-MASING:**
> File ini adalah **Single Source of Truth (Kontrak Bersama)**. Semua nama konstanta, predikat, struktur/fungtor, fakta, rules, dan angka WAJIB mengikuti dokumen ini agar hasil kerja **Kemal, Arsel, Richard, dan Afzal** di Modul 6, 7, 8, dan 9 **100% sinkron, bebas error sintaks, dan langsung bisa digabung**.
>
> **PRINSIP PENTING DARI DOSEN (FAKTA TIDAK SELALU TRUE):**
> Knowledge Base tidak boleh menghasilkan `True` semua! Prolog menganut **Closed World Assumption (CWA)** dan **Negation as Failure (`\+`)**:
> - Fakta yang ditulis di KB = **True**.
> - Fakta yang tidak ada di KB (atau gagal dipenuhi premisnya) = **False**.
> - Di setiap modul (Modul 6-9), kita WAJIB memasukkan **kasus pembanding bernilai `False`** dan/atau **operator negasi `\+`** agar terbukti Rules mampu menyaring kondisi valid vs tidak valid (sesuai teori *Dynamic Subtree Repair* di `Dokumen_Tubes.docx`: sisi MST ditutup -> `REPAIR`, sisi non-MST ditutup -> `NO_REPAIR_NEEDED`).

---

## 1. Matriks Pembagian Tugas (1 Sub-Task Utuh = 1 Orang, Zero Split)

Setiap sub-task asli dari dosen dipegang **utuh oleh 1 orang** (tidak ada task yang dipotong tengah ke 2 orang) dan **tidak ada modul yang dikerjakan sendirian**:

| Modul | **Kemal** | **Arsel** | **Richard** | **Afzal** | Gabung Modul |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Modul 6** *(4 org)* | **Task02** utuh: Definisi Isu, tempel Fishbone, narasi 6M | **Task03a** utuh: Semua **10 Facts** Proposisional (natural + `assertz`) | **Task03b** utuh: **3 Rules** Proposisional (termasuk negasi `\+` / kasus False) + Lesson learnt | **Task04** utuh: **3 Queries** (campuran `True` & `False`) + eksekusi + Lesson learnt | **Kemal** |
| **Modul 7** *(3 org)* | **Tugas A** utuh: Facts Predikat n-ary (termasuk status pembanding `terbuka`/`tidak`) + 5 Facts Struktur `ruas_jalan/4` | *(tidak pegang M7, fokus M8 & M9)* | **Tugas B** utuh: 3 Rules Relasional 2-Variabel + `Task_Kelompok_Modul7.py` + uji query `True` & `False` | **Tugas C** utuh: 3 Analisis Kritis HOTS khusus Kasus 28 KBP | **Richard** |
| **Modul 8** *(4 org)* | **Tugas A** utuh: Hoax Pemilu 3-Langkah + `TugasA_Hoax.py` (uji `True` & `False`) | **Tugas B (Tahap 1 & 2)** utuh: `prolog_kb.pl` (termasuk kasus non-MST & `\+`) + Tabel 3 Langkah + FOL | **Tugas B (Tahap 4)** utuh: UI Streamlit `app_inferensi_streamlit.py` + 3 Screenshot wajib | **Tugas B (Tahap 3 & 4)** utuh: Analisis 5 Inferensi Streamlit (`True`, `\+`, `False`) + 1 Query Kustom | **Arsel** |
| **Modul 9** *(2 org)* | *(tidak pegang M9, fokus M6-M8)* | **Tugas A** utuh: Rantai Unifikasi 2 Langkah (`gate_1` berhasil + catatan `ruas_non_mst_barat` gagal/False) + MGU | *(tidak pegang M9, fokus M6-M8)* | **Tugas B** utuh: Konversi CNF (`C1`-`C6`) + 5 Langkah Resolusi hingga `□` + Lesson learnt | **Afzal** |

> **Catatan Pengumpulan:** Setelah tiap modul digabung oleh koordinator modulnya, hasil final dibagikan ke grup agar **semua anggota menyalin ke dokumen `.docx` masing-masing** untuk dikumpulkan.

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
- **Skenario Pembanding Non-MST (dari `Dokumen_Tubes.docx`):**
  - Jika sebuah sisi **di luar MST** (`ruas_non_mst_barat`) ditutup pada jam malam, topologi MST tidak terputus (`NO_REPAIR_NEEDED`, status `jalur_mst_terputus` = `False`).
  - Jika sebuah jalur **melintasi danau/aliran air** (`ruas_lintas_danau`), jalur tersebut dilarang menjadi sisi pengganti (`cut_edge_layak` = `False`).
- **Total Bobot MST:**
  - MST Siang (`t0`): **5.175 meter** (25 sisi).
  - MST Malam (`t2`): **5.440 meter** (tambahan total **+265 meter**).
  - Pemecahan komponen saat 2 gate ditutup: MST siang terpecah menjadi **3 komponen** (19 + 6 + 1 node).
- **Bobot Kembar (Tie-Break):** Siklus segitiga `n09-n10-n11` punya sisi `(n09, n10) = 210 m` dan `(n09, n11) = 210 m`, sedangkan `(n10, n11) = 145 m`.

---

## 3. Kamus Simbol Resmi (WAJIB SAMA PERSIS!)

### A. Konvensi Penamaan Prolog
1. **Konstanta / Atom:** WAJIB `snake_case` huruf kecil semua, diawali huruf (contoh: `gate_1`, `n04`, `ruas_n05_n06`, `ruas_non_mst_barat`).
2. **Variabel:** WAJIB diawali huruf KAPITAL (contoh: `X`, `Y`, `Z`, `P1`, `P2`).
3. **String di `prolog.assertz(...)`:**
   - **DILARANG** memberi tanda titik (`.`) di akhir string!
   - Untuk Rule yang mengandung `:-`, bungkus dengan tanda kurung `(...)`.
   - Untuk operator negasi (`\+`) dan tidak sama dengan (`\=`), WAJIB pakai raw string Python `r"..."` agar backslash tidak dimakan escape character Python!
4. **File `.pl` (`prolog_kb.pl`):**
   - Di dalam file `.pl` eksternal, setiap Fact dan Rule **WAJIB diakhiri tanda titik (`.`)**.

### B. Konstanta Resmi (Modul 7 - Modul 9)
- **Simpul / Node:** `n00`, `n03`, `n04`, `n05`, `n06`, `n08`, `n09`, `n10`, `n11`, `n16`
- **Portal / Ruas Khusus:** `gate_1`, `gate_2`, `ruas_n05_n06`, `ruas_n08_n10`, `ruas_n09_n10`, `ruas_non_mst_barat`, `ruas_lintas_danau`
- **Sektor / Zona:** `utara_gelap_nyawang`, `barat_kancahnangkub`, `timur_tatar_jingga`, `arteri_boulevard`
- **Status / Kategori:** `tertutup`, `terbuka`, `ya`, `tidak`, `shortcut`, `arteri`, `tie_break`

---

## 4. Kontrak Data per Modul (Saling Menyambung + Kasus True & False)

### MODUL 6 (Logika Proposisi)
**10 Facts Proposisional (Porsi Arsel - utuh):**
1. `gate_1_ditutup_malam` (Man/Methods: Petugas menutup Gate 1 pukul 23.00-05.00 WIB)
2. `gate_2_ditutup_malam` (Man/Methods: Petugas menutup Gate 2 pukul 23.00-05.00 WIB)
3. `gate_1_masuk_mst_siang` (Material: Panjang Gate 1 115 m lebih pendek dari alternatif 355 m)
4. `gate_2_masuk_mst_siang` (Material: Panjang Gate 2 240 m lebih pendek dari alternatif 265 m)
5. `mst_terpecah_3_komponen` (Methods: Penghapusan 2 sisi gate memecah MST siang jadi 19 + 6 + 1 node)
6. `jalur_terhalang_danau` (Environment: Danau dan aliran air membatasi penarikan sisi darat)
7. `tersedia_jalur_arteri` (Environment/Material: Boulevard dan Guru Gantangan tersedia sebagai jalur alternatif non-bridge)
8. `node_0_pos_komando` (Machine: Node 0 di Gerbang Jl. Gelap Nyawang menjadi pusat pemantauan)
9. `terdapat_bobot_kembar` (Measurement: Sisi N09-N10 dan N09-N11 sama-sama 210 m)
10. `node_04_derajat_satu` (Machine/Topologi: Penutupan Gate 1 membuat N03-N04 jadi bridge baru)

*(Fakta yang **TIDAK** di-assertz dan bernilai **`False`** berdasarkan Closed World Assumption: `gate_1_terbuka_malam`, `jalur_lintasi_danau_valid`.)*

**3 Rules Proposisional (Porsi Richard - utuh):**
1. `disrupsi_mst_malam :- gate_1_ditutup_malam, gate_1_masuk_mst_siang`
2. `butuh_subtree_repair :- disrupsi_mst_malam, mst_terpecah_3_komponen, tersedia_jalur_arteri`
3. `mst_utuh_tanpa_repair :- gate_1_terbuka_malam, node_0_pos_komando` *(Rule kondisi ideal/pembanding: akan bernilai `False` pada jam malam karena `gate_1_terbuka_malam` tidak terpenuhi!)*

**3 Queries (Porsi Afzal - utuh, campuran `True` & `False`):**
1. `disrupsi_mst_malam` -> **`True`**
2. `butuh_subtree_repair` -> **`True`**
3. `mst_utuh_tanpa_repair` -> **`False`** *(Membuktikan bahwa pada jam malam, MST tidak bisa utuh tanpa repair karena fakta `gate_1_terbuka_malam` bernilai `False`!)*

---

### MODUL 7 (First-Order Logic)
**Tugas A: Facts FOL (Porsi Kemal - utuh):**
- *Facts Predikat n-ary (termasuk objek pembanding berstatus `terbuka`/`tidak` agar ada kasus `False`):*
  1. `status_portal(gate_1, tertutup)`
  2. `status_portal(gate_2, tertutup)`
  3. `status_portal(ruas_n05_n06, terbuka)` *(pembanding: bukan portal tertutup)*
  4. `bagian_mst_siang(gate_1, ya)`
  5. `bagian_mst_siang(gate_2, ya)`
  6. `bagian_mst_siang(ruas_n05_n06, tidak)` *(pembanding: bukan bagian MST siang)*
  7. `jalur_alternatif(gate_1, ruas_n05_n06)` dan `jalur_alternatif(gate_2, ruas_n08_n10)`
- *5 Facts Struktur/Fungtor (data kuantitatif graf berbobot):*
  1. `ruas_jalan(gate_1, ujung(n04, n06), panjang(115), tipe(shortcut))`
  2. `ruas_jalan(gate_2, ujung(n08, n16), panjang(240), tipe(shortcut))`
  3. `ruas_jalan(ruas_n05_n06, ujung(n05, n06), panjang(355), tipe(arteri))`
  4. `ruas_jalan(ruas_n08_n10, ujung(n08, n10), panjang(265), tipe(arteri))`
  5. `ruas_jalan(ruas_n09_n10, ujung(n09, n10), panjang(210), tipe(tie_break))`

**Tugas B: 3 Rules Relasional 2-Variabel (Porsi Richard - utuh):**
1. `perlu_pengganti(X, Y) :- status_portal(X, tertutup), bagian_mst_siang(X, ya), jalur_alternatif(X, Y)`
2. `lebih_pendek(X, Y) :- ruas_jalan(X, _, panjang(P1), _), ruas_jalan(Y, _, panjang(P2), _), P1 < P2`
3. `ruas_terhubung_node(X, Y) :- ruas_jalan(X, ujung(_, N), _, _), ruas_jalan(Y, ujung(_, N), _, _), X \= Y`

*(Uji Query `True` & `False` di Modul 7: `perlu_pengganti(gate_1, Y)` -> `ruas_n05_n06` (`True`), `perlu_pengganti(ruas_n05_n06, Y)` -> **`False`**, `lebih_pendek(gate_1, ruas_n05_n06)` -> **`True`**, `lebih_pendek(ruas_n05_n06, gate_1)` -> **`False`**.)*

---

### MODUL 8 (`prolog_kb.pl` & Streamlit)
**File Eksternal Resmi: `prolog_kb.pl` (Porsi Arsel - dilengkapi kasus non-MST, penghalang danau, dan negasi `\+`):**

```prolog
% =================================================================
% FILE: prolog_kb.pl
% Tema: Kasus 28 - Penutupan Portal Siskamling (MST Zona Inti KBP)
% Mencakup kondisi True, False (Closed World), dan Negasi (\+)
% =================================================================

% --- 1. FACTS (13 Facts, syarat minimal 8 Facts) ---
% Dikelompokkan per predikat agar bebas warning discontiguous di SWI-Prolog.
% Catatan: ruas_non_mst_barat sengaja TIDAK punya fakta termasuk_mst_siang -> bernilai False!
portal_sekunder(gate_1).
portal_sekunder(gate_2).
portal_sekunder(ruas_non_mst_barat).

ditutup_jam_malam(gate_1).
ditutup_jam_malam(gate_2).
ditutup_jam_malam(ruas_non_mst_barat).

termasuk_mst_siang(gate_1).
termasuk_mst_siang(gate_2).

% Jalur pengganti & kelayakan darat (vs penghalang danau)
memiliki_pengganti(gate_1, ruas_n05_n06).
memiliki_pengganti(gate_2, ruas_n08_n10).
jalur_darat_aman(ruas_n05_n06).
jalur_darat_aman(ruas_n08_n10).
jalur_terhalang_danau(ruas_lintas_danau).

% --- 2. RULES (6 Rules FOL, syarat minimal 5 Rules) ---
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

% Rule 4 (Relasional 2 Variabel + Negasi \+):
cut_edge_layak(X, Y) :-
    wajib_subtree_repair(X),
    memiliki_pengganti(X, Y),
    jalur_darat_aman(Y),
    \+ jalur_terhalang_danau(Y).

% Rule 5 (Kebijakan Patroli):
alihkan_patroli(X, Y) :-
    komponen_terpisah(X),
    cut_edge_layak(X, Y).

% Rule 6 (Negasi \+ / NO_REPAIR_NEEDED untuk sisi non-MST):
tidak_perlu_repair(X) :-
    ditutup_jam_malam(X),
    \+ termasuk_mst_siang(X).
```

**5 Inferensi Resmi di Aplikasi Streamlit (UI: Richard | Analisis: Afzal):**
1. `jalur_mst_terputus(X)` -> Modus Ponens + Konjungsi (Hasil: `gate_1`, `gate_2` — `ruas_non_mst_barat` otomatis tersaring!)
2. `wajib_subtree_repair(gate_1)` -> **Rantai Inferensi 3 Langkah** (Hasil: **`True`**)
3. `cut_edge_layak(X, Y)` -> Gabungan Rantai + Relasional 2 Variabel + Negasi `\+` (Hasil: `(gate_1, ruas_n05_n06)`, `(gate_2, ruas_n08_n10)`)
4. `tidak_perlu_repair(X)` -> **Uji Operator Negasi `\+`** (Hasil: `ruas_non_mst_barat` — `gate_1` dan `gate_2` tersaring karena masuk MST siang!)
5. `wajib_subtree_repair(ruas_non_mst_barat)` -> **Uji Fakta/Kondisi Negatif** (Hasil: **`False`** — membuktikan ruas non-MST tidak memicu Subtree Repair!)
*(Query Kustom untuk Screenshot 3 Streamlit: `alihkan_patroli(X, Y)`)*

---

### MODUL 9 (Unifikasi & Resolusi)
**Target Rule Rantai 2 Langkah (diambil PERSIS dari `prolog_kb.pl` Modul 8):**
- **Rule 1:** `jalur_mst_terputus(X) :- ditutup_jam_malam(X), termasuk_mst_siang(X).`
- **Rule 2:** `komponen_terpisah(X) :- jalur_mst_terputus(X), portal_sekunder(X).`
- **Facts:** `ditutup_jam_malam(gate_1).`, `termasuk_mst_siang(gate_1).`, `portal_sekunder(gate_1).`
- **Goal Utama (`True`):** `?- komponen_terpisah(gate_1).`
- **Catatan Pembanding (`False`):** Jika Goal adalah `?- komponen_terpisah(ruas_non_mst_barat).`, langkah unifikasi akan gagal pada sub-goal `termasuk_mst_siang(ruas_non_mst_barat)` karena fakta tersebut tidak ada di KB (`False`).
- **Tugas A (Porsi Arsel - utuh):** Unifikasi Goal -> Body -> Facts + semua MGU + catatan pembanding `False` + Lesson learnt.
- **Tugas B (Porsi Afzal - utuh):** Konversi CNF (`C1`-`C6`) + 5 Langkah Resolusi hingga Kotak Kosong `□` + Lesson learnt.

---

## 5. Aturan Teknis & Anti-Error (WAJIB DIPATUHI SEMUA ANGGOTA)

1. **Lingkungan:** SWI-Prolog terpasang (`swipl` di PATH), `pip install -r requirements.txt` (`pyswip` + `streamlit`).
2. **Perbaikan Bug Template Dosen:**
   - Di `prolog.assertz(...)`: **JANGAN** pakai titik penutup `.`, bungkus rule `:-` dalam tanda kurung `(...)`, dan pakai raw string `r"..."` jika mengandung `\+` atau `\=`.
   - Di `app_inferensi_streamlit.py`: gunakan path absolut dengan forward slash `KB_FILE.replace("\\", "/")`, dan tangani return `[{}]` di `run_query()` agar query `True` tanpa variabel tidak tampil kosong.
3. **Aturan Gaya Penulisan Laporan:**
   - Bahasa Indonesia natural seperti tulisan mahasiswa, langsung ke inti, tidak kaku.
   - **DILARANG** memakai em-dash (`—`), en-dash (`–`), atau titik koma (`;`) di teks jawaban `.docx` / `.md` laporan (pakai koma, titik, atau tanda hubung biasa `-`).
4. **Verifikasi Sebelum Push:**
   - Semua kode `.py` dan `.pl` WAJIB sudah dijalankan di terminal dan menghasilkan exit code 0.
