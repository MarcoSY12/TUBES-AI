import matplotlib.pyplot as plt

from membership import (
    kerusakan_mf,
    volume_mf,
    prioritas_mf
)

from fuzzification import fuzzification
from inference import inference, aggregation
from defuzzification import defuzzification


# Fungsi menggambar membership function
def plot_mf(ax, domain, membership, title, xlabel):

    colors = ["green", "orange", "red"]

    for (kategori, fungsi), color in zip(
        membership.items(), colors
    ):
        ax.plot(
            domain,
            [fungsi(x) for x in domain],
            label=kategori,
            color=color,
            linewidth=2
        )

    ax.set_title(title)
    ax.set_xlabel(xlabel)
    ax.set_ylabel("Derajat Keanggotaan")
    ax.set_ylim(-0.05, 1.05)
    ax.legend()
    ax.grid(alpha=0.3)


# Fungsi visualisasi seluruh grafik
def visualize_system(kerusakan, volume, road_id):

    # Menjalankan proses fuzzy
    fk, fv = fuzzification(kerusakan, volume)
    fp = inference(fk, fv)
    skor = defuzzification(fp)

    # Membuat satu frame berisi empat grafik
    fig, ax = plt.subplots(2, 2, figsize=(14, 9))

    # Domain setiap variabel
    domain_kerusakan = range(101)
    domain_volume = range(0, 25001, 100)
    domain_prioritas = [i / 10 for i in range(1001)]

    # Grafik 1: Tingkat kerusakan
    plot_mf(
        ax[0, 0],
        domain_kerusakan,
        kerusakan_mf,
        "Membership Function Tingkat Kerusakan",
        "Tingkat Kerusakan (%)"
    )

    ax[0, 0].axvline(
        kerusakan,
        color="black",
        linestyle="--",
        label=f"Input: {kerusakan}%"
    )

    ax[0, 0].legend()

    # Grafik 2: Volume lalu lintas
    plot_mf(
        ax[0, 1],
        domain_volume,
        volume_mf,
        "Membership Function Volume Lalu Lintas",
        "Kendaraan per Hari"
    )

    ax[0, 1].axvline(
        volume,
        color="black",
        linestyle="--",
        label=f"Input: {volume}"
    )

    ax[0, 1].legend()

    # Grafik 3: Skor prioritas
    plot_mf(
        ax[1, 0],
        domain_prioritas,
        prioritas_mf,
        "Membership Function Skor Prioritas",
        "Skor Prioritas"
    )

    # Grafik 4: Agregasi
    hasil = [
        aggregation(z, fp)
        for z in domain_prioritas
    ]

    # Membership function output asli
    for kategori, fungsi in prioritas_mf.items():
        ax[1, 1].plot(
            domain_prioritas,
            [fungsi(z) for z in domain_prioritas],
            linestyle="--",
            alpha=0.4,
            label=kategori
        )

    # Hasil agregasi
    ax[1, 1].plot(
        domain_prioritas,
        hasil,
        color="teal",
        linewidth=2,
        label="Agregasi"
    )

    ax[1, 1].fill_between(
        domain_prioritas,
        hasil,
        color="teal",
        alpha=0.3
    )

    # Garis hasil defuzzification
    ax[1, 1].axvline(
        skor,
        color="black",
        linestyle="--",
        label=f"Centroid: {skor:.4f}"
    )

    ax[1, 1].set_title(
        "Hasil Agregasi dan Defuzzification"
    )

    ax[1, 1].set_xlabel("Skor Prioritas")
    ax[1, 1].set_ylabel("Derajat Keanggotaan")
    ax[1, 1].set_ylim(-0.05, 1.05)
    ax[1, 1].legend()
    ax[1, 1].grid(alpha=0.3)

    # Judul utama frame
    fig.suptitle(
        f"Visualisasi Fuzzy Mamdani - {road_id}\n"
        f"Kerusakan: {kerusakan}% | "
        f"Volume: {volume} kendaraan/hari | "
        f"Skor: {skor:.4f}",
        fontsize=14,
        fontweight="bold"
    )

    plt.tight_layout(rect=[0, 0, 1, 0.93])

    # Menyimpan grafik
    plt.savefig("visualisasi_fuzzy.png", dpi=300)

    # Menampilkan seluruh grafik
    plt.show()