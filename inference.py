import matplotlib.pyplot as plt

from membership import prioritas_mf
from rules import rule_base
from fuzzification import fuzzification


# 1. Fungsi inference
def inference(fuzzy_kerusakan, fuzzy_volume):

    fuzzy_prioritas = {
        "Rendah": 0.0,
        "Sedang": 0.0,
        "Tinggi": 0.0
    }

    # Evaluasi seluruh aturan
    for (kerusakan, volume), prioritas in rule_base.items():

        # Operator AND menggunakan MIN
        alpha = min(
            fuzzy_kerusakan[kerusakan],
            fuzzy_volume[volume]
        )

        # Menggabungkan aturan dengan output yang sama
        fuzzy_prioritas[prioritas] = max(
            fuzzy_prioritas[prioritas],
            alpha
        )

    return fuzzy_prioritas


# 2. Fungsi implikasi dan agregasi
def aggregation(z, fuzzy_prioritas):

    hasil = []

    for kategori, fungsi in prioritas_mf.items():

        # Implikasi menggunakan MIN (clipping)
        clipped = min(
            fuzzy_prioritas[kategori],
            fungsi(z)
        )

        hasil.append(clipped)

    # Agregasi menggunakan MAX
    return max(hasil)


# 3. Fungsi visualisasi hasil agregasi
def plot_aggregation(fuzzy_prioritas):

    domain = [i / 10 for i in range(1001)]

    hasil = [
        aggregation(z, fuzzy_prioritas)
        for z in domain
    ]

    plt.figure(figsize=(9, 5))

    # Menampilkan fungsi keanggotaan asli
    for kategori, fungsi in prioritas_mf.items():
        plt.plot(
            domain,
            [fungsi(z) for z in domain],
            linestyle="--",
            label=kategori
        )

    # Menampilkan hasil agregasi
    plt.plot(
        domain,
        hasil,
        color="black",
        label="Agregasi"
    )

    plt.fill_between(
        domain,
        hasil,
        color="teal",
        alpha=0.3
    )

    plt.title("Hasil Fuzzy Inference Mamdani")
    plt.xlabel("Skor Prioritas")
    plt.ylabel("Derajat Keanggotaan")
    plt.ylim(-0.05, 1.05)
    plt.legend()
    plt.grid(alpha=0.3)
    plt.tight_layout()

    plt.savefig("hasil_inference.png", dpi=300)
    plt.show()


# 4. Pengujian program
if __name__ == "__main__":

    kerusakan = 70 # Ini hanya contoh ya, ubah saja
    volume = 8000 # Ini juga, jangan lupa klo mau coba2 disini saja

    # Fuzzification
    fuzzy_kerusakan, fuzzy_volume = fuzzification(
        kerusakan, volume
    )

    # Inference
    fuzzy_prioritas = inference(
        fuzzy_kerusakan,
        fuzzy_volume
    )

    # Menampilkan hasil
    print("=== HASIL FUZZY INFERENCE ===")
    print(f"Kerusakan: {kerusakan}%")
    print(f"Volume: {volume} kendaraan/hari")

    print("\nPrioritas:")

    for kategori, nilai in fuzzy_prioritas.items():
        print(f"{kategori}: {nilai:.4f}")

    # Visualisasi
    plot_aggregation(fuzzy_prioritas)