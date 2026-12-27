# Modul 6 - Task03a: Facts Proposisional (Arsel)

Facts berikut merangkum sepuluh akar masalah pada Fishbone Kasus 28, yaitu penutupan portal siskamling yang memengaruhi konektivitas jaringan patroli malam di Zona Inti Kota Baru Parahyangan.

| No. | Nama fakta | Makna dalam Kasus 28 |
| --- | --- | --- |
| 1 | `gate_1_ditutup_malam` | Petugas menutup Gate 1 pada pukul 23.00 sampai 05.00 WIB. |
| 2 | `gate_2_ditutup_malam` | Petugas menutup Gate 2 pada pukul 23.00 sampai 05.00 WIB. |
| 3 | `gate_1_masuk_mst_siang` | Gate 1 menghubungkan `n04` dan `n06` dengan panjang 115 meter, lebih pendek daripada jalur pengganti 355 meter. Karena itu, ruas ini terpilih sebagai bagian MST siang. |
| 4 | `gate_2_masuk_mst_siang` | Gate 2 menghubungkan `n08` dan `n16` dengan panjang 240 meter, lebih pendek daripada jalur pengganti 265 meter. Karena itu, ruas ini terpilih sebagai bagian MST siang. |
| 5 | `mst_terpecah_3_komponen` | Jika kedua ruas gate pada MST siang dihapus sebelum perbaikan, jaringan terpecah menjadi tiga komponen berukuran 19, 6, dan 1 simpul. |
| 6 | `jalur_terhalang_danau` | Danau dan aliran air membatasi pilihan ruas penghubung, sehingga jalur pengganti harus mengikuti jalan darat yang tersedia. |
| 7 | `tersedia_jalur_arteri` | Jalan arteri darat tersedia sebagai jalur alternatif untuk menyambungkan kembali jaringan patroli. |
| 8 | `node_0_pos_komando` | Node `n00` di Gerbang Jl. Gelap Nyawang menjadi Pos Komando Utara dan pusat pemantauan. |
| 9 | `terdapat_bobot_kembar` | Ruas `n09-n10` dan `n09-n11` masing-masing memiliki bobot 210 meter. |
| 10 | `node_04_derajat_satu` | Setelah Gate 1 ditutup, `n04` hanya tersambung ke `n03`, sehingga ruas `n03-n04` menjadi bridge baru pada topologi MST. |

## Implementasi `assertz`

Titik penutup tidak disertakan di dalam string `assertz`, sesuai aturan kontrak bersama.

```python
prolog.assertz("gate_1_ditutup_malam")
prolog.assertz("gate_2_ditutup_malam")
prolog.assertz("gate_1_masuk_mst_siang")
prolog.assertz("gate_2_masuk_mst_siang")
prolog.assertz("mst_terpecah_3_komponen")
prolog.assertz("jalur_terhalang_danau")
prolog.assertz("tersedia_jalur_arteri")
prolog.assertz("node_0_pos_komando")
prolog.assertz("terdapat_bobot_kembar")
prolog.assertz("node_04_derajat_satu")
```

## Closed World Assumption

Knowledge Base hanya menganggap benar fakta yang dimasukkan. Fakta `gate_1_terbuka_malam` dan `jalur_lintasi_danau_valid` sengaja tidak dimasukkan, sehingga query terhadap kedua fakta itu bernilai `False` menurut Closed World Assumption. Dengan demikian, model membedakan keadaan malam yang benar-benar tercatat dari kondisi pembanding yang tidak didukung fakta.
