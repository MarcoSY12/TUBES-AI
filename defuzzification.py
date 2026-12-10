from fuzzification import fuzzification
from inference import inference, aggregation


# 1. Fungsi defuzzification menggunakan Centroid
def defuzzification(fuzzy_prioritas):

    pembilang = 0.0
    penyebut = 0.0

    # Domain 0-100 dengan interval 0.1
    for i in range(1001):

        z = i / 10

        # Mengambil derajat keanggotaan hasil agregasi
        mu = aggregation(z, fuzzy_prioritas)

        # Menghitung komponen Centroid
        pembilang += z * mu
        penyebut += mu

    # Mengantisipasi pembagian dengan nol
    if penyebut == 0:
        raise ValueError("Tidak ada aturan fuzzy yang aktif.")

    # Menghasilkan skor prioritas
    return pembilang / penyebut


# 2. Pengujian program
if __name__ == "__main__":

    kerusakan = 70 # Duh pokoknya bisa ubah lah ya
    volume = 8000 # Ini juga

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

    # Menampilkan hasil
    print("=== HASIL DEFUZZIFICATION ===")
    print(f"Kerusakan: {kerusakan}%")
    print(f"Volume: {volume} kendaraan/hari")
    print(f"Skor Prioritas: {skor:.4f}")