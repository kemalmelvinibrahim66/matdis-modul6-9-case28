from pyswip import Prolog


def build_knowledge_base():
    prolog = Prolog()
    list(prolog.query("dynamic(gate_1_terbuka_malam/0)"))

    facts = [
        "gate_1_ditutup_malam",
        "gate_2_ditutup_malam",
        "gate_1_masuk_mst_siang",
        "gate_2_masuk_mst_siang",
        "mst_terpecah_3_komponen",
        "jalur_terhalang_danau",
        "tersedia_jalur_arteri",
        "node_0_pos_komando",
        "terdapat_bobot_kembar",
        "node_04_derajat_satu",
    ]

    rules = [
        "(disrupsi_mst_malam :- gate_1_ditutup_malam, gate_1_masuk_mst_siang)",
        "(butuh_subtree_repair :- disrupsi_mst_malam, mst_terpecah_3_komponen, tersedia_jalur_arteri)",
        r"(mst_utuh_tanpa_repair :- gate_1_terbuka_malam, node_0_pos_komando)",
    ]

    for fact in facts:
        prolog.assertz(fact)

    for rule in rules:
        prolog.assertz(rule)

    return prolog


def is_true(prolog, query):
    return len(list(prolog.query(query))) > 0


def main():
    prolog = build_knowledge_base()

    queries = [
        ("disrupsi_mst_malam", "True"),
        ("butuh_subtree_repair", "True"),
        ("mst_utuh_tanpa_repair", "False"),
    ]

    print("Hasil Inferensi Modul 6")
    print("=======================")

    for query, expected in queries:
        result = "True" if is_true(prolog, query) else "False"
        status = "sesuai" if result == expected else "tidak sesuai"
        print(f"{query}: {result} ({status}, ekspektasi {expected})")


if __name__ == "__main__":
    main()
