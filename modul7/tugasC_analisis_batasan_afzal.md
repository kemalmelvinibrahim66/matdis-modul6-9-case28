# Modul 7 - Tugas C: Analisis Batasan Model (Afzal)

## 1. Analisis Loss of Information

Pernyataan "Penutupan portal jam malam oleh petugas Gate 1 memaksa unit patroli motor memutar melalui jalur arteri" dapat disederhanakan menjadi `status_portal(gate_1, tertutup)`. Fakta itu hanya menyimpan identitas portal dan statusnya. Informasi tentang petugas yang menutup, waktu penutupan pukul 23.00 sampai 05.00 WIB, unit patroli yang terdampak, serta alasan dan dampak perjalanan memutar tidak ikut terwakili.

Penyederhanaan ini juga belum menyimpan besarnya tambahan jarak. Pada Kasus 28, ruas Gate 1 memiliki panjang 115 meter, sedangkan jalur pengganti `ruas_n05_n06` panjangnya 355 meter. Selisih 240 meter tersebut penting untuk menjelaskan dampak penutupan, tetapi tidak dapat diketahui dari `status_portal/2` saja. Jika hanya fakta status portal yang dimodelkan, durasi keterlambatan, kepadatan kendaraan, dan kondisi penerangan malam juga tidak dapat disimpulkan.

Sebagian informasi dapat dipertahankan dengan fakta lain yang lebih terstruktur, seperti `ruas_jalan(gate_1, ujung(n04, n06), panjang(115), tipe(shortcut))` dan `ruas_jalan(ruas_n05_n06, ujung(n05, n06), panjang(355), tipe(arteri))`. Namun, detail yang belum dibuat sebagai fakta atau aturan tetap tidak tersedia bagi Prolog. Karena itu, pemilihan predikat perlu disesuaikan dengan pertanyaan yang ingin dijawab. Jika model perlu menghitung dampak terhadap patroli, relasi pengalihan dan data waktu tempuh juga perlu direpresentasikan.

## 2. Analisis Trade-Off Variabel dan Konstanta

Contoh rule relasional yang digunakan adalah:

```prolog
perlu_pengganti(X, Y) :-
    status_portal(X, tertutup),
    bagian_mst_siang(X, ya),
    jalur_alternatif(X, Y).
```

Variabel `X` mewakili portal yang memenuhi syarat penutupan dan keanggotaan MST siang, sedangkan `Y` mewakili jalur alternatif portal tersebut. Variabel membuat satu rule dapat digunakan untuk lebih dari satu pasangan objek. Dengan fakta pada Kasus 28, query `perlu_pengganti(X, Y)` dapat menemukan pasangan `gate_1` dengan `ruas_n05_n06` serta `gate_2` dengan `ruas_n08_n10`.

Jika rule ditulis khusus untuk `gate_1` dan `ruas_n05_n06`, rule hanya dapat memeriksa pasangan tersebut. Setiap portal baru, misalnya `gate_3`, akan membutuhkan rule tambahan atau perubahan pada rule lama. Dengan variabel, objek baru dapat diperiksa menggunakan rule yang sama setelah fakta tentang status portal, keanggotaan MST, dan jalur alternatifnya ditambahkan.

Pemakaian variabel tetap bergantung pada fakta dan batasan di dalam rule. Variabel tidak membuat objek otomatis memenuhi kesimpulan. Contohnya, `ruas_n05_n06` tidak memenuhi syarat sebagai portal tertutup yang termasuk MST siang karena fakta pembanding menyatakannya terbuka dan bukan bagian MST siang. Query `perlu_pengganti(ruas_n05_n06, Y)` karena itu tidak menghasilkan solusi. Konstanta tetap diperlukan untuk menyatakan objek tertentu pada fakta dan untuk menanyakan objek spesifik, sedangkan variabel membuat aturan inferensi dapat digunakan ulang.

## 3. Analisis Batasan Temporal dan Spasial

Fakta Prolog pada dasarnya dinyatakan tanpa waktu. Fakta `status_portal(gate_1, tertutup)` tidak menjelaskan kapan status itu berlaku. Tanpa argumen atau aturan waktu, Prolog tidak dapat membedakan keadaan Gate 1 pada siang hari dengan keadaan saat event jam malam pukul 23.00 sampai 05.00 WIB.

Informasi waktu dapat dimodelkan sebagai argumen tambahan atau struktur, misalnya `status_portal(gate_1, tertutup, periode(jam(23, 0), jam(5, 0)))`. Aturan yang memeriksa status portal juga perlu membandingkan waktu yang ditanyakan dengan periode tersebut. Karena rentangnya melewati tengah malam, model perlu menetapkan bahwa jam akhir berlaku pada hari berikutnya. Dengan begitu, query dapat membedakan status portal berdasarkan waktu yang diberikan.

Fakta Prolog juga tidak memiliki makna koordinat atau jarak geografis secara bawaan. Struktur `ruas_jalan/4` dalam model ini menyimpan simpul ujung, panjang ruas, dan tipe jalan, tetapi fakta tersebut tidak menjelaskan posisi geografis node maupun hambatan yang ada di antaranya. Salah satu pengembangannya adalah menyimpan posisi node dengan struktur seperti `posisi_node(Node, koordinat(Lat, Lon))`, lalu mengisi `Node`, `Lat`, dan `Lon` dengan konstanta atau nilai koordinat yang terverifikasi. Hubungan dengan hambatan fisik dapat dicatat terpisah, misalnya `jalur_terhalang_danau(ruas_lintas_danau)` atau `bebas_hambatan_air(ruas_n05_n06, ya)`.

Data koordinat dan hambatan membuat aturan dapat menyaring ruas yang tidak layak sebagai jalur pengganti. Namun, Prolog tidak otomatis memahami peta atau menghitung jarak geografis hanya dari nama node. Perhitungan jarak dan pemeriksaan geometri tetap memerlukan data yang sesuai serta aturan atau alat pemrosesan tambahan.
