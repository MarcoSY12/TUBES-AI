import matplotlib.pyplot as plt


# 1. Fungsi keanggotaan segitiga
def triangular(x, a, b, c):
    if x <= a or x >= c:
        return 0.0
    elif x <= b:
        return (x - a) / (b - a)
    else:
        return (c - x) / (c - b)


# 2. Fungsi keanggotaan trapesium
def trapezoidal(x, a, b, c, d):
    if x < a or x > d:
        return 0.0
    elif b <= x <= c:
        return 1.0
    elif x < b:
        return (x - a) / (b - a)
    else:
        return (d - x) / (d - c)


# 3. Membership function tingkat kerusakan
kerusakan_mf = {
    "Ringan": lambda x: trapezoidal(x, 0, 0, 20, 40),
    "Sedang": lambda x: triangular(x, 20, 50, 80),
    "Berat": lambda x: trapezoidal(x, 60, 80, 100, 100)
}


# 4. Membership function volume lalu lintas
volume_mf = {
    "Rendah": lambda x: trapezoidal(x, 0, 0, 3000, 5000),
    "Sedang": lambda x: triangular(x, 3000, 5000, 10000),
    "Tinggi": lambda x: trapezoidal(x, 7000, 15000, 25000, 25000)
}


# 5. Membership function skor prioritas
prioritas_mf = {
    "Rendah": lambda x: trapezoidal(x, 0, 0, 20, 45),
    "Sedang": lambda x: triangular(x, 30, 50, 70),
    "Tinggi": lambda x: trapezoidal(x, 55, 80, 100, 100)
}


# 6. Fungsi visualisasi membership function
def plot_membership(domain, membership, title, xlabel, filename):
    plt.figure(figsize=(9, 5))

    colors = ["green", "orange", "red"]

    for (label, func), color in zip(membership.items(), colors):
        y = [func(x) for x in domain]

        plt.plot(
            domain, y,
            label=label,
            color=color,
            linewidth=2
        )

    plt.title(title)
    plt.xlabel(xlabel)
    plt.ylabel("Derajat Keanggotaan")
    plt.ylim(-0.05, 1.05)
    plt.legend()
    plt.grid(alpha=0.3)
    plt.tight_layout()

    plt.savefig(filename, dpi=300)
    plt.show()


# 7. Membuat grafik
if __name__ == "__main__":

    plot_membership(
        range(0, 101),
        kerusakan_mf,
        "Membership Function Tingkat Kerusakan",
        "Tingkat Kerusakan (%)",
        "mf_kerusakan.png"
    )

    plot_membership(
        range(0, 25001, 100),
        volume_mf,
        "Membership Function Volume Lalu Lintas",
        "Kendaraan per Hari",
        "mf_volume.png"
    )

    plot_membership(
        range(0, 101),
        prioritas_mf,
        "Membership Function Skor Prioritas",
        "Skor Prioritas",
        "mf_prioritas.png"
    )