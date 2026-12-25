# Modul 8 - Tugas A: Validitas Kebijakan Pemberantasan Hoax (Kemal)

## 1. Formulasi Logika Orde Pertama (FOL)

Berdasarkan premis kasus penyebaran hoax pemilu pada modul, domain variabel `x` adalah himpunan akun media sosial dengan predikat `SebarHoax(x)`, `Anonim(x)`, `SulitDilacak(x)`, dan `SulitDiberantas(x)`.

- **Premis 1:** `∀x (Anonim(x) → SulitDilacak(x))`
  Setiap akun `x` yang anonim akan sulit dilacak.
- **Premis 2:** `∀x (SebarHoax(x) → Anonim(x))`
  Setiap akun `x` yang menyebarkan hoax terbukti anonim.
- **Premis 3:** `∀x (SulitDilacak(x) → SulitDiberantas(x))`
  Setiap akun `x` yang sulit dilacak akan sulit diberantas.
- **Fakta Spesifik:** `SebarHoax(akun1)`
  Terdapat satu akun spesifik yaitu `akun1` yang menyebarkan hoax.
- **Kesimpulan Argumen:** `SulitDiberantas(akun1)`

---

## 2. Implementasi Prolog (`modul8/TugasA_Hoax.py`)

```python
from pyswip import Prolog

prolog = Prolog()

# Fakta spesifik
prolog.assertz("sebar_hoax(akun1)")

# 3 Rules (tanpa tanda titik di akhir assertz dan dibungkus kurung)
prolog.assertz("(sulit_dilacak(X) :- anonim(X))")
prolog.assertz("(anonim(X) :- sebar_hoax(X))")
prolog.assertz("(sulit_diberantas(X) :- sulit_dilacak(X))")

# Uji inferensi utama (True) dan pembanding (False)
q1 = list(prolog.query("sulit_diberantas(akun1)"))
q2 = list(prolog.query("sulit_diberantas(akun2)"))
```

---

## 3. Hasil Inferensi (Output Terminal)

```text
=== Uji Inferensi Rantai 3 Langkah (Tugas A - Hoax Pemilu) ===
Query 1 - sulit_diberantas(akun1): True
Query 2 (Pembanding False) - sulit_diberantas(akun2): False

Trace akun1 -> anonim: True, sulit_dilacak: True, sulit_diberantas: True
```

---

## 4. Analisis Rantai Penalaran dan Aturan Inferensi

Saat query `sulit_diberantas(akun1)` dijalankan, Prolog bekerja secara mundur (*backward chaining*) dari kesimpulan menuju fakta dasar di Knowledge Base:

1. **Langkah 1 (Cek Premis 3):** Prolog mencocokkan target `sulit_diberantas(akun1)` dengan aturan `sulit_diberantas(X) :- sulit_dilacak(X)`. Variabel `X` diikat menjadi `akun1`, sehingga target baru yang harus dibuktikan adalah `sulit_dilacak(akun1)`.
2. **Langkah 2 (Cek Premis 1):** Target `sulit_dilacak(akun1)` dicocokkan dengan aturan `sulit_dilacak(X) :- anonim(X)`, sehingga target turun lagi menjadi `anonim(akun1)`.
3. **Langkah 3 (Cek Premis 2):** Target `anonim(akun1)` dicocokkan dengan aturan `anonim(X) :- sebar_hoax(X)`, sehingga target terakhir menjadi `sebar_hoax(akun1)`.
4. **Pencocokan Fakta:** Prolog menemukan fakta `sebar_hoax(akun1)` di dalam Knowledge Base. Karena fakta dasar terpenuhi, seluruh rantai balik ke atas terbukti benar (`True`).

Sementara pada **Query 2 (`sulit_diberantas(akun2)`)**, Prolog melakukan penelusuran rantai yang sama sampai target `sebar_hoax(akun2)`. Karena fakta `sebar_hoax(akun2)` tidak ada di Knowledge Base (*Closed World Assumption*), penelusuran gagal dan mengembalikan **`False`**.

### Aturan Inferensi yang Berperan
- **Universal Instantiation (UI):** Mengganti variabel universal `x` pada ketiga premis dengan konstanta spesifik `akun1`.
- **Hypothetical Syllogism (Rantai Implikasi):** Menyambungkan tiga implikasi berurutan: `SebarHoax(x) → Anonim(x)`, `Anonim(x) → SulitDilacak(x)`, dan `SulitDilacak(x) → SulitDiberantas(x)` sehingga membentuk kesimpulan rantai `SebarHoax(x) → SulitDiberantas(x)`.
- **Modus Ponens:** Karena `SebarHoax(akun1)` bernilai benar dan implikasi rantainya benar, maka kesimpulan `SulitDiberantas(akun1)` terbukti sah (*valid*).

---

## 5. Lesson Learnt

Dari Tugas A ini terlihat jelas bahwa argumen kebijakan yang melibatkan beberapa tahap sebab-akibat bisa diuji validitasnya secara otomatis menggunakan Prolog. Walaupun urutan penulisan premis di kode tidak harus sejajar dari atas ke bawah, mesin inferensi Prolog tetap bisa menyambungkan rantai penalaran 3 langkah melalui *backward chaining*, sekaligus tetap mengembalikan `False` untuk akun pembanding yang tidak memiliki fakta pendukung di Knowledge Base.
