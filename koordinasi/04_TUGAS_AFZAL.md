# 04 - PANDUAN TUGAS LINTAS MODUL: AFZAL

> **File Referensi Wajib:** Baca `00_KONTRAK_BERSAMA.md` terlebih dahulu sebelum mengerjakan.
> **Peran:** Kontributor di **Modul 6, 7, 8, dan 9** + Koordinator Gabung Modul 9.
> **Bisa langsung dikerjakan paralel** tanpa menunggu anggota lain karena semua simbol, query, dan clause CNF sudah dikunci di Kontrak Bersama.

---

## Ringkasan Porsi Tugas Afzal (4 Modul)

| Modul | Bagian yang Dikerjakan Afzal | Deliverable |
| :--- | :--- | :--- |
| **Modul 6** | **Task04 (3 Queries & Verifikasi Inferensi)** | Kode 3 Queries + 1 uji negatif, hasil eksekusi, screenshot terminal, & Lesson learnt Inferensi |
| **Modul 7** | **Tugas C (3 Analisis Kritis HOTS / Batasan Model)** | Jawaban mendalam 3 poin HOTS (Loss of Information, Trade-Off, Temporal/Spasial) khusus Kasus 28 KBP |
| **Modul 8** | **Tugas B — Tahap 3 & 4 (Analisis 5 Inferensi + 1 Query Kustom)** | Identifikasi jenis inferensi & rantai penalaran detail untuk 5 query Streamlit + `alihkan_patroli(X, Y)` |
| **Modul 9** | **Tugas B — Bagian 2 (Eksekusi 5 Langkah Resolusi)** + Gabung Modul 9 | 5 langkah Resolusi (`C6+C2` hingga Kotak Kosong `□`) + MGU tiap langkah + Lesson learnt + paket final Modul 9 |

---

## Detail Pekerjaan per Modul

### 1. Modul 6 — Task04 (3 Queries & Verifikasi Inferensi)
- Uji 3 Queries resmi dari `00_KONTRAK_BERSAMA.md` (ditambah 1 uji negatif opsional untuk membuktikan Prolog tidak mengembalikan `True` untuk fakta yang tidak ada):
  1. `list(prolog.query("disrupsi_mst_malam"))` -> `True`
  2. `list(prolog.query("butuh_subtree_repair"))` -> `True`
  3. `list(prolog.query("butuh_tie_break_deterministik"))` -> `True`
  4. *(Opsional negatif)* `list(prolog.query("gate_1_terbuka_malam"))` -> `False`
- Tulis analisis singkat kenapa tiap query bernilai `True` (fakta dan rule mana yang terpicu) + **Lesson learnt Task04_Inferensi**.
- Kirim ke Kemal (Penggabung Modul 6).

### 2. Modul 7 — Tugas C (3 Analisis Batasan Model / HOTS)
Jawab 3 pertanyaan evaluasi secara spesifik mengacu ke **Kasus 28 KBP** (jangan jawaban generik):
1. **Analisis Loss of Information:**
   - Ambil minimal 1 pernyataan dari Fishbone KBP yang kehilangan detail saat diubah ke predikat FOL.
   - Contoh kuat: Pernyataan *"Penutupan portal jam malam oleh petugas Gate 1 memaksa unit patroli motor memutar melalui jalur arteri"* disederhanakan menjadi `status_portal(gate_1, tertutup)`. Informasi tentang durasi keterlambatan patroli, kondisi jalan/penerangan malam, dan kepadatan kendaraan hilang karena dipadatkan menjadi nilai biner/kategorikal.
2. **Analisis Trade-Off (Variabel vs. Konstanta):**
   - Ambil Rule `perlu_pengganti(X, Y) :- status_portal(X, tertutup), bagian_mst_siang(X, ya), jalur_alternatif(X, Y).`
   - Jelaskan kenapa memakai variabel `X` dan `Y` lebih unggul dibanding menulis konstanta `gate_1` dan `ruas_n05_n06` secara langsung: satu rule bisa langsung menangani `gate_1`, `gate_2`, hingga portal baru (`gate_3`, dst.) jika cakupan KBP diperluas tanpa harus menulis ulang rule baru.
3. **Analisis Batasan Temporal / Spasial:**
   - Prolog tidak memiliki konsep waktu dan koordinat secara bawaan, padahal penutupan portal KBP hanya aktif pukul `23.00 - 05.00 WIB` dan graf dibatasi penghalang fisik danau/aliran air.
   - Berikan solusi konkret di Prolog: menambahkan argumen struktur waktu seperti `jadwal_tutup(gate_1, jam(23, 5))` dan argumen lokasi/koordinat seperti `posisi_node(n04, koordinat(x4, y4))` atau atribut `bebas_hambatan_air(ruas_n05_n06, ya)`.
- Kirim ke Richard (Penggabung Modul 7).

