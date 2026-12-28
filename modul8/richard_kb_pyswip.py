from pyswip import Prolog


prolog = Prolog()

# --- 13 Facts ---
facts = [
    "terdampak_banjir(dayeuhkolot)",
    "terdampak_banjir(baleendah)",
    "terdampak_banjir(bojongsoang)",
    "jalan_terendam(dayeuhkolot)",
    "jalan_terendam(baleendah)",
    "padat_penduduk(dayeuhkolot)",
    "padat_penduduk(baleendah)",
    "relawan_kurang(baleendah)",
    "gudang(gedebage)",
    "gudang(cibiru)",
    "stok_menipis(cibiru)",
    "dekat_gudang(dayeuhkolot, cibiru)",
    "dekat_gudang(bojongsoang, gedebage)",
]
for fact in facts:
    prolog.assertz(fact)

# --- 5 Rules ---
rules = [
    "butuh_rute_alternatif(X) :- terdampak_banjir(X), jalan_terendam(X)",
    "prioritas_tinggi(X) :- butuh_rute_alternatif(X), padat_penduduk(X)",
    "butuh_relawan_tambahan(X) :- prioritas_tinggi(X), relawan_kurang(X)",
    "wajib_salur(G) :- gudang(G), dekat_gudang(D, G), prioritas_tinggi(D)",
    "butuh_resuplai(G) :- wajib_salur(G), stok_menipis(G)",
]
for rule in rules:
    prolog.assertz(rule)

# --- 5 Inferensi ---
inferensi = [
    ("Inferensi 1", "butuh_rute_alternatif(X)", "X"),
    ("Inferensi 2", "prioritas_tinggi(X)", "X"),
    ("Inferensi 3", "butuh_relawan_tambahan(X)", "X"),
    ("Inferensi 4", "wajib_salur(G)", "G"),
    ("Inferensi 5", "butuh_resuplai(G)", "G"),
]

for nama, query, variable in inferensi:
    hasil = [solution[variable] for solution in prolog.query(query)]
    print(f"{nama}: ?- {query}.  ->  {hasil}")
