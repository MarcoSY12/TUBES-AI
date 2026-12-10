from membership import kerusakan_mf, volume_mf


# Fungsi fuzzification
def fuzzification(kerusakan, volume):

    fuzzy_kerusakan = {}
    fuzzy_volume = {}

    # Menghitung keanggotaan tingkat kerusakan
    for kategori, fungsi in kerusakan_mf.items():
        fuzzy_kerusakan[kategori] = fungsi(kerusakan)

    # Menghitung keanggotaan volume lalu lintas
    for kategori, fungsi in volume_mf.items():
        fuzzy_volume[kategori] = fungsi(volume)

    return fuzzy_kerusakan, fuzzy_volume


# Pengujian fungsi
if __name__ == "__main__":

    kerusakan = 70 # Ini sebagai contoh, bisa diubah angkanya
    volume = 8000 # Ini juga sebagai contoh, ubah saja jika mau/pengen(Tidak baku sih)

    fuzzy_kerusakan, fuzzy_volume = fuzzification(
        kerusakan, volume
    )

    print("=== HASIL FUZZIFICATION ===")

    print(f"\nTingkat Kerusakan: {kerusakan}%")

    for kategori, nilai in fuzzy_kerusakan.items():
        print(f"{kategori}: {nilai:.4f}")

    print(f"\nVolume Lalu Lintas: {volume} kendaraan/hari")

    for kategori, nilai in fuzzy_volume.items():
        print(f"{kategori}: {nilai:.4f}")