# 04 - PANDUAN TUGAS: AFZAL (MODUL 6, 7, 8, 9)

> **File Referensi Wajib:** Baca `00_KONTRAK_BERSAMA.md` terlebih dahulu sebelum mengerjakan.
> **Peran:** Pemilik utuh **Task04 Modul 6**, **Tugas C Modul 7**, **Analisis 5 Inferensi Modul 8**, dan **Tugas B Modul 9** + Koordinator Gabung Modul 9.
> **Catatan Dosen:** Pastikan analisis menyoroti hasil **`True`**, **negasi `\+`**, dan **`False`** (Closed World Assumption) sesuai `00_KONTRAK_BERSAMA.md`.

---

## Ringkasan Porsi Tugas Afzal (4 Sub-Task Utuh — Fokus Inferensi, Evaluasi, & Resolusi)

| Modul | Sub-Task Utuh yang Dipegang Afzal | Deliverable |
| :--- | :--- | :--- |
| **Modul 6** | **Task04 utuh (3 Queries `True` & `False`)** | Kode 3 Queries (2 `True` + 1 `False`), penjelasan CWA, & Lesson learnt Inferensi |
| **Modul 7** | **Tugas C utuh (3 Analisis Kritis HOTS)** | Jawaban mendalam 3 poin HOTS (Loss of Information, Trade-Off, Temporal/Spasial) khusus Kasus 28 KBP |
| **Modul 8** | **Tugas B — Tahap 3 & 4 utuh (Analisis 5 Inferensi + 1 Kustom)** | Identifikasi jenis inferensi & rantai penalaran detail (termasuk negasi `\+` & hasil `False`) |
| **Modul 9** | **Tugas B utuh (Konversi CNF & 5 Langkah Resolusi)** + Gabung Modul 9 | Konversi `C1`-`C5`, Negasi Goal `C6`, 5 langkah Resolusi hingga `□`, Lesson learnt, & gabung `modul9/laporan_modul9.md` |

---

## Detail Pekerjaan per Modul

### 1. Modul 6 — Task04 Utuh (3 Queries Campuran `True` & `False`)
- Uji 3 Queries resmi dari `00_KONTRAK_BERSAMA.md`:
  1. `list(prolog.query("disrupsi_mst_malam"))` -> **`True`**
  2. `list(prolog.query("butuh_subtree_repair"))` -> **`True`**
  3. `list(prolog.query("mst_utuh_tanpa_repair"))` -> **`False`** (karena fakta `gate_1_terbuka_malam` tidak ada di KB pada jam malam -> *Closed World Assumption*).
- Tulis penjelasan singkat fakta dan rule mana yang terpicu (dan kenapa Query 3 bernilai `False`) + **Lesson learnt Task04_Inferensi**.
- Setor ke `modul6/` untuk digabung Kemal.

### 2. Modul 7 — Tugas C Utuh (3 Analisis Batasan Model / HOTS)
Jawab 3 pertanyaan evaluasi secara spesifik mengacu pada **Kasus 28 KBP**:
1. **Analisis Loss of Information:**
   - Contoh kuat: Pernyataan *"Penutupan portal jam malam oleh petugas Gate 1 memaksa unit patroli motor memutar melalui jalur arteri"* disederhanakan menjadi `status_portal(gate_1, tertutup)`, sehingga detail durasi keterlambatan, kepadatan kendaraan, dan kondisi penerangan malam hilang.
2. **Analisis Trade-Off (Variabel vs. Konstanta):**
   - Ambil Rule `perlu_pengganti(X, Y) :- status_portal(X, tertutup), bagian_mst_siang(X, ya), jalur_alternatif(X, Y).`
   - Jelaskan kenapa variabel `X, Y` jauh lebih reusable daripada hardcode `gate_1` dan `ruas_n05_n06` (bisa langsung menyaring `gate_1`/`gate_2` sebagai `True` dan `ruas_n05_n06` sebagai `False`, serta siap dipakai jika ada `gate_3`).
3. **Analisis Batasan Temporal / Spasial:**
   - Prolog tidak memiliki dimensi waktu dan ruang secara bawaan, padahal portal KBP hanya tutup pukul `23.00 - 05.00 WIB` dan graf dibatasi penghalang fisik danau/aliran air.
   - Berikan solusi pemodelan di Prolog: menambahkan argumen struktur waktu `jadwal_tutup(gate_1, jam(23, 5))` dan koordinat/atribut lokasi `posisi_node(n04, koordinat(x4, y4))` atau `bebas_hambatan_air(ruas_n05_n06, ya)`.
- Setor ke `modul7/` untuk digabung Richard.

### 3. Modul 8 — Tugas B Tahap 3 & 4 Utuh (Analisis 5 Inferensi + 1 Query Kustom)
Untuk 5 inferensi di `app_inferensi_streamlit.py` (+ 1 query kustom `alihkan_patroli(X, Y)`), jelaskan **Formulasi FOL**, **Jenis Inferensi**, dan **Rantai Penalarannya**:
1. `jalur_mst_terputus(X)` -> **Modus Ponens + Konjungsi** (Hasil: `gate_1`, `gate_2` — `ruas_non_mst_barat` tersaring karena tidak ada `termasuk_mst_siang`).
2. `wajib_subtree_repair(gate_1)` -> **Rantai Inferensi 3 Langkah** (Rule 1 -> Rule 2 -> Rule 3 -> Hasil: **`True`**).
3. `cut_edge_layak(X, Y)` -> **Gabungan Rantai 3 Langkah + Relasional 2 Variabel + Negasi `\+`** (memastikan `\+ jalur_terhalang_danau(Y)` -> Hasil: `(gate_1, ruas_n05_n06)`, `(gate_2, ruas_n08_n10)`).
4. `tidak_perlu_repair(X)` -> **Inferensi dengan Negation as Failure (`\+`)** (Rule 6: `ditutup_jam_malam(X)` dan `\+ termasuk_mst_siang(X)` -> Hasil: `ruas_non_mst_barat`, memodelkan kondisi `NO_REPAIR_NEEDED` di Tubes).
5. `wajib_subtree_repair(ruas_non_mst_barat)` -> **Uji Kondisi Negatif / Closed World Assumption** (Hasil: **`False`** — gagal di premis `termasuk_mst_siang(ruas_non_mst_barat)`).
6. *(Query Kustom)* `alihkan_patroli(X, Y)` -> **Gabungan Rantai Kebijakan Akhir** (Hasil: `(gate_1, ruas_n05_n06)`, `(gate_2, ruas_n08_n10)`).
- Setor ke `modul8/` untuk digabung Arsel.

### 4. Modul 9 — Tugas B Utuh (Konversi CNF & 5 Langkah Resolusi) + Koordinator Gabung M9
1. **Konversi ke Clausal Form (CNF)** memakai ekuivalensi `(A ∧ B) → C` ≡ `¬A ∨ ¬B ∨ C`:
   - **C1 (Rule 1):** `¬ditutup_jam_malam(X) ∨ ¬termasuk_mst_siang(X) ∨ jalur_mst_terputus(X)`
   - **C2 (Rule 2):** `¬jalur_mst_terputus(X) ∨ ¬portal_sekunder(X) ∨ komponen_terpisah(X)`
   - **C3 (Fact 1):** `ditutup_jam_malam(gate_1)`
   - **C4 (Fact 2):** `termasuk_mst_siang(gate_1)`
   - **C5 (Fact 3):** `portal_sekunder(gate_1)`
2. **Langkah a — Tambah Negasi Goal:**
   - **C6 (Negasi Goal):** `¬komponen_terpisah(gate_1)`
3. **Langkah b — 5 Langkah Resolusi Bertahap hingga Kotak Kosong (`□`):**
   - **Resolusi 1 (`C6` + `C2`, MGU `{ X / gate_1 }`):** -> **C7:** `¬jalur_mst_terputus(gate_1) ∨ ¬portal_sekunder(gate_1)`
   - **Resolusi 2 (`C7` + `C5`):** -> **C8:** `¬jalur_mst_terputus(gate_1)`
   - **Resolusi 3 (`C8` + `C1`, MGU `{ X / gate_1 }`):** -> **C9:** `¬ditutup_jam_malam(gate_1) ∨ ¬termasuk_mst_siang(gate_1)`
   - **Resolusi 4 (`C9` + `C3`):** -> **C10:** `¬termasuk_mst_siang(gate_1)`
   - **Resolusi 5 (`C10` + `C4`):** -> **C11:** `□` **(Kotak Kosong / Kontradiksi — Goal Valid!)**
4. Tulis kesimpulan + **Lesson learnt Tugas B**, lalu gabungkan dengan Tugas A dari Arsel menjadi `modul9/laporan_modul9.md`.

---

## Prompt Siap Pakai untuk AI Afzal
```text
Baca file koordinasi/00_KONTRAK_BERSAMA.md dan koordinasi/04_TUGAS_AFZAL.md.
Tolong kerjakan seluruh porsi tugas Afzal (4 sub-task utuh):
1. Modul 6 (Task04 utuh): Susun kode 3 Queries (2 True dan 1 False yaitu mst_utuh_tanpa_repair), penjelasan Closed World Assumption, dan Lesson learnt Task04.
2. Modul 7 (Tugas C utuh): Susun 3 jawaban Analisis Batasan Model HOTS (Loss of Information, Trade-Off Variabel vs Konstanta, dan Batasan Temporal/Spasial) yang spesifik mengacu pada Kasus 28 KBP.
3. Modul 8 (Tugas B Tahap 3 & 4 utuh): Susun analisis detail untuk 5 inferensi resmi Streamlit (termasuk uji negasi \+ tidak_perlu_repair(X) dan uji False wajib_subtree_repair(ruas_non_mst_barat)) + 1 query kustom alihkan_patroli(X, Y).
4. Modul 9 (Tugas B utuh): Susun langkah konversi Clausal Form (CNF C1-C5), Negasi Goal (C6), 5 langkah Pembuktian Resolusi sampai C11 = Kotak Kosong (□) lengkap dengan MGU tiap langkah, kesimpulan validitas, dan Lesson learnt Tugas B.
Gunakan bahasa Indonesia yang natural seperti tulisan mahasiswa, dan dilarang memakai em-dash, en-dash, serta titik koma (;).
```

---

## Checklist Selesai (Afzal)
- [ ] Modul 6: Task04 utuh (3 Queries `True` & `False` + penjelasan + Lesson learnt) disetor ke `modul6/`.
- [ ] Modul 7: Tugas C utuh (3 Analisis HOTS khusus KBP) disetor ke `modul7/`.
- [ ] Modul 8: Analisis 5 inferensi (`True`, `\+`, `False`) + 1 query kustom disetor ke `modul8/`.
- [ ] Modul 9: Tugas B utuh (CNF + 5 langkah Resolusi sampai `□` + Lesson learnt) selesai & digabung dengan Tugas A (Arsel) ke `modul9/laporan_modul9.md`.
- [ ] Seluruh teks bebas em-dash, en-dash, dan `;`.
