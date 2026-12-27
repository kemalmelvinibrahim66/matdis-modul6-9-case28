# Laporan Modul 9: Unifikasi dan Resolusi

Kasus yang dianalisis adalah penutupan portal siskamling pada jaringan Minimum Spanning Tree (MST) Zona Inti Kota Baru Parahyangan. Analisis menggunakan aturan dan fakta pada kontrak bersama kelompok.

## Tugas A: Unifikasi dan MGU

### Goal `komponen_terpisah(gate_1)`

Aturan yang digunakan:

```prolog
komponen_terpisah(X) :-
    jalur_mst_terputus(X),
    portal_sekunder(X).

jalur_mst_terputus(Y) :-
    ditutup_jam_malam(Y),
    termasuk_mst_siang(Y).
```

Fakta yang diperlukan:

```prolog
ditutup_jam_malam(gate_1).
termasuk_mst_siang(gate_1).
portal_sekunder(gate_1).
```

Prolog memulai pembuktian dari goal `komponen_terpisah(gate_1)`.

1. Goal dicocokkan dengan kepala aturan `komponen_terpisah(X)`. Kedua predikat memiliki nama dan jumlah argumen yang sama. Argumen `gate_1` disatukan dengan variabel `X`, sehingga MGU pertama adalah `{X ↦ gate_1}`. Subgoal yang tersisa adalah `jalur_mst_terputus(gate_1)` dan `portal_sekunder(gate_1)`.
2. Subgoal `jalur_mst_terputus(gate_1)` dicocokkan dengan kepala aturan pertama. Variabel aturan itu ditulis `Y` agar terpisah dari variabel aturan sebelumnya. Unifikasi menghasilkan MGU kedua `{Y ↦ gate_1}`. Subgoal baru menjadi `ditutup_jam_malam(gate_1)` dan `termasuk_mst_siang(gate_1)`.
3. Ketiga subgoal, yaitu `ditutup_jam_malam(gate_1)`, `termasuk_mst_siang(gate_1)`, dan `portal_sekunder(gate_1)`, cocok dengan fakta yang tersedia. MGU untuk pencocokan fakta-fakta tersebut adalah `{}` karena tidak ada variabel tersisa yang perlu diikat. Semua subgoal berhasil, jadi goal bernilai `True`.

### Kasus pembanding `komponen_terpisah(ruas_non_mst_barat)`

Goal ini dapat dicocokkan dengan kepala aturan `komponen_terpisah(X)` menggunakan MGU `{X ↦ ruas_non_mst_barat}`. Subgoal `jalur_mst_terputus(ruas_non_mst_barat)` kemudian dicocokkan dengan aturan berikutnya. Setelah variabel aturan tersebut diikat menjadi `ruas_non_mst_barat`, Prolog perlu membuktikan `ditutup_jam_malam(ruas_non_mst_barat)` dan `termasuk_mst_siang(ruas_non_mst_barat)`.

Fakta penutupan malam tersedia, tetapi fakta `termasuk_mst_siang(ruas_non_mst_barat)` tidak ada. Karena itu subgoal tersebut gagal, rantai pembuktian berhenti, dan goal bernilai `False` berdasarkan *Closed World Assumption*. Walaupun fakta `portal_sekunder(ruas_non_mst_barat)` tersedia, fakta itu saja tidak cukup untuk membuktikan goal.

### Lesson learnt Tugas A

Unifikasi mencocokkan struktur predikat dan mengikat variabel dengan term yang sesuai. MGU memberikan substitusi paling umum yang membuat dua ekspresi cocok. Dalam rantai aturan, goal yang berhasil dicocokkan belum tentu terbukti benar karena semua subgoal pada badan aturan juga harus berhasil. Kasus `ruas_non_mst_barat` menunjukkan bahwa satu fakta yang tidak tersedia dapat menghentikan rantai inferensi dan menghasilkan `False`.

## Tugas B: Konversi CNF dan Pembuktian Resolusi

Goal yang akan dibuktikan adalah:

```text
komponen_terpisah(gate_1)
```

Aturan dan fakta yang digunakan:

```prolog
jalur_mst_terputus(X) :-
    ditutup_jam_malam(X),
    termasuk_mst_siang(X).

komponen_terpisah(X) :-
    jalur_mst_terputus(X),
    portal_sekunder(X).

ditutup_jam_malam(gate_1).
termasuk_mst_siang(gate_1).
portal_sekunder(gate_1).
```

### Konversi ke bentuk klausa

Implikasi dengan konjungsi pada anteseden diubah menggunakan ekuivalensi `(A ∧ B) → C ≡ ¬A ∨ ¬B ∨ C`. Variabel pada klausa dianggap terkuantifikasi universal.

- **C1, Rule 1**

  `¬ditutup_jam_malam(X) ∨ ¬termasuk_mst_siang(X) ∨ jalur_mst_terputus(X)`

- **C2, Rule 2**

  `¬jalur_mst_terputus(X) ∨ ¬portal_sekunder(X) ∨ komponen_terpisah(X)`

- **C3, Fact 1**

  `ditutup_jam_malam(gate_1)`

- **C4, Fact 2**

  `termasuk_mst_siang(gate_1)`

- **C5, Fact 3**

  `portal_sekunder(gate_1)`

Untuk pembuktian dengan resolusi, tambahkan negasi goal sebagai klausa unit:

- **C6, Negasi Goal**

  `¬komponen_terpisah(gate_1)`

Variabel dari klausa yang berasal dari aturan diperlakukan sebagai variabel terpisah saat resolusi. Setiap langkah memilih dua literal komplementer, menyatukan argumennya dengan MGU, lalu menghasilkan klausa resolven.

### Lima langkah resolusi

1. **Resolusi C6 dengan C2**

   Literal komplementer adalah `¬komponen_terpisah(gate_1)` dan `komponen_terpisah(X)`. MGU: `{X ↦ gate_1}`.

   **C7:** `¬jalur_mst_terputus(gate_1) ∨ ¬portal_sekunder(gate_1)`

2. **Resolusi C7 dengan C5**

   Literal komplementer adalah `¬portal_sekunder(gate_1)` dan `portal_sekunder(gate_1)`. MGU: `{}`.

   **C8:** `¬jalur_mst_terputus(gate_1)`

3. **Resolusi C8 dengan C1**

   Literal komplementer adalah `¬jalur_mst_terputus(gate_1)` dan `jalur_mst_terputus(X)`. MGU: `{X ↦ gate_1}`.

   **C9:** `¬ditutup_jam_malam(gate_1) ∨ ¬termasuk_mst_siang(gate_1)`

4. **Resolusi C9 dengan C3**

   Literal komplementer adalah `¬ditutup_jam_malam(gate_1)` dan `ditutup_jam_malam(gate_1)`. MGU: `{}`.

   **C10:** `¬termasuk_mst_siang(gate_1)`

5. **Resolusi C10 dengan C4**

   Literal komplementer adalah `¬termasuk_mst_siang(gate_1)` dan `termasuk_mst_siang(gate_1)`. MGU: `{}`.

   **C11:** `□`

### Kesimpulan dan Lesson learnt Tugas B

Resolusi menghasilkan klausa kosong `□`, yaitu kontradiksi yang muncul dari basis pengetahuan bersama negasi goal. Maka negasi goal tidak dapat dipertahankan, sehingga goal `komponen_terpisah(gate_1)` terbukti mengikuti fakta dan aturan yang digunakan.

Latihan ini menunjukkan bahwa aturan FOL dapat diubah menjadi klausa CNF, lalu diuji melalui resolusi dengan menambahkan negasi goal. Unifikasi membantu menyamakan variabel aturan dengan konstanta pada fakta, sedangkan resolusi menggabungkan klausa sampai pembuktian selesai atau tidak dapat dilanjutkan. Hasil pembuktian bergantung pada fakta yang benar-benar tersedia di basis pengetahuan.
