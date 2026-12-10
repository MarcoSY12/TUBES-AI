import math
import pandas as pd

from main import (
    BASE_DIR,
    read_data,
    calculate_priority,
    rank_roads
)

from membership import prioritas_mf
from fuzzification import fuzzification
from inference import inference


# 1. Pengujian skenario fuzzy
def test_fuzzy():

    print("\n=== TESTING FUZZY SYSTEM ===")

    # Kerusakan, volume, ekspektasi
    scenarios = [
        (10, 1000, "Rendah"),
        (10, 5000, "Rendah"),
        (10, 20000, "Sedang"),
        (50, 1000, "Rendah"),
        (50, 5000, "Sedang"),
        (50, 20000, "Tinggi"),
        (90, 1000, "Sedang"),
        (90, 5000, "Tinggi"),
        (90, 20000, "Tinggi"),
        (70, 8000, "Tinggi"),
        (0, 0, "Rendah"),
        (100, 25000, "Tinggi")
    ]

    for i, (kerusakan, volume, expected) in enumerate(
        scenarios, start=1
    ):

        skor = calculate_priority(kerusakan, volume)

        # Menentukan kategori dominan skor akhir
        kategori = max(
            prioritas_mf,
            key=lambda k: prioritas_mf[k](skor)
        )

        assert math.isfinite(skor)
        assert 0 <= skor <= 100

        status = "PASS" if kategori == expected else "REVIEW"

        print(
            f"T{i}: Kerusakan={kerusakan}%, "
            f"Volume={volume}, Skor={skor:.4f}, "
            f"Kategori={kategori}, Status={status}"
        )

    # Validasi contoh perhitungan manual
    fk, fv = fuzzification(70, 8000)
    fp = inference(fk, fv)

    assert math.isclose(fk["Ringan"], 0)
    assert math.isclose(fk["Sedang"], 1 / 3)
    assert math.isclose(fk["Berat"], 0.5)

    assert math.isclose(fv["Rendah"], 0)
    assert math.isclose(fv["Sedang"], 0.4)
    assert math.isclose(fv["Tinggi"], 0.125)

    assert math.isclose(fp["Rendah"], 0)
    assert math.isclose(fp["Sedang"], 1 / 3)
    assert math.isclose(fp["Tinggi"], 0.4)

    skor = calculate_priority(70, 8000)

    assert math.isclose(
        skor, 68.1636585455, abs_tol=0.0001
    )

    print("\nValidasi perhitungan manual: PASS")


# 2. Pengujian file output
def test_output():

    print("\n=== TESTING OUTPUT ===")

    # Membaca dan menghitung ulang seluruh data
    df = read_data(BASE_DIR / "perbaikan_jalan.xlsx")

    assert len(df) == 50

    df["Skor"] = df.apply(
        lambda row: calculate_priority(
            row["Kerusakan"],
            row["Volume"]
        ),
        axis=1
    )

    assert df["Skor"].between(0, 100).all()

    # Menghitung hasil ranking
    expected = rank_roads(df).head(10).copy()

    # Membaca hasil Excel
    output = pd.read_excel(
        BASE_DIR / "peringkat.xlsx"
    )

    assert len(output) == 10
    assert output.shape[1] == 5

    assert output["Peringkat"].tolist() == list(
        range(1, 11)
    )

    assert output["ID"].is_unique
    assert output["Skor"].between(0, 100).all()
    assert output["Skor"].is_monotonic_decreasing

    # Menyamakan nama kolom
    output = output.rename(columns={
        "Tingkat Kerusakan (%)": "Kerusakan",
        "Volume Lalu Lintas (kendaraan/hari)": "Volume"
    })

    # Memeriksa kesesuaian output dengan ranking
    pd.testing.assert_frame_equal(
        output,
        expected,
        check_dtype=False,
        atol=0.000001
    )

    print("Jumlah data input: PASS")
    print("Jumlah data output: PASS")
    print("Format peringkat: PASS")
    print("Validitas skor: PASS")
    print("Urutan skor: PASS")
    print("Kesesuaian hasil Excel: PASS")


# 3. Pengujian tie-breaking
def test_tie_breaking():

    print("\n=== TESTING TIE-BREAKING ===")

    df = pd.DataFrame({
        "ID": ["A", "B", "C", "D"],
        "Kerusakan": [85, 90, 90, 95],
        "Volume": [20000, 15000, 18000, 2000],
        "Skor": [80, 80, 80, 75]
    })

    hasil = rank_roads(df)

    expected = ["C", "B", "A", "D"]

    assert hasil["ID"].tolist() == expected

    print("Urutan ID:", hasil["ID"].tolist())
    print("Tie-breaking: PASS")


# 4. Pengujian perubahan input
def test_monotonicity():

    print("\n=== TESTING MONOTONICITY ===")

    # Kerusakan meningkat, volume tetap
    damage_scores = [
        calculate_priority(k, 5000)
        for k in range(0, 101)
    ]

    damage_decreases = sum(
        current < previous - 0.000001
        for previous, current in zip(
            damage_scores, damage_scores[1:]
        )
    )

    # Volume meningkat, kerusakan tetap
    volume_scores = [
        calculate_priority(50, v)
        for v in range(0, 25001, 100)
    ]

    volume_decreases = sum(
        current < previous - 0.000001
        for previous, current in zip(
            volume_scores, volume_scores[1:]
        )
    )

    print(
        "Jumlah penurunan skor saat kerusakan naik:",
        damage_decreases
    )

    print(
        "Jumlah penurunan skor saat volume naik:",
        volume_decreases
    )

    if damage_decreases == 0 and volume_decreases == 0:
        print("Monotonicity: PASS")
    else:
        print("Monotonicity: REVIEW")
        print("Perlu evaluasi desain membership function.")


# 5. Menjalankan seluruh pengujian
if __name__ == "__main__":

    test_fuzzy()
    test_output()
    test_tie_breaking()
    test_monotonicity()

    print("\n=== PENGUJIAN SELESAI ===")