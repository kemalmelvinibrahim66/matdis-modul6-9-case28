# Modul 7 - Tugas A: Transformasi Predikat n-ary dan Struktur/Fungtor (Kemal)
# Sesuai Kontrak Bersama (00_KONTRAK_BERSAMA.md) - Kasus 28 Zona Inti KBP
from pyswip import Prolog


def load_facts_modul7(prolog: Prolog) -> None:
    """Memuat seluruh Facts FOL Modul 7 (Predikat n-ary + Struktur/Fungtor)."""

    # --- Bagian 1: Facts Predikat n-ary (termasuk pembanding terbuka/tidak untuk kasus False) ---
    prolog.assertz("status_portal(gate_1, tertutup)")
    prolog.assertz("status_portal(gate_2, tertutup)")
    prolog.assertz("status_portal(ruas_n05_n06, terbuka)")
    prolog.assertz("bagian_mst_siang(gate_1, ya)")
    prolog.assertz("bagian_mst_siang(gate_2, ya)")
    prolog.assertz("bagian_mst_siang(ruas_n05_n06, tidak)")
    prolog.assertz("jalur_alternatif(gate_1, ruas_n05_n06)")
    prolog.assertz("jalur_alternatif(gate_2, ruas_n08_n10)")

    # --- Bagian 2: 5 Facts dengan Struktur/Fungtor (Data Kuantitatif Graf Berbobot) ---
    prolog.assertz("ruas_jalan(gate_1, ujung(n04, n06), panjang(115), tipe(shortcut))")
    prolog.assertz("ruas_jalan(gate_2, ujung(n08, n16), panjang(240), tipe(shortcut))")
    prolog.assertz("ruas_jalan(ruas_n05_n06, ujung(n05, n06), panjang(355), tipe(arteri))")
    prolog.assertz("ruas_jalan(ruas_n08_n10, ujung(n08, n10), panjang(265), tipe(arteri))")
    prolog.assertz("ruas_jalan(ruas_n09_n10, ujung(n09, n10), panjang(210), tipe(tie_break))")


if __name__ == "__main__":
    prolog = Prolog()
    load_facts_modul7(prolog)

    print("=== Verifikasi Facts Predikat n-ary ===")
    tertutup = [d["X"] for d in prolog.query("status_portal(X, tertutup)")]
    terbuka = [d["X"] for d in prolog.query("status_portal(X, terbuka)")]
    print(f"Portal tertutup: {tertutup}")
    print(f"Ruas terbuka (pembanding): {terbuka}")

    print("\n=== Verifikasi Facts Struktur/Fungtor (ruas_jalan/4) ===")
    for d in prolog.query("ruas_jalan(Nama, ujung(U, V), panjang(P), tipe(T))"):
        print(f"- {d['Nama']}: ({d['U']}, {d['V']}), panjang = {d['P']} m, tipe = {d['T']}")
