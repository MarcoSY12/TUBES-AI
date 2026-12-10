import pandas as pd
import matplotlib.pyplot as plt

# Membaca dataset
df = pd.read_excel("perbaikan_jalan.xlsx")

# Informasi dataset
print("=== INFORMASI DATASET ===")
print(df.head())
print(df.shape)
df.info()

# Pemeriksaan kualitas data
print("\n=== KUALITAS DATA ===")
print("Missing values:")
print(df.isnull().sum())
print("Duplikasi:", df.duplicated().sum())
print("Duplikasi ID:", df.iloc[:, 0].duplicated().sum())

# Mengambil kedua atribut input
inputs = df.iloc[:, 1:3]
kerusakan = inputs.iloc[:, 0]
volume = inputs.iloc[:, 1]

print("Kerusakan tidak valid:",
      (~kerusakan.between(0, 100)).sum())
print("Volume negatif:", (volume < 0).sum())

# Statistik deskriptif
print("\n=== STATISTIK DESKRIPTIF ===")
print(inputs.describe())

# Histogram dan boxplot
for col in inputs.columns:
    fig, ax = plt.subplots(1, 2, figsize=(12, 4))

    ax[0].hist(inputs[col], bins=10, edgecolor="black")
    ax[0].set_title(f"Histogram {col}")
    ax[0].set_xlabel(col)
    ax[0].set_ylabel("Frekuensi")

    ax[1].boxplot(inputs[col])
    ax[1].set_title(f"Boxplot {col}")
    ax[1].set_ylabel(col)

    plt.tight_layout()
    plt.show()