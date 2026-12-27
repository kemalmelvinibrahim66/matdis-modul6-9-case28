# Modul 6 - Task04: Inferensi (Afzal)

## Query dan Hasil

| No. | Query | Hasil | Keterangan |
| :--- | :--- | :--- | :--- |
| 1 | `disrupsi_mst_malam` | True | Gate 1 ditutup malam dan merupakan bagian MST siang sehingga disrupsi terpenuhi. |
| 2 | `butuh_subtree_repair` | True | Rantai disrupsi malam, tiga komponen, dan jalur arteri terpenuhi. |
| 3 | `mst_utuh_tanpa_repair` | False | Fakta `gate_1_terbuka_malam` tidak ada pada Knowledge Base. |

## Penjelasan Inferensi

Query pertama memanggil rule:

`disrupsi_mst_malam :- gate_1_ditutup_malam, gate_1_masuk_mst_siang`

Fakta `gate_1_ditutup_malam` dan `gate_1_masuk_mst_siang` sama-sama ada. Karena kedua premis bernilai benar, rule menghasilkan `disrupsi_mst_malam` bernilai True.

Query kedua memanggil rule:

`butuh_subtree_repair :- disrupsi_mst_malam, mst_terpecah_3_komponen, tersedia_jalur_arteri`

Tiga premis tersedia pada Knowledge Base. Nilai `disrupsi_mst_malam` berasal dari query dan rule sebelumnya, sedangkan `mst_terpecah_3_komponen` dan `tersedia_jalur_arteri` merupakan fakta. Karena semua premis terpenuhi, kesimpulan `butuh_subtree_repair` bernilai True.

Query ketiga memanggil rule:

`mst_utuh_tanpa_repair :- gate_1_terbuka_malam, node_0_pos_komando`

Fakta `node_0_pos_komando` ada, tetapi `gate_1_terbuka_malam` tidak pernah ditambahkan ke Knowledge Base. Berdasarkan Closed World Assumption, proposisi yang tidak tercatat dianggap False. Oleh karena itu, konjungsi pada rule tidak terpenuhi dan query `mst_utuh_tanpa_repair` bernilai False.

Kasus ini sengaja membedakan kondisi siang dari kondisi malam. Pada jam malam, Gate 1 tertutup dan pos komando tidak membuat MST tetap utuh tanpa proses repair.

## Lesson Learnt Task04_Inferensi

Task ini menunjukkan bahwa Prolog dapat menurunkan kesimpulan melalui premis yang terhubung dengan rule. Query tidak hanya menghasilkan nilai benar atau salah, tetapi juga membuktikan apakah seluruh rantai fakta pada rule benar.

Query pembanding perlu dipertahankan agar Knowledge Base tidak menghasilkan True untuk semua kondisi. Pada kasus ini, `gate_1_terbuka_malam` menjadi pembanding yang sengaja tidak dideklarasikan. Tanpa pembanding, tidak terlihat bahwa model mampu membedakan jalur yang benar-benar tertutup dari kondisi pembuka atau jalur non-MST.