### 3. Modul 8 — Tugas B Tahap 3 & 4 (Analisis 5 Inferensi + 1 Query Kustom)
Untuk kelima inferensi di `app_inferensi_streamlit.py` (plus 1 query kustom `alihkan_patroli(X, Y)`), jelaskan **Formulasi FOL**, **Jenis Inferensi**, dan **Rantai Penalarannya**:
1. `jalur_mst_terputus(X)` -> **Modus Ponens + Konjungsi** (memenuhi `ditutup_jam_malam(X)` dan `termasuk_mst_siang(X)` -> hasil `gate_1`, `gate_2`).
2. `komponen_terpisah(X)` -> **Hypothetical Syllogism 2 Langkah** (dari Rule 1 -> Rule 2 + `portal_sekunder(X)` -> hasil `gate_1`, `gate_2`).
3. `wajib_subtree_repair(gate_1)` -> **Rantai Inferensi 3 Langkah** (Rule 1 -> Rule 2 -> Rule 3 + `memiliki_pengganti(gate_1, _)` -> hasil `True`).
4. `cut_edge_layak(X, Y)` -> **Gabungan Rantai 3 Langkah + Relasional 2 Variabel** (Rule 1 -> Rule 2 -> Rule 3 -> Rule 4 + `jalur_darat_aman(Y)` -> hasil `(gate_1, ruas_n05_n06)` dan `(gate_2, ruas_n08_n10)`).
5. `ditutup_jam_malam(ruas_n05_n06)` -> **Uji Fakta Negatif / Closed World Assumption** (tidak ada fakta di KB -> hasil `False`).
6. *(Query Kustom)* `alihkan_patroli(X, Y)` -> **Gabungan Rantai Kebijakan Akhir** (menggabungkan `komponen_terpisah(X)` dan `cut_edge_layak(X, Y)` -> hasil `(gate_1, ruas_n05_n06)` dan `(gate_2, ruas_n08_n10)`).
- Kirim ke Arsel (Penggabung Modul 8).

### 4. Modul 9 — Tugas B Bagian 2 (Eksekusi 5 Langkah Resolusi) + Penggabung Modul 9
Melanjutkan daftar Clausal Form `C1`-`C6` dari Richard:
- **Resolusi 1 (`C6` + `C2`, MGU `{ X / gate_1 }`):**
  `¬komponen_terpisah(gate_1)` dan `komponen_terpisah(gate_1)` saling meniadakan -> **C7:** `¬jalur_mst_terputus(gate_1) ∨ ¬portal_sekunder(gate_1)`
- **Resolusi 2 (`C7` + `C5`):**
  `¬portal_sekunder(gate_1)` dan `portal_sekunder(gate_1)` saling meniadakan -> **C8:** `¬jalur_mst_terputus(gate_1)`
- **Resolusi 3 (`C8` + `C1`, MGU `{ X / gate_1 }`):**
  `¬jalur_mst_terputus(gate_1)` dan `jalur_mst_terputus(gate_1)` saling meniadakan -> **C9:** `¬ditutup_jam_malam(gate_1) ∨ ¬termasuk_mst_siang(gate_1)`
- **Resolusi 4 (`C9` + `C3`):**
  `¬ditutup_jam_malam(gate_1)` dan `ditutup_jam_malam(gate_1)` saling meniadakan -> **C10:** `¬termasuk_mst_siang(gate_1)`
- **Resolusi 5 (`C10` + `C4`):**
  `¬termasuk_mst_siang(gate_1)` dan `termasuk_mst_siang(gate_1)` saling meniadakan -> **C11:** `□` **(Kotak Kosong / Kontradiksi)**
- Tulis kesimpulan pembuktian + **Lesson learnt Tugas B**, lalu gabungkan hasil Kemal (Tugas A1), Arsel (Tugas A2), dan Richard (Tugas B1) menjadi paket final Modul 9.

---

## Prompt Siap Pakai untuk AI Afzal
```text
Baca file 00_KONTRAK_BERSAMA.md dan 04_TUGAS_AFZAL.md.
Tolong kerjakan seluruh porsi tugas Afzal di Modul 6, 7, 8, dan 9:
1. Modul 6: Susun kode 3 Queries + 1 uji negatif, penjelasan hasil, dan Lesson learnt Task04.
2. Modul 7: Susun 3 jawaban Analisis Batasan Model HOTS (Loss of Information, Trade-Off Variabel vs Konstanta, dan Batasan Temporal/Spasial) yang spesifik mengacu pada Kasus 28 KBP.
3. Modul 8: Susun analisis detail untuk 5 inferensi resmi Streamlit + 1 query kustom alihkan_patroli(X, Y) (Formulasi FOL, jenis inferensi, dan rantai penalarannya).
4. Modul 9: Susun 5 langkah Pembuktian Resolusi dari C6+C2 sampai C11 = Kotak Kosong (□) lengkap dengan MGU tiap langkah, kesimpulan validitas, dan Lesson learnt Tugas B.
Gunakan bahasa Indonesia yang natural seperti tulisan mahasiswa, dan dilarang memakai em-dash, en-dash, serta titik koma (;).
```

---

## Checklist Selesai (Afzal)
- [ ] Modul 6: Kode 3 Queries + penjelasan + Lesson learnt dikirim ke Kemal.
- [ ] Modul 7: 3 Analisis HOTS khusus KBP dikirim ke Richard.
- [ ] Modul 8: Analisis 5 inferensi + 1 query kustom dikirim ke Arsel.
- [ ] Modul 9: 5 langkah Resolusi sampai Kotak Kosong `□` + Lesson learnt selesai & digabung dengan bagian Kemal, Arsel, dan Richard.
- [ ] Seluruh teks bebas em-dash, en-dash, dan `;`.
