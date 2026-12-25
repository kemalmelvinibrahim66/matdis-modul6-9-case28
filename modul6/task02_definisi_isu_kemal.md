# Modul 6 - Task02: Definisi Isu Kontemporer (Kemal)

## Judul Isu Kontemporer
**Penutupan Portal Siskamling (Minimum Spanning Tree) - Disrupsi Konektivitas Jaringan Patroli Malam pada Zona Inti Kota Baru Parahyangan (KBP)**

---

## Diagram Fishbone 6M (Landasan Pemodelan)

![Diagram Fishbone 6M Kasus 28 Zona Inti KBP](../assets/fishbone_kbp_kasus_28_final.png)

*(Catatan saat menyalin ke dokumen Word: tempel file gambar `assets/fishbone_kbp_kasus_28_final.png` tepat di bawah bagian ini.)*

---

## Narasi Masalah (Berdasarkan Analisis Fishbone 6M)

Di banyak kawasan perumahan modern, kebijakan menutup portal atau gerbang lingkungan pada jam malam sering diterapkan untuk mencegah tindak pencurian. Namun pada praktiknya, penutupan akses potong kompas antar-kluster juga memutus jalur penghubung utama yang dipakai untuk komunikasi dan jangkauan patroli keamanan. Pada Tugas Besar Graf (Kasus 28), kelompok kami memodelkan kondisi nyata ini di **Zona Inti Kota Baru Parahyangan (KBP)** sebagai graf tak berarah berbobot positif dengan **26 simpul aktif (`n00` sampai `n25`)** dan **36 ruas jalan (`|E| = 36`)** yang panjangnya diukur dalam satuan meter.

Pada kondisi **siang hari**, seluruh ruas jalan dan portal terbuka. Pos Komando Utara yang berada di **Node 0 (`n00`, Gerbang Jl. Gelap Nyawang)** dapat terhubung ke seluruh 26 simpul melalui topologi **Minimum Spanning Tree (MST)** siang dengan total panjang **5.175 meter**.

Masalah muncul ketika **event jam malam (pukul 23.00 - 05.00 WIB)** berlangsung dan petugas menutup **2 portal sekunder** yang sebenarnya menjadi jalur pintas di dalam MST siang, yaitu:
1. **Gate 1 (`gate_1`, ruas `n04-n06`)** di sektor barat (Kancahnangkub Utara ke simpang Jl. Kancahnangkub Kidul) sepanjang **115 meter**.
2. **Gate 2 (`gate_2`, ruas `n08-n16`)** di sektor timur (tikungan Jl. Gelap Nyawang / Bumi Pancasona ke sudut barat laut Tatar Jingga) sepanjang **240 meter**.

Berdasarkan pemetaan **Diagram Fishbone 6M**, akar masalah terputusnya konektivitas jaringan patroli malam tersebut berasal dari enam dimensi utama:
- **Man (Pengguna dan Pemicu Event):** Petugas Pos Komando Utara (`n00`) memantau keterhubungan jaringan, sementara petugas Gate 1 dan Gate 2 menutup portal sesuai jadwal jam malam yang langsung memicu perubahan topologi graf bagi unit patroli motor.
- **Methods (Algoritma dan Event):** Pada siang hari MST dibentuk memakai Static Kruskal + Union-Find. Saat kedua sisi gate dihapus pada malam hari, pohon MST siang terpecah menjadi **3 komponen terpisah** (berisi 19 simpul, 6 simpul, dan 1 simpul sendirian yaitu `n08`). Untuk menyambung ulang tanpa menghitung dari nol, dibutuhkan *Dynamic Subtree Repair* yang memilih sisi pengganti (*cut-edge*) termurah.
- **Material (Sisi / Edge E):** Sisi graf hanya boleh mengikuti ruas jalan darat fisik tanpa memotong bangunan atau danau. Karena panjang Gate 1 (115 m) dan Gate 2 (240 m) lebih pendek daripada rute alternatifnya, keduanya otomatis terpilih ke dalam MST siang. Di sisi lain, penutupan ruas non-MST tidak akan memutus topologi MST (`NO_REPAIR_NEEDED`).
- **Environment (Geometri Zona KBP):** Keberadaan danau dan aliran air di sisi barat, timur, dan selatan menghalangi penarikan sisi lintas air, sehingga jalur pengganti harus memutar lewat jalan arteri darat seperti Boulevard Tengah, Jl. Bandung Tempo Dulu, dan Jl. Guru Gantangan.
- **Machine (Simpul / Vertex V):** Pemantauan berpusat di `n00`, dengan `n04-n06` dan `n08-n16` sebagai simpul pengapit portal. Penutupan Gate 1 juga mengakibatkan simpul `n04` turun menjadi berderajat satu sehingga ruas `n03-n04` berubah menjadi *bridge* baru.
- **Measurement (Bobot / Weight w):** Bobot memakai satu satuan panjang rute nyata dalam meter. Setelah disambung ulang melalui jalur pengganti termurah (`n05-n06` sepanjang 355 m dan `n08-n10` sepanjang 265 m), total panjang MST malam naik menjadi **5.440 meter** (bertambah **265 meter**). Selain itu, terdapat bobot kembar sebesar 210 meter pada siklus segitiga `n09-n10-n11` yang memerlukan aturan *tie-break* deterministik.

Melalui Modul 6 ini, sepuluh akar masalah spesifik dari Fishbone di atas akan diterjemahkan ke dalam **Facts** dan **Rules** Logika Proposisi di Prolog (`pyswip`) agar kondisi disrupsi MST malam, kebutuhan *Subtree Repair*, maupun kondisi pembanding yang bernilai `False` dapat diuji secara formal.
