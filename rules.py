# Fuzzy Rule Base
# Format: (Kerusakan, Volume): Prioritas

rule_base = {
    ("Ringan", "Rendah"): "Rendah",  # R1
    ("Ringan", "Sedang"): "Rendah",  # R2
    ("Ringan", "Tinggi"): "Sedang",  # R3

    ("Sedang", "Rendah"): "Rendah",  # R4
    ("Sedang", "Sedang"): "Sedang",  # R5
    ("Sedang", "Tinggi"): "Tinggi",  # R6

    ("Berat", "Rendah"): "Sedang",   # R7
    ("Berat", "Sedang"): "Tinggi",   # R8
    ("Berat", "Tinggi"): "Tinggi"    # R9
}


# Menampilkan seluruh aturan
if __name__ == "__main__":
    for i, ((kerusakan, volume), prioritas) in enumerate(
        rule_base.items(), start=1
    ):
        print(
            f"R{i}: IF Kerusakan is {kerusakan} "
            f"AND Volume is {volume} "
            f"THEN Prioritas is {prioritas}"
        )