% --- FACTS (13) ---
terdampak_banjir(dayeuhkolot).
terdampak_banjir(baleendah).
terdampak_banjir(bojongsoang).
jalan_terendam(dayeuhkolot).
jalan_terendam(baleendah).
padat_penduduk(dayeuhkolot).
padat_penduduk(baleendah).
relawan_kurang(baleendah).
gudang(gedebage).
gudang(cibiru).
stok_menipis(cibiru).
dekat_gudang(dayeuhkolot, cibiru).
dekat_gudang(bojongsoang, gedebage).

% --- RULES (5) ---
butuh_rute_alternatif(X)   :- terdampak_banjir(X), jalan_terendam(X).
prioritas_tinggi(X)        :- butuh_rute_alternatif(X), padat_penduduk(X).
butuh_relawan_tambahan(X)  :- prioritas_tinggi(X), relawan_kurang(X).
wajib_salur(G)             :- gudang(G), dekat_gudang(D, G), prioritas_tinggi(D).
butuh_resuplai(G)          :- wajib_salur(G), stok_menipis(G).
