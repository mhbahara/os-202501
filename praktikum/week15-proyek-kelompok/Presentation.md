**PRESENTASI KELOMPOK**

Topik : Simulasi COU scheduling (FCFS) dan Aplikasi Kasir Sederhana


#  PRESENTASI KELOMPOK
## CPU Scheduling (FCFS) & Aplikasi Kasir Sederhana

---

##  Identitas Percobaan
- Nama Anggota : 
1. Aufaa Rifa'ah (250202932)
2. Azid Mirza Maulana (250202933)
3. Rafid Raihan Yuda Permana (250202962)


---

##  Tujuan Percobaan
- Memahami algoritma CPU Scheduling FCFS
- Menerapkan FCFS pada studi kasus nyata
- Menghitung waktu tunggu dan waktu total proses
- Menganalisis kelebihan dan kekurangan FCFS

---

##  Konsep CPU Scheduling FCFS
**First Come First Serve (FCFS)** adalah algoritma penjadwalan CPU
yang mengeksekusi proses berdasarkan **urutan kedatangan**.

### Karakteristik:
- Non-preemptive
- Proses dijalankan sampai selesai
- Implementasi sederhana
- Berpotensi menyebabkan *convoy effect*

----

##  Studi Kasus: Aplikasi Kasir Sederhana
Dalam simulasi ini:
- Setiap pelanggan = **1 proses**
- Waktu pesan = **arrival time**
- Waktu masak = **burst time**
- Urutan pelayanan mengikuti FCFS

---

##  Data Simulasi
| Pelanggan | Makanan     | Waktu Pesan | Waktu Masak |
|----------|-------------|-------------|-------------|
| Andi     | Nasi Goreng | 0           | 5           |
| Budi     | Mie Ayam    | 2           | 4           |
| Citra    | Sate Ayam   | 3           | 6           |
| Dina     | Bakso       | 5           | 3           |
| Eko      | Gado-gado   | 6           | 4           |

---

##  Hasil Simulasi FCFS

```
HASIL SIMULASI FCFS - PEMESANAN MAKANAN

Pelanggan  Makanan      Pesan  Masak  Selesai  Total  Tunggu
Andi       Nasi Goreng  0      5      5        5      0
Budi       Mie Ayam     2      4      9        7      3
Citra      Sate Ayam    3      6      15       12     6
Dina       Bakso        5      3      18       13     10
Eko        Gado-gado    6      4      22       16     12

```

# Hasil Perhitungan

- Rata-rata Waktu Tunggu : 6.20 menit

- Rata-rata Total Waktu : 10.60 menit



# Analisis

1. Pelanggan yang datang lebih awal mendapatkan pelayanan lebih cepat
2. Pelanggan terakhir mengalami waktu tunggu paling lama
3. FCFS tidak mempertimbangkan durasi proses
4. Kurang efisien jika proses awal memiliki waktu masak besar

# Aplikasi Kasir Sederhana
Fitur Aplikasi:

- Input data pelanggan dan pesanan
- Simulasi antrian berbasis FCFS
- Perhitungan waktu tunggu otomatis
- Output hasil dalam bentuk tabel terminal

# Kelebihan dan Kekurangan FCFS
Kelebihan:

1. Mudah dipahami
2. Mudah diimplementasikan
3. Cocok untuk simulasi dasar

Kekurangan:

1. Tidak efisien untuk sistem kompleks
2. Tidak adil untuk proses berdurasi pendek
3. Menyebabkan convoy effect

# Kesimpulan

- Algoritma FCFS bekerja sesuai urutan kedatangan
- Cocok untuk simulasi dan pembelajaran dasar
- Kurang optimal untuk sistem dengan banyak proses panjang
- Implementasi FCFS dapat diterapkan pada aplikasi kasir sederhana


# Teknologi yang Digunakan

- Python 3
- Visual Studio Code
- CSV File
- Terminal

# Penutup

Simulasi ini membuktikan bahwa konsep CPU Scheduling
dapat diterapkan pada permasalahan dunia nyata,
seperti sistem kasir dan antrian layanan.