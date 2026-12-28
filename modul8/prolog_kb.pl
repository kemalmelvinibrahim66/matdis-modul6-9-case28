% Kasus 28: Penutupan Portal Siskamling pada MST Zona Inti KBP.
% Basis pengetahuan memuat kondisi valid, pembanding non-MST, dan negasi as failure.

% Facts
portal_sekunder(gate_1).
portal_sekunder(gate_2).
portal_sekunder(ruas_non_mst_barat).

ditutup_jam_malam(gate_1).
ditutup_jam_malam(gate_2).
ditutup_jam_malam(ruas_non_mst_barat).

termasuk_mst_siang(gate_1).
termasuk_mst_siang(gate_2).

memiliki_pengganti(gate_1, ruas_n05_n06).
memiliki_pengganti(gate_2, ruas_n08_n10).
jalur_darat_aman(ruas_n05_n06).
jalur_darat_aman(ruas_n08_n10).
jalur_terhalang_danau(ruas_lintas_danau).

% Rules
jalur_mst_terputus(X) :-
    ditutup_jam_malam(X),
    termasuk_mst_siang(X).

komponen_terpisah(X) :-
    jalur_mst_terputus(X),
    portal_sekunder(X).

wajib_subtree_repair(X) :-
    komponen_terpisah(X),
    memiliki_pengganti(X, _).

cut_edge_layak(X, Y) :-
    wajib_subtree_repair(X),
    memiliki_pengganti(X, Y),
    jalur_darat_aman(Y),
    \+ jalur_terhalang_danau(Y).

alihkan_patroli(X, Y) :-
    komponen_terpisah(X),
    cut_edge_layak(X, Y).

tidak_perlu_repair(X) :-
    ditutup_jam_malam(X),
    \+ termasuk_mst_siang(X).
