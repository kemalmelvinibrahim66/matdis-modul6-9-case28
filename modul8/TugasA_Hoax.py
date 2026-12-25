# Modul 8 - Tugas A: Validitas Kebijakan Pemberantasan Hoax (Rantai Inferensi 3 Langkah)
# PIC: Kemal (sesuai 00_KONTRAK_BERSAMA.md & 01_TUGAS_KEMAL.md)
from pyswip import Prolog

prolog = Prolog()

# --- 1. Mendefinisikan Facts (Fakta Spesifik) ---
# Fakta: akun1 menyebarkan hoax (sedangkan akun2 tidak ada di KB -> False / CWA)
prolog.assertz("sebar_hoax(akun1)")

# --- 2. Mendefinisikan Rules (3 Premis Universal FOL) ---
# Premis 1: Setiap akun X yang Anonim akan Sulit Dilacak
prolog.assertz("(sulit_dilacak(X) :- anonim(X))")

# Premis 2: Setiap akun X yang Menyebarkan Hoax terbukti Anonim
prolog.assertz("(anonim(X) :- sebar_hoax(X))")

# Premis 3: Setiap akun X yang Sulit Dilacak akan Sulit Diberantas
prolog.assertz("(sulit_diberantas(X) :- sulit_dilacak(X))")

# --- 3. Menjalankan Query Inferensi (True & Pembanding False) ---
print("=== Uji Inferensi Rantai 3 Langkah (Tugas A - Hoax Pemilu) ===")

q1 = list(prolog.query("sulit_diberantas(akun1)"))
print(f"Query 1 - sulit_diberantas(akun1): {bool(q1)}")

q2 = list(prolog.query("sulit_diberantas(akun2)"))
print(f"Query 2 (Pembanding False) - sulit_diberantas(akun2): {bool(q2)}")

# Verifikasi penelusuran tiap tahap untuk akun1
step1 = bool(list(prolog.query("anonim(akun1)")))
step2 = bool(list(prolog.query("sulit_dilacak(akun1)")))
step3 = bool(list(prolog.query("sulit_diberantas(akun1)")))
print(f"\nTrace akun1 -> anonim: {step1}, sulit_dilacak: {step2}, sulit_diberantas: {step3}")

# Pembersihan memori Prolog
prolog.retractall("sebar_hoax(_)")
prolog.retractall("anonim(_)")
prolog.retractall("sulit_dilacak(_)")
prolog.retractall("sulit_diberantas(_)")
