TUGAS BESAR KECERDASAN BUATAN
Kelompok 6
Anggota:
- Faqih Ahmad Nabiyl Rifai (103052500034)
- Marco Syahin Maulana Mafau (103052500097)
- Daffa Wishnuhimaru Majid (103052530010)

Kasus 3: Prioritas Perbaikan Jalan
Metode: Fuzzy Mamdani

PERSYARATAN
- Python 3
- pandas
- openpyxl
- matplotlib

INSTALASI LIBRARY
pip install pandas openpyxl matplotlib

CARA MENJALANKAN PROGRAM

1. Pastikan seluruh file Python dan perbaikan_jalan.xlsx berada dalam folder yang sama.
2. Buka terminal pada folder program.
3. Jalankan perintah: python main.py
4. Program akan menghitung skor prioritas seluruh 50 ruas jalan menggunakan metode Fuzzy Mamdani.
5. Program menampilkan peringkat ruas jalan melalui terminal dan menyimpan 10 ruas jalan dengan prioritas tertinggi ke dalam file peringkat.xlsx.
6. Program menampilkan empat grafik dalam satu jendela, yaitu:
   - Membership Function Tingkat Kerusakan.
   - Membership Function Volume Lalu Lintas.
   - Membership Function Skor Prioritas.
   - Hasil Agregasi dan Defuzzification (Centroid).
7. Grafik agregasi dan defuzzification menggunakan ruas jalan peringkat pertama sebagai representasi hasil perhitungan sistem.
8. Hasil visualisasi disimpan dalam file visualisasi_fuzzy.png.

PENGUJIAN PROGRAM
Jalankan perintah: python testing.py

STRUKTUR PROGRAM
- eda.py: Eksplorasi dataset.
- membership.py: Fungsi keanggotaan segitiga dan trapesium.
- rules.py: Sembilan aturan fuzzy IF–THEN.
- fuzzification.py: Proses fuzzification.
- inference.py: Proses inferensi, implikasi, dan agregasi.
- defuzzification.py: Perhitungan skor prioritas menggunakan metode Centroid.
- visualization.py: Visualisasi empat grafik Fuzzy Mamdani dalam satu jendela.
- main.py: Program utama yang mengintegrasikan seluruh proses fuzzy, pengurutan peringkat, penyimpanan output, dan visualisasi.
- testing.py: Pengujian dan evaluasi program.

Seluruh proses fuzzy diimplementasikan tanpa menggunakan library khusus Fuzzy System.