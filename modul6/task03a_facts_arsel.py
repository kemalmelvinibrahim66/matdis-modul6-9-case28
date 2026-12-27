from pyswip import Prolog


FACTS = [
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

ABSENT_FACTS = [
    "gate_1_terbuka_malam",
    "jalur_lintasi_danau_valid",
]


def build_knowledge_base() -> Prolog:
    prolog = Prolog()
    for fact in ABSENT_FACTS:
        list(prolog.query(f"dynamic({fact}/0)"))
    for fact in FACTS:
        prolog.assertz(fact)
    return prolog


def main() -> None:
    prolog = build_knowledge_base()

    print("Facts Modul 6 Task03a")
    for fact in FACTS:
        result = bool(list(prolog.query(fact)))
        print(f"{fact}: {result}")

    print("\nUji Closed World Assumption")
    for fact in ABSENT_FACTS:
        result = bool(list(prolog.query(fact)))
        print(f"{fact}: {result}")


if __name__ == "__main__":
    main()
