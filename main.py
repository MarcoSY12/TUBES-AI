import pandas as pd
from pathlib import Path

# Ini import dari file python di sebelahnya ya, bukan ambil dari library gitu
from fuzzification import fuzzification
from inference import inference
from defuzzification import defuzzification
from visualization import visualize_system


# Lokasi folder program
BASE_DIR = Path(__file__).resolve().parent


# 1. Membaca dataset
def read_data(filename):

    df = pd.read_excel(filename)

    # Menyesuaikan nama kolom agar lebih sederhana
    df.columns = ["ID", "Kerusakan", "Volume"]

    return df


# 2. Menghitung skor prioritas
def calculate_priority(kerusakan, volume):

    # Fuzzification
    fuzzy_kerusakan, fuzzy_volume = fuzzification(
        kerusakan, volume
    )

    # Inference
    fuzzy_prioritas = inference(
        fuzzy_kerusakan, fuzzy_volume
    )

    # Defuzzification
    skor = defuzzification(fuzzy_prioritas)

    return skor


# 3. Mengurutkan ruas jalan
def rank_roads(df):

    # Mengurutkan seluruh ruas jalan
    hasil = df.sort_values(
        by=["Skor", "Kerusakan", "Volume"],
        ascending=[False, False, False]
    )

    hasil = hasil.reset_index(drop=True)

    # Menambahkan peringkat seluruh ruas jalan
    hasil.insert(
        0,
        "Peringkat",
        range(1, len(hasil) + 1)
    )

    return hasil


# 4. Menyimpan dan menampilkan output
def save_output(df, filename):

    output = df.copy()

    # Menyesuaikan nama kolom output
    output = output.rename(columns={
        "Kerusakan": "Tingkat Kerusakan (%)",
        "Volume": "Volume Lalu Lintas (kendaraan/hari)"
    })

    # Menyimpan hasil ke Excel
    with pd.ExcelWriter(
        filename, engine="openpyxl"
    ) as writer:

        output.to_excel(
            writer,
            index=False,
            sheet_name="Peringkat"
        )

        sheet = writer.sheets["Peringkat"]

        # Format tampilan skor menjadi 4 desimal
        for cell in sheet["E"][1:]:
            cell.number_format = "0.0000"

        # Mengatur lebar kolom
        for column in sheet.columns:
            width = max(
                len(str(cell.value))
                for cell in column
            )
            sheet.column_dimensions[
                column[0].column_letter
            ].width = width + 2

    # Menampilkan hasil di terminal
    print("\n=== 10 PRIORITAS PERBAIKAN JALAN ===")
    print(
        output.to_string(
            index=False,
            float_format=lambda x: f"{x:.4f}"
        )
    )

    print(f"\nOutput berhasil disimpan: {filename.name}")


# 5. Program utama
def main():

    # Membaca dataset
    df = read_data(
        BASE_DIR / "perbaikan_jalan.xlsx"
    )

    print(f"Jumlah ruas jalan: {len(df)}")

    # Menghitung skor seluruh ruas jalan
    df["Skor"] = df.apply(
        lambda row: calculate_priority(
            row["Kerusakan"],
            row["Volume"]
        ),
        axis=1
    )

    # Mengurutkan seluruh 50 ruas jalan
    ranking = rank_roads(df)

    # Menampilkan seluruh ranking
    print("\n=== RANKING SELURUH RUAS JALAN ===")
    print(
        ranking.to_string(
            index=False,
            float_format=lambda x: f"{x:.4f}"
        )
    )

    # Mengambil 10 ruas jalan terbaik
    top_10 = ranking.head(10).copy()

    # Menyimpan 10 terbaik ke Excel
    save_output(
        top_10,
        BASE_DIR / "peringkat.xlsx"
    )

    # Visualisasi ruas jalan peringkat pertama
    best_road = ranking.iloc[0]

    visualize_system(
        best_road["Kerusakan"],
        best_road["Volume"],
        best_road["ID"]
    )


# Menjalankan program utama
if __name__ == "__main__":
    main()

