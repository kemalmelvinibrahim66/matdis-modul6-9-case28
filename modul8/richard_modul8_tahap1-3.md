# Modul 8 Tugas B — Tahap 1–3

**Topik:** Optimasi Distribusi Bantuan Sosial saat Banjir di Bandung Selatan

## Tahap 1: Brainstorming dan Knowledge Base

### Tabel predikat

| Nama predikat | Arti | Contoh pemakaian |
|---|---|---|
| `terdampak_banjir/1` | Daerah mengalami dampak banjir | `terdampak_banjir(dayeuhkolot)` |
| `jalan_terendam/1` | Jalan utama di daerah terendam | `jalan_terendam(baleendah)` |
| `padat_penduduk/1` | Daerah memiliki kepadatan penduduk yang tinggi | `padat_penduduk(dayeuhkolot)` |
| `relawan_kurang/1` | Daerah kekurangan relawan lapangan | `relawan_kurang(baleendah)` |
| `gudang/1` | Objek adalah gudang bantuan | `gudang(cibiru)` |
| `stok_menipis/1` | Stok bantuan di gudang menipis | `stok_menipis(cibiru)` |
| `dekat_gudang/2` | Daerah berada dekat dengan gudang | `dekat_gudang(dayeuhkolot, cibiru)` |

### Tabel konstanta

| Konstanta | Jenis | Makna |
|---|---|---|
| `dayeuhkolot` | Daerah | Daerah terdampak banjir |
| `baleendah` | Daerah | Daerah terdampak banjir |
| `bojongsoang` | Daerah | Daerah terdampak banjir |
| `gedebage` | Gudang | Gudang bantuan |
| `cibiru` | Gudang | Gudang bantuan |

### Tabel fakta

| Fakta | Arti natural | Status khusus |
|---|---|---|
| `terdampak_banjir(dayeuhkolot)` | Dayeuhkolot terdampak banjir | — |
| `terdampak_banjir(baleendah)` | Baleendah terdampak banjir | — |
| `terdampak_banjir(bojongsoang)` | Bojongsoang terdampak banjir | — |
| `jalan_terendam(dayeuhkolot)` | Jalan utama Dayeuhkolot terendam | Fakta spesifik untuk inferensi |
| `jalan_terendam(baleendah)` | Jalan utama Baleendah terendam | Fakta spesifik untuk inferensi |
| `padat_penduduk(dayeuhkolot)` | Dayeuhkolot padat penduduk | Fakta spesifik untuk inferensi |
| `padat_penduduk(baleendah)` | Baleendah padat penduduk | Fakta spesifik untuk inferensi |
| `relawan_kurang(baleendah)` | Relawan lapangan di Baleendah kurang | Fakta spesifik untuk inferensi |
| `gudang(gedebage)` | Gedebage adalah gudang bantuan | — |
| `gudang(cibiru)` | Cibiru adalah gudang bantuan | — |
| `stok_menipis(cibiru)` | Stok bantuan di Cibiru menipis | Fakta spesifik untuk inferensi |
| `dekat_gudang(dayeuhkolot, cibiru)` | Dayeuhkolot dekat Gudang Cibiru | — |
| `dekat_gudang(bojongsoang, gedebage)` | Bojongsoang dekat Gudang Gedebage | Fakta pembanding negatif |

Fakta `jalan_terendam(bojongsoang)` tidak tersedia. Walaupun Bojongsoang terdampak banjir, fakta tersebut menyebabkan query yang menyebut jalan terendam untuk Bojongsoang bernilai false.

### Tabel rules

| Rule | Arti natural |
|---|---|
| `butuh_rute_alternatif(X) :- terdampak_banjir(X), jalan_terendam(X)` | Daerah yang terdampak banjir dan jalan utamanya terendam membutuhkan rute alternatif. |
| `prioritas_tinggi(X) :- butuh_rute_alternatif(X), padat_penduduk(X)` | Daerah yang membutuhkan rute alternatif dan padat penduduk menjadi prioritas tinggi. |
| `butuh_relawan_tambahan(X) :- prioritas_tinggi(X), relawan_kurang(X)` | Daerah dengan prioritas tinggi yang kekurangan relawan membutuhkan relawan tambahan. |
| `wajib_salur(G) :- gudang(G), dekat_gudang(D, G), prioritas_tinggi(D)` | Gudang wajib menyalurkan bantuan apabila gudang tersebut berdekatan dengan daerah berprioritas tinggi. |
| `butuh_resuplai(G) :- wajib_salur(G), stok_menipis(G)` | Gudang yang wajib menyalur tetapi stoknya menipis membutuhkan resuplai. |

## Tahap 2: Formulasi FOL dan Implementasi Prolog

### Notasi FOL lima rule

1. `∀x (TerdampakBanjir(x) ∧ JalanTerendam(x) → ButuhRuteAlternatif(x))`
2. `∀x (ButuhRuteAlternatif(x) ∧ PadatPenduduk(x) → PrioritasTinggi(x))`
3. `∀x (PrioritasTinggi(x) ∧ RelawanKurang(x) → ButuhRelawanTambahan(x))`
4. `∀g ∀d (Gudang(g) ∧ DekatGudang(d, g) ∧ PrioritasTinggi(d) → WajibSalur(g))`
5. `∀g (WajibSalur(g) ∧ StokMenipis(g) → ButuhResuplai(g))`

Simbol `∀x` menyatakan bahwa aturan berlaku untuk semua objek dalam domain. Simbol `∧` menyatakan konjungsi atau “dan”; seluruh premis di sisi kiri harus terpenuhi. Simbol `→` menyatakan implikasi; apabila premis terpenuhi, kesimpulan di sisi kanan diturunkan.

Pada R4, variabel `d` digunakan hanya di body. Secara notasi tabel, bentuk `∀d` dapat dipahami setara dengan keberadaan daerah `d` yang memenuhi seluruh syarat dalam konjungsi tersebut. Prolog menggunakan kuantifikasi universial implisit pada variabel rule.

### Implementasi pyswip

Implementasi tersedia pada `richard_kb_pyswip.py`. Script membentuk ulang mesin Prolog, menambahkan 13 fakta dan 5 rule, lalu menjalankan lima query yang ditetapkan.

### Struktur argumen tiga langkah

| Premis | Notasi formal |
|---|---|
| Premis 1 (R1) | `TerdampakBanjir(x) ∧ JalanTerendam(x) → ButuhRuteAlternatif(x)` |
| Premis 2 (R2) | `ButuhRuteAlternatif(x) ∧ PadatPenduduk(x) → PrioritasTinggi(x)` |
| Premis 3 (R3) | `PrioritasTinggi(x) ∧ RelawanKurang(x) → ButuhRelawanTambahan(x)` |
| Fakta spesifik | `TerdampakBanjir(baleendah)`, `JalanTerendam(baleendah)`, `PadatPenduduk(baleendah)`, `RelawanKurang(baleendah)` |
| Kesimpulan | `ButuhRelawanTambahan(baleendah)` |

Template modul biasanya memakai satu predikat untuk setiap premis. Pada kasus ini, setiap rule memakai konjungsi dan memerlukan empat fakta spesifik. Ini tidak mengubah panjang rantai; tetap terdapat tiga rule P1–P3 yang berantai.

### P1–P3 dalam FOL

1. `∀x (TerdampakBanjir(x) ∧ JalanTerendam(x) → ButuhRuteAlternatif(x))`
2. `∀x (ButuhRuteAlternatif(x) ∧ PadatPenduduk(x) → PrioritasTinggi(x))`
3. `∀x (PrioritasTinggi(x) ∧ RelawanKurang(x) → ButuhRelawanTambahan(x))`

Untuk `x = baleendah`, P1 menghasilkan `ButuhRuteAlternatif(baleendah)`, P2 menghasilkan `PrioritasTinggi(baleendah)`, dan P3 menghasilkan `ButuhRelawanTambahan(baleendah)`.

## Tahap 3: Analisis Inferensi

### Inferensi 1: `butuh_rute_alternatif(X)`

**Jenis inferensi:** Modus Ponens dengan konjungsi.

1. Goal `butuh_rute_alternatif(X)` cocok dengan head R1, sehingga Prolog membutuhkan `terdampak_banjir(X)` dan `jalan_terendam(X)`.
2. `terdampak_banjir(X)` cocok dengan fakta `terdampak_banjir(dayeuhkolot)`, lalu `jalan_terendam(dayeuhkolot)` tersedia. R1 terpenuhi dan menghasilkan `X = dayeuhkolot`.
3. Backtracking menghasilkan `X = baleendah`, karena kedua fakta `terdampak_banjir(baleendah)` dan `jalan_terendam(baleendah)` tersedia.
4. `X = bojongsoang` gugur karena tidak ada fakta `jalan_terendam(bojongsoang)`.
5. Hasil: `['dayeuhkolot', 'baleendah']`.

### Inferensi 2: `prioritas_tinggi(X)`

**Jenis inferensi:** Rantai dua langkah (Modus Ponens berantai dengan konjungsi).

1. Goal `prioritas_tinggi(X)` cocok dengan head R2, sehingga Prolog membutuhkan `butuh_rute_alternatif(X)` dan `padat_penduduk(X)`.
2. Subgoal `butuh_rute_alternatif(X)` cocok dengan head R1, sehingga dibutuhkan `terdampak_banjir(X)` dan `jalan_terendam(X)`.
3. Untuk `dayeuhkolot`, fakta terdampak banjir dan jalan terendam tersedia, sehingga R1 terpenuhi.
4. Fakta `padat_penduduk(dayeuhkolot)` tersedia, sehingga R2 terpenuhi dan menghasilkan solusi pertama `X = dayeuhkolot`.
5. Backtracking menghasilkan `X = baleendah`, karena semua fakta pada R1 dan R2 tersedia untuk Baleendah.
6. Bojongsoang gugur karena jalan utamanya tidak terendam. Hasil: `['dayeuhkolot', 'baleendah']`.

### Inferensi 3: `butuh_relawan_tambahan(X)`

**Jenis inferensi:** Rantai tiga langkah (Modus Ponens berantai atau Hypothetical Syllogism).

1. Goal membutuhkan `prioritas_tinggi(X)` dan `relawan_kurang(X)` melalui R3.
2. `prioritas_tinggi(X)` membutuhkan `butuh_rute_alternatif(X)` dan `padat_penduduk(X)` melalui R2.
3. `butuh_rute_alternatif(X)` membutuhkan `terdampak_banjir(X)` dan `jalan_terendam(X)` melalui R1.
4. Untuk Baleendah, semua fakta terbukti: terdampak banjir, jalan terendam, padat penduduk, dan kekurangan relawan.
5. Dayeuhkolot gagal pada premis `relawan_kurang(dayeuhkolot)` karena fakta tersebut tidak tersedia.
6. Bojongsoang gagal karena jalan tidak terendam. Hasil tunggal: `['baleendah']`.

### Inferensi 4: `wajib_salur(G)`

**Jenis inferensi:** Rantai tiga langkah dengan konjungsi dan relasi dua variabel.

1. Goal `wajib_salur(G)` cocok dengan head R4, sehingga dibutuhkan `gudang(G)`, `dekat_gudang(D, G)`, dan `prioritas_tinggi(D)`.
2. Gudang Cibiru diketahui dari `gudang(cibiru)`. Fakta `dekat_gudang(dayeuhkolot, cibiru)` menghubungkan Cibiru dengan Dayeuhkolot.
3. `prioritas_tinggi(dayeuhkolot)` terbukti melalui R2 dan R1.
4. Karena ketiga syarat terpenuhi, R4 menyimpulkan `wajib_salur(cibiru)`.
5. Gedebage tidak menjadi hasil. Fakta `dekat_gudang(bojongsoang, gedebage)` menghubungkan Gedebage dengan Bojongsoang, tetapi Bojongsoang tidak memiliki `prioritas_tinggi` karena jalannya tidak terendam.
6. Hasil: `['cibiru']`.

### Inferensi 5: `butuh_resuplai(G)`

**Jenis inferensi:** Rantai inferensi empat langkah (Modus Ponens berantai).

1. Goal `butuh_resuplai(G)` cocok dengan head R5, sehingga dibutuhkan `wajib_salur(G)` dan `stok_menipis(G)`.
2. `wajib_salur(cibiru)` terbukti dari R4, relasi dekat Gudang Cibiru–Dayeuhkolot, dan `prioritas_tinggi(dayeuhkolot)`.
3. `prioritas_tinggi(dayeuhkolot)` menghasilkan rantai `prioritas_tinggi` ← `butuh_rute_alternatif` ← fakta terdampak banjir dan jalan terendam.
4. Fakta `stok_menipis(cibiru)` tersedia.
5. Kedua premis R5 terpenuhi, sehingga `butuh_resuplai(cibiru)` terbukti.
6. Gudang Gedebage tidak lolos karena tidak memenuhi `wajib_salur(gedebage)`. Hasil: `['cibiru']`.

### Query kustom

Query `butuh_rute_alternatif(bojongsoang)` bernilai false. Bojongsoang memiliki fakta `terdampak_banjir(bojongsoang)`, tetapi tidak ada fakta `jalan_terendam(bojongsoang)`. Karena R1 memerlukan konjungsi kedua fakta, rule tidak dapat terpenuhi.

## Lesson Learnt

Melalui tugas ini, saya mempelajari bahwa Knowledge Base yang konsisten harus dibangun dari predikat dan konstanta yang sama dengan kontrak kelompok. Implementasi Prolog menunjukkan bahwa inferensi bergantung pada urutan rule, fakta, dan konjungsi, bukan pada dugaan. Saya juga memahami bahwa variabel dan backtracking memungkinkan satu rule menghasilkan banyak solusi, sedangkan Closed World Assumption membuat fakta yang tidak tercatat dianggap tidak tersedia. Rantai tiga langkah pada Baleendah membantu membuktikan bahwa kesimpulan akhir dapat ditelusuri secara sistematis dari fakta menuju rule.
