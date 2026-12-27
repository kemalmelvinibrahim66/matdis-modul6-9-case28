# Laporan Modul 8: Rantai Inferensi dan Basis Pengetahuan Prolog

Kasus 28 membahas penutupan Gate 1 dan Gate 2 pada jaringan Minimum Spanning Tree (MST) patroli Zona Inti Kota Baru Parahyangan. Saat kedua gate ditutup pada pukul 23.00 sampai 05.00 WIB, sisi MST yang hilang perlu diganti dengan ruas darat yang aman. Basis pengetahuan di `prolog_kb.pl` mengikuti fakta Kasus 28 dan aturan pada kontrak bersama.

## Tugas A: Validitas Kebijakan Pemberantasan Hoax

### Formulasi FOL

Domain `x` adalah akun media sosial.

1. `∀x (Anonim(x) → SulitDilacak(x))`
2. `∀x (SebarHoax(x) → Anonim(x))`
3. `∀x (SulitDilacak(x) → SulitDiberantas(x))`
4. Fakta: `SebarHoax(akun1)`
5. Kesimpulan: `SulitDiberantas(akun1)`

Prolog menjalankan rantai dari `sebar_hoax(akun1)` ke `anonim(akun1)`, lalu `sulit_dilacak(akun1)`, dan akhirnya `sulit_diberantas(akun1)`. Maka query `sulit_diberantas(akun1)` bernilai `True`. Untuk `akun2`, tidak ada fakta awal `sebar_hoax(akun2)`, sehingga query `sulit_diberantas(akun2)` bernilai `False` menurut Closed World Assumption. Implementasi dan pengujian tugas ini tersedia di `TugasA_Hoax.py`.

## Tugas B Tahap 1: Knowledge Base Kasus 28

File `prolog_kb.pl` berisi 13 fakta dan 6 aturan. Fakta membedakan dua gate yang termasuk MST siang dari `ruas_non_mst_barat` yang ditutup malam tetapi tidak tercatat sebagai bagian MST. Fakta `jalur_terhalang_danau(ruas_lintas_danau)` digunakan untuk menolak jalur lintas danau. Dua jalur pengganti yang tercatat aman adalah `ruas_n05_n06` dan `ruas_n08_n10`.

### Tabel Struktur Argumen 3 Langkah

| Tahap | Bentuk aturan | Fakta spesifik | Hasil |
| --- | --- | --- | --- |
| 1 | `∀x ((DitutupJamMalam(x) ∧ TermasukMstSiang(x)) → JalurMstTerputus(x))` | `DitutupJamMalam(gate_1)`, `TermasukMstSiang(gate_1)` | `JalurMstTerputus(gate_1)` |
| 2 | `∀x ((JalurMstTerputus(x) ∧ PortalSekunder(x)) → KomponenTerpisah(x))` | `JalurMstTerputus(gate_1)`, `PortalSekunder(gate_1)` | `KomponenTerpisah(gate_1)` |
| 3 | `∀x ((KomponenTerpisah(x) ∧ ∃y MemilikiPengganti(x, y)) → WajibSubtreeRepair(x))` | `KomponenTerpisah(gate_1)`, `MemilikiPengganti(gate_1, ruas_n05_n06)` | `WajibSubtreeRepair(gate_1)` |

Dengan demikian, fakta spesifik yang dipakai adalah `DitutupJamMalam(gate_1)`, `TermasukMstSiang(gate_1)`, `PortalSekunder(gate_1)`, dan `MemilikiPengganti(gate_1, ruas_n05_n06)`. Kesimpulan akhirnya adalah `WajibSubtreeRepair(gate_1)`.

### Formulasi FOL untuk Enam Rules

1. `∀x ((DitutupJamMalam(x) ∧ TermasukMstSiang(x)) → JalurMstTerputus(x))`
2. `∀x ((JalurMstTerputus(x) ∧ PortalSekunder(x)) → KomponenTerpisah(x))`
3. `∀x ((KomponenTerpisah(x) ∧ ∃y MemilikiPengganti(x, y)) → WajibSubtreeRepair(x))`
4. `∀x∀y ((WajibSubtreeRepair(x) ∧ MemilikiPengganti(x, y) ∧ JalurDaratAman(y) ∧ ¬JalurTerhalangDanau(y)) → CutEdgeLayak(x, y))`
5. `∀x∀y ((KomponenTerpisah(x) ∧ CutEdgeLayak(x, y)) → AlihkanPatroli(x, y))`
6. `∀x ((DitutupJamMalam(x) ∧ ¬TermasukMstSiang(x)) → TidakPerluRepair(x))`

Pada Rule 4 dan Rule 6, simbol `¬` mewakili kondisi negasi yang ditulis di Prolog menggunakan negation as failure `\+`. Dalam Prolog, `\+ P` berarti sistem tidak dapat membuktikan `P` dari basis pengetahuan, bukan negasi klasik yang berdiri sendiri.

## Tugas B Tahap 3: Analisis Lima Inferensi

### 1. Query `jalur_mst_terputus(X)`

Aturan pertama mengharuskan objek ditutup malam dan termasuk MST siang. Untuk `gate_1` dan `gate_2`, kedua fakta tersedia, sehingga keduanya menjadi hasil query. `ruas_non_mst_barat` memang ditutup malam, tetapi tidak memiliki fakta `termasuk_mst_siang`, sehingga tidak lolos konjungsi. Hasil: `gate_1` dan `gate_2`.

### 2. Query `wajib_subtree_repair(gate_1)`

Fakta penutupan malam dan keanggotaan MST membuktikan `jalur_mst_terputus(gate_1)`. Bersama fakta `portal_sekunder(gate_1)`, aturan kedua membuktikan `komponen_terpisah(gate_1)`. Fakta `memiliki_pengganti(gate_1, ruas_n05_n06)` memenuhi aturan ketiga. Maka query bernilai `True`.

### 3. Query `cut_edge_layak(X, Y)`

Jalur pengganti setiap gate tercatat sebagai jalur darat aman. Tidak ada fakta yang menyatakan `ruas_n05_n06` atau `ruas_n08_n10` terhalang danau, sehingga negasi as failure dalam Rule 4 berhasil untuk keduanya. Sebaliknya, `ruas_lintas_danau` tercatat terhalang danau dan bukan jalur pengganti aman. Hasil: `(gate_1, ruas_n05_n06)` dan `(gate_2, ruas_n08_n10)`.

### 4. Query `tidak_perlu_repair(X)`

Rule 6 memilih objek yang ditutup malam dan tidak terbukti termasuk MST siang. `ruas_non_mst_barat` memenuhi kondisi tersebut. Gate 1 dan Gate 2 tidak menjadi hasil karena keduanya memiliki fakta keanggotaan MST siang. Hasil: `ruas_non_mst_barat`.

### 5. Query `wajib_subtree_repair(ruas_non_mst_barat)`

Pembuktian `jalur_mst_terputus(ruas_non_mst_barat)` gagal karena tidak tersedia fakta `termasuk_mst_siang(ruas_non_mst_barat)`. Akibatnya, rantai menuju `komponen_terpisah` dan `wajib_subtree_repair` juga gagal. Hasil: `False`, sesuai kondisi bahwa penutupan sisi non-MST tidak menuntut subtree repair.

## Query Kustom `alihkan_patroli(X, Y)`

Aturan kelima mengalihkan patroli jika suatu gate menghasilkan komponen terpisah dan mempunyai cut edge yang layak. Karena dua pasangan gate dan jalur penggantinya memenuhi syarat, hasilnya adalah `(gate_1, ruas_n05_n06)` dan `(gate_2, ruas_n08_n10)`.

## Tugas B Tahap 4: Aplikasi Streamlit

Analisis query di atas menjadi dasar lima inferensi dan satu query kustom pada aplikasi Streamlit. Berkas aplikasi dan tiga screenshot belum tersedia di workspace saat laporan ini disusun. Bagian tersebut perlu dilengkapi setelah deliverable UI dari penanggung jawabnya tersedia, tanpa mengubah fakta maupun aturan dalam `prolog_kb.pl`.

## Kesimpulan

Basis pengetahuan membedakan gate MST yang perlu diperbaiki dari ruas non-MST yang tidak memerlukan repair. Aturan berantai menurunkan keputusan dari fakta, sedangkan `\+` menyaring ruas yang terbukti terhalang atau tidak terbukti masuk MST siang. Hasil positif dan negatif menunjukkan bahwa kesimpulan bergantung pada fakta yang tersedia di Knowledge Base.
