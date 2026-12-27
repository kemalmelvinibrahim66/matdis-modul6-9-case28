# Modul 8 - Tugas B: Analisis Inferensi (Afzal)

Analisis ini memakai fakta dan aturan resmi pada `prolog_kb.pl` sesuai kontrak bersama. Variabel `X` dan `Y` mewakili objek portal atau ruas jalan dalam Knowledge Base.

## 1. Query `jalur_mst_terputus(X)`

**Formulasi FOL:**

`∀x ((ditutup_jam_malam(x) ∧ termasuk_mst_siang(x)) → jalur_mst_terputus(x))`

**Jenis inferensi:** Modus Ponens dengan konjungsi pada anteseden.

**Rantai penalaran:** Aturan mensyaratkan sebuah objek ditutup pada jam malam dan termasuk MST siang. Fakta `ditutup_jam_malam(gate_1)` serta `termasuk_mst_siang(gate_1)` memenuhi kedua premis, sehingga diperoleh `jalur_mst_terputus(gate_1)`. Pasangan fakta yang sama untuk `gate_2` menghasilkan `jalur_mst_terputus(gate_2)`. Hasil query adalah `gate_1` dan `gate_2`. Walaupun `ruas_non_mst_barat` tercatat ditutup malam, tidak ada fakta `termasuk_mst_siang(ruas_non_mst_barat)`, jadi objek itu tidak lolos konjungsi.

## 2. Query `wajib_subtree_repair(gate_1)`

**Formulasi FOL untuk rantai aturan:**

1. `∀x ((ditutup_jam_malam(x) ∧ termasuk_mst_siang(x)) → jalur_mst_terputus(x))`
2. `∀x ((jalur_mst_terputus(x) ∧ portal_sekunder(x)) → komponen_terpisah(x))`
3. `∀x ((komponen_terpisah(x) ∧ ∃y memiliki_pengganti(x, y)) → wajib_subtree_repair(x))`

**Jenis inferensi:** Rantai inferensi tiga aturan dengan Modus Ponens.

**Rantai penalaran:** Untuk `gate_1`, fakta penutupan malam dan keanggotaannya pada MST menghasilkan `jalur_mst_terputus(gate_1)`. Bersama fakta `portal_sekunder(gate_1)`, aturan kedua menyimpulkan `komponen_terpisah(gate_1)`. Selanjutnya, fakta `memiliki_pengganti(gate_1, ruas_n05_n06)` memenuhi syarat adanya jalur pengganti. Aturan ketiga lalu menyimpulkan `wajib_subtree_repair(gate_1)`. Query berhasil dan menghasilkan `True`.

## 3. Query `cut_edge_layak(X, Y)`

**Formulasi FOL:**

`∀x∀y ((wajib_subtree_repair(x) ∧ memiliki_pengganti(x, y) ∧ jalur_darat_aman(y) ∧ ¬jalur_terhalang_danau(y)) → cut_edge_layak(x, y))`

Pada Prolog, syarat `¬jalur_terhalang_danau(y)` ditulis sebagai `\+ jalur_terhalang_danau(Y)`. Ini adalah *negation as failure*, yaitu syarat dianggap terpenuhi apabila Prolog gagal membuktikan bahwa jalur tersebut terhalang danau.

**Jenis inferensi:** Rantai inferensi, relasi dua variabel, konjungsi, dan negation as failure.

**Rantai penalaran:** Untuk `gate_1`, aturan-aturan sebelumnya membuktikan `wajib_subtree_repair(gate_1)`. Fakta jalur penggantinya adalah `ruas_n05_n06`, dan jalur itu tercatat `jalur_darat_aman`. Tidak ada fakta yang menyatakan ruas tersebut terhalang danau, sehingga pemeriksaan `\+ jalur_terhalang_danau(ruas_n05_n06)` berhasil. Dengan demikian diperoleh `cut_edge_layak(gate_1, ruas_n05_n06)`. Proses serupa menghasilkan `cut_edge_layak(gate_2, ruas_n08_n10)`. Query mengembalikan pasangan `(gate_1, ruas_n05_n06)` dan `(gate_2, ruas_n08_n10)`. `ruas_lintas_danau` tidak menjadi hasil karena tercatat sebagai jalur yang terhalang danau.

## 4. Query `tidak_perlu_repair(X)`

**Formulasi FOL untuk aturan:**

`∀x ((ditutup_jam_malam(x) ∧ ¬termasuk_mst_siang(x)) → tidak_perlu_repair(x))`

Dalam implementasi Prolog, premis kedua memakai `\+ termasuk_mst_siang(X)`. Negasi ini berarti Prolog tidak menemukan bukti bahwa objek termasuk MST siang, bukan pernyataan negasi klasik yang berdiri sendiri.

**Jenis inferensi:** Negation as failure dan *Closed World Assumption*.

**Rantai penalaran:** `ruas_non_mst_barat` memenuhi fakta `ditutup_jam_malam(ruas_non_mst_barat)`. Tidak ada fakta `termasuk_mst_siang(ruas_non_mst_barat)`, sehingga pemeriksaan dengan `\+` berhasil dan aturan menyimpulkan `tidak_perlu_repair(ruas_non_mst_barat)`. `gate_1` dan `gate_2` tidak masuk hasil karena keduanya memiliki fakta `termasuk_mst_siang`, sehingga premis negasi gagal. Hasil query adalah `ruas_non_mst_barat`.

## 5. Query `wajib_subtree_repair(ruas_non_mst_barat)`

**Formulasi FOL yang mendukung query:**

`∀x ((ditutup_jam_malam(x) ∧ termasuk_mst_siang(x)) → jalur_mst_terputus(x))`

`∀x ((jalur_mst_terputus(x) ∧ portal_sekunder(x)) → komponen_terpisah(x))`

`∀x ((komponen_terpisah(x) ∧ ∃y memiliki_pengganti(x, y)) → wajib_subtree_repair(x))`

**Jenis inferensi:** Pengujian kondisi negatif berdasarkan *Closed World Assumption*.

**Rantai penalaran:** Untuk membuktikan query, Prolog perlu membuktikan `komponen_terpisah(ruas_non_mst_barat)` dan menemukan jalur pengganti. Pembuktian kondisi terpisah bergantung pada `jalur_mst_terputus(ruas_non_mst_barat)`, yang memerlukan kedua fakta `ditutup_jam_malam` dan `termasuk_mst_siang`. Fakta penutupan malam tersedia, tetapi fakta keanggotaan MST tidak ada. Karena konjungsi pada aturan pertama gagal, rantai pembuktian berhenti dan query bernilai `False`. Ini sesuai model bahwa penutupan sisi non-MST tidak memutus MST dan tidak memerlukan *subtree repair*.

## 6. Query Kustom `alihkan_patroli(X, Y)`

**Formulasi FOL:**

`∀x∀y ((komponen_terpisah(x) ∧ cut_edge_layak(x, y)) → alihkan_patroli(x, y))`

**Jenis inferensi:** Rantai kebijakan akhir yang menggabungkan kesimpulan komponen terpisah dengan relasi sisi pengganti yang layak.

**Rantai penalaran:** Untuk `gate_1`, aturan sebelumnya membuktikan `komponen_terpisah(gate_1)` dan `cut_edge_layak(gate_1, ruas_n05_n06)`. Kedua premis memenuhi aturan pengalihan, sehingga diperoleh `alihkan_patroli(gate_1, ruas_n05_n06)`. Dengan cara yang sama, hasil kedua adalah `alihkan_patroli(gate_2, ruas_n08_n10)`. Query mengembalikan pasangan `(gate_1, ruas_n05_n06)` dan `(gate_2, ruas_n08_n10)`.

## Kesimpulan dan Lesson Learnt

Hasil query memperlihatkan bahwa aturan Prolog dapat menurunkan keputusan dari fakta-fakta yang saling berhubungan. Gate 1 dan Gate 2 masuk MST siang, sehingga penutupannya memicu rantai inferensi sampai keputusan perbaikan dan pengalihan patroli. Sebaliknya, `ruas_non_mst_barat` tidak memiliki fakta keanggotaan MST, sehingga tidak memicu perbaikan. Operator `\+` membantu memilih objek yang tidak terbukti termasuk MST dan menolak jalur yang terbukti terhalang danau. Dengan demikian, hasil `True` dan `False` sama-sama menunjukkan bagaimana aturan membedakan kasus yang memerlukan perbaikan dari kasus yang tidak memerlukannya berdasarkan isi Knowledge Base.
