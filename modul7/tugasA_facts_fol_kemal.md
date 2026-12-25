# Modul 7 - Tugas A: Transformasi Predikat dan Struktur (Kemal)

## 1. Facts Berbasis Variabel (Predikat n-ary)

Pada Modul 6, setiap akar masalah masih ditulis sebagai proposisi tunggal tanpa argumen. Di Modul 7 ini, fakta-fakta tersebut diubah menjadi **Predikat n-ary** agar dapat dihubungkan dengan objek spesifik (konstanta seperti `gate_1`, `gate_2`, `ruas_n05_n06`) dan nantinya bisa digeneralisasi menggunakan variabel di dalam Rules.

Selain memasukkan fakta portal yang tertutup dan masuk MST siang (`gate_1` dan `gate_2`), ditambahkan juga **fakta pembanding berstatus negatif/berlawanan** yaitu `ruas_n05_n06` dengan status `terbuka` dan bukan bagian MST siang (`tidak`). Tujuannya agar saat Rules dijalankan, tidak semua objek menghasilkan `True` dan sistem benar-benar bisa menyaring mana ruas yang butuh pengganti dan mana yang tidak.

### Tabel Perbandingan Proposisi (Modul 6) vs Predikat n-ary FOL (Modul 7)

| No | Format Proposisi (Modul 6) | Format Predikat n-ary FOL (Modul 7) | Keterangan |
| :--- | :--- | :--- | :--- |
| 1 | `gate_1_ditutup_malam` | `status_portal(gate_1, tertutup)` | Menyatakan objek `gate_1` berstatus tertutup |
| 2 | `gate_2_ditutup_malam` | `status_portal(gate_2, tertutup)` | Menyatakan objek `gate_2` berstatus tertutup |
| 3 | *(Pembanding kondisi terbuka)* | `status_portal(ruas_n05_n06, terbuka)` | Fakta pembanding untuk menguji hasil `False` pada rule portal tertutup |
| 4 | `gate_1_masuk_mst_siang` | `bagian_mst_siang(gate_1, ya)` | Menyatakan `gate_1` termasuk sisi MST siang |
| 5 | `gate_2_masuk_mst_siang` | `bagian_mst_siang(gate_2, ya)` | Menyatakan `gate_2` termasuk sisi MST siang |
| 6 | *(Pembanding non-MST siang)* | `bagian_mst_siang(ruas_n05_n06, tidak)` | Fakta pembanding bahwa `ruas_n05_n06` bukan bagian MST siang |
| 7 | `tersedia_jalur_arteri` | `jalur_alternatif(gate_1, ruas_n05_n06)` | Relasi biner antara `gate_1` dan jalur pengganti termurahnya |
| 8 | `tersedia_jalur_arteri` | `jalur_alternatif(gate_2, ruas_n08_n10)` | Relasi biner antara `gate_2` dan jalur pengganti termurahnya |

### Implementasi Python (`pyswip`) - Bagian Predikat n-ary
```python
prolog.assertz("status_portal(gate_1, tertutup)")
prolog.assertz("status_portal(gate_2, tertutup)")
prolog.assertz("status_portal(ruas_n05_n06, terbuka)")
prolog.assertz("bagian_mst_siang(gate_1, ya)")
prolog.assertz("bagian_mst_siang(gate_2, ya)")
prolog.assertz("bagian_mst_siang(ruas_n05_n06, tidak)")
prolog.assertz("jalur_alternatif(gate_1, ruas_n05_n06)")
prolog.assertz("jalur_alternatif(gate_2, ruas_n08_n10)")
```

---

## 2. Facts dengan Struktur / Fungtor (5 Facts Data Kuantitatif Graf Berbobot)

Agar representasi Prolog langsung mendukung pemodelan graf berbobot pada Kasus 28 (Zona Inti KBP), lima ruas utama dimodelkan menggunakan predikat `ruas_jalan/4` yang memuat tiga **Struktur (Fungtor)**:
- `ujung(U, V)` untuk menyimpan pasangan simpul ujung sisi `(u, v)` pada graf 26 simpul KBP.
- `panjang(Meter)` untuk menyimpan bobot jarak jalan nyata dalam satuan meter.
- `tipe(Jenis)` untuk membedakan kategori ruas (`shortcut` untuk sisi portal, `arteri` untuk sisi pengganti malam, dan `tie_break` untuk sisi berbobot kembar 210 m).

### Implementasi Python (`pyswip`) - Bagian Struktur / Fungtor
```python
prolog.assertz("ruas_jalan(gate_1, ujung(n04, n06), panjang(115), tipe(shortcut))")
prolog.assertz("ruas_jalan(gate_2, ujung(n08, n16), panjang(240), tipe(shortcut))")
prolog.assertz("ruas_jalan(ruas_n05_n06, ujung(n05, n06), panjang(355), tipe(arteri))")
prolog.assertz("ruas_jalan(ruas_n08_n10, ujung(n08, n10), panjang(265), tipe(arteri))")
prolog.assertz("ruas_jalan(ruas_n09_n10, ujung(n09, n10), panjang(210), tipe(tie_break))")
```

Dengan pemodelan struktur ini, rule pada Tugas B (seperti perbandingan panjang `P1 < P2` dan pengecekan ruas yang berbagi simpul ujung `N`) dapat mengakses langsung atribut numerik dan topologi tiap ruas melalui proses unifikasi Prolog.

---

## 3. Verifikasi Eksekusi (`modul7/tugasA_facts_fol_kemal.py`)

```text
=== Verifikasi Facts Predikat n-ary ===
Portal tertutup: ['gate_1', 'gate_2']
Ruas terbuka (pembanding): ['ruas_n05_n06']

=== Verifikasi Facts Struktur/Fungtor (ruas_jalan/4) ===
- gate_1: (n04, n06), panjang = 115 m, tipe = shortcut
- gate_2: (n08, n16), panjang = 240 m, tipe = shortcut
- ruas_n05_n06: (n05, n06), panjang = 355 m, tipe = arteri
- ruas_n08_n10: (n08, n10), panjang = 265 m, tipe = arteri
- ruas_n09_n10: (n09, n10), panjang = 210 m, tipe = tie_break
```
