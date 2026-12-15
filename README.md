# Matdis Lanjut — Modul 6 s.d. 9 (Kasus 28: Portal Siskamling MST KBP)

Repository koordinasi kelompok (**Kemal, Arsel, Richard, Afzal**) untuk pengerjaan **Task Kelompok Modul 6, 7, 8, dan 9** berbasis studi kasus Tugas Besar **Kasus 28: Penutupan Portal Siskamling (Minimum Spanning Tree) — Zona Inti Kota Baru Parahyangan (KBP)**.

---

## Struktur Folder

```text
matdis-modul6-9-case28/
├── koordinasi/          # WAJIB BACA: Kontrak Bersama + Panduan 4 Anggota
│   ├── 00_KONTRAK_BERSAMA.md
│   ├── 01_TUGAS_KEMAL.md
│   ├── 02_TUGAS_ARSEL.md
│   ├── 03_TUGAS_RICHARD.md
│   └── 04_TUGAS_AFZAL.md
├── assets/              # Gambar Fishbone 6M Kasus 28 (untuk ditempel di Modul 6)
├── modul6/              # Logika Proposisi (Task_Kelompok_Modul6.py + laporan.md)
├── modul7/              # FOL & Struktur Berbobot (Task_Kelompok_Modul7.py + laporan.md)
├── modul8/              # Hoax 3-Langkah, prolog_kb.pl, app_inferensi_streamlit.py + screenshots/
└── modul9/              # Analisis Unifikasi (MGU), CNF, & Pembuktian Resolusi (laporan.md)
```

---

## Pembagian Tugas Lintas Modul (Semua Anggota Berkontribusi di Tiap Modul)

| Modul | Kemal | Arsel | Richard | Afzal | Koordinator Gabung |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Modul 6** | Task02 (Definisi Isu & Fishbone) | Task03a (Facts 1–5) | Task03a (Facts 6–10) & Task03b (3 Rules) | Task04 (3 Queries & Verifikasi) | **Kemal** |
| **Modul 7** | Tugas A1 (5 Facts Predikat n-ary) | Tugas A2 (5 Facts Struktur/Fungtor) | Tugas B (3 Rules 2-Variabel & Kode) | Tugas C (3 Analisis HOTS) | **Richard** |
| **Modul 8** | Tugas A (Hoax Pemilu 3-Langkah) | Tugas B1–2 (`prolog_kb.pl` & FOL) | Tugas B4 (UI Streamlit + 3 SS) | Tugas B3–4 (Analisis 5 Inferensi) | **Arsel** |
| **Modul 9** | Tugas A1 (Setup & Unifikasi Goal) | Tugas A2 (Unifikasi Body & Facts) | Tugas B1 (Konversi CNF `C1`–`C6`) | Tugas B2 (5 Langkah Resolusi → `□`) | **Afzal** |

---

## Setup Lingkungan Lokal

1. Pastikan **SWI-Prolog** sudah terpasang dan ada di `PATH` (`swipl --version`).
2. Install dependensi Python:
   ```bash
   pip install -r requirements.txt
   ```
3. Sebelum mulai mengerjakan (atau sebelum kasih prompt ke AI), **WAJIB baca**:
   - `koordinasi/00_KONTRAK_BERSAMA.md`
   - File panduan pribadi kamu di `koordinasi/0X_TUGAS_<NAMA>.md`

---

## Alur Kerja Git (Anti-Konflik)

1. Selalu `git pull origin main` sebelum mulai bekerja.
2. Buat branch per anggota atau per fitur (contoh: `feat/kemal-work`, `feat/arsel-work`, `feat/richard-work`, `feat/afzal-work`).
3. **Jangan commit file `.docx` ke repo** (sudah di-ignore di `.gitignore`). Tulis jawaban dalam `.md` di folder modul masing-masing, lalu setelah final salin ke dokumen `.docx` masing-masing.
4. Pastikan setiap file `.py` dan `.pl` sudah dijalankan dan bebas error sebelum `git push`.
