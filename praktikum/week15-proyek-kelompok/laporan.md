
# Laporan Proyek Kelompok: Simulasi Sistem Operasi

# 1. Pendahuluan
A Latar Belakang
Latar Belakang

Dalam kehidupan sehari-hari, berbagai sistem layanan sering dihadapkan pada masalah pengelolaan antrian dan manajemen sumber daya. Contohnya, pada kasir di toko, restoran, atau minimarket, pelanggan datang dengan waktu dan jumlah yang berbeda-beda. Agar pelayanan berjalan tertib dan adil, diperlukan metode penjadwalan yang efektif. Salah satu metode penjadwalan yang paling sederhana adalah First Come First Served (FCFS). Metode ini melayani pelanggan berdasarkan urutan kedatangan, di mana pelanggan yang datang lebih awal akan dilayani terlebih dahulu tanpa mempertimbangkan lama waktu transaksi. Simulasi FCFS pada sistem kasir bertujuan untuk menganalisis efisiensi waktu tunggu, lama pelayanan, serta mempelajari prinsip antrian dalam kehidupan nyata.
Selain manajemen antrian, komputer dan aplikasi modern juga menghadapi masalah pengelolaan memori. Salah satu teknik yang umum digunakan untuk meningkatkan efisiensi penyimpanan data dalam memori adalah algoritma Least Recently Used (LRU). LRU digunakan untuk menentukan data atau halaman mana yang harus diganti ketika memori penuh, dengan mengganti data yang paling lama tidak digunakan. Pada aplikasi, algoritma ini membantu mempercepat akses data, mengurangi waktu tunggu pengguna, dan meningkatkan performa sistem. Simulasi FCFS pada kasir dan LRU pada aplikasi menjadi praktik yang saling melengkapi dalam memahami konsep penjadwalan dan manajemen sumber daya dalam ilmu komputer. Keduanya mengajarkan prinsip dasar bagaimana sistem mengatur prioritas, waktu, dan penggunaan sumber daya secara efisien. Selain itu, simulasi ini juga memberikan pemahaman yang aplikatif mengenai bagaimana algoritma sederhana dapat diterapkan untuk menyelesaikan masalah nyata dalam sistem operasional maupun pengembangan perangkat lunak. Oleh karena itu, melakukan simulasi FCFS dan LRU tidak hanya membantu memahami teori, tetapi juga memberikan gambaran nyata tentang bagaimana algoritma penjadwalan dan pengelolaan memori bekerja dalam konteks sistem kasir dan aplikasi komputer modern. Hal ini penting sebagai bekal dalam pengembangan sistem yang lebih kompleks dan efisien di masa depan.




## Tujuan
1. Menganalisis Efisiensi Penjadwalan Antrian:
Mengamati dan menganalisis kinerja metode First Come First Served (FCFS) dalam simulasi sistem kasir, khususnya terkait waktu tunggu pelanggan, lama pelayanan, dan urutan prioritas pelayanan.

2. Memahami Manajemen Memori pada Aplikasi:
Mempelajari implementasi algoritma Least Recently Used (LRU) untuk pengelolaan memori pada aplikasi, termasuk cara algoritma ini menentukan data yang harus diganti untuk meningkatkan efisiensi dan performa sistem.

3. Menghubungkan Teori dengan Praktik:
Memberikan pemahaman aplikatif mengenai prinsip penjadwalan dan manajemen sumber daya, serta bagaimana algoritma sederhana dapat diterapkan untuk menyelesaikan masalah nyata dalam sistem operasional maupun pengembangan perangkat lunak.

4. Meningkatkan Kemampuan Simulasi Sistem:
Melatih keterampilan membuat simulasi komputer yang merepresentasikan kondisi dunia nyata, sehingga dapat digunakan sebagai dasar untuk pengembangan sistem yang lebih kompleks di masa depan.

5. Mengembangkan Kolaborasi dan Manajemen Proyek melalui GitHub:
Menggunakan GitHub sebagai platform kolaborasi tim untuk version control, dokumentasi, dan koordinasi pengembangan proyek, sehingga anggota tim dapat bekerja secara efisien, melacak perubahan kode, dan mengelola kontribusi masing-masing anggota dengan lebih terstruktur.
---

## Arsitektur Aplikasi

 Komponen Utama

1. User Interface (UI)
- Tampilan kasir dan simulasi aplikasi memori.
- Input data pesanan (nama pesanan, jumlah pesanan , total harga) untuk simulasi FCFS.
- Input data halaman atau memori untuk simulasi LRU.
- Menampilkan hasil simulasi: waktu tunggu, urutan pelayanan, page fault, dan performa memori.

1. Simulasi FCFS
Modul penjadwalan antrian kasir.
Fungsi:
- Mengurutkan pemesanan berdasarkan arrival time.
- Menghitung waktu tunggu (waiting time) dan lama pelayanan (turnaround time).
- Menghasilkan laporan simulasi antrian.

1. Simulasi LRU
Modul manajemen memori.
Fungsi:
- Menentukan halaman yang diganti saat memori penuh.
- Menghitung jumlah page fault.
- Menampilkan urutan halaman dan status memori secara dinamis.

1. Database / Penyimpanan Data
- Menyimpan data pelanggan dan transaksi.
- Menyimpan data halaman dan riwayat akses memori.
- Bisa menggunakan file JSON/CSV untuk proyek sederhana atau SQLite untuk proyek lebih kompleks.

1. Controller / Logic
- Modul yang menghubungkan UI dengan simulasi FCFS dan LRU.
- Mengatur alur data masuk, eksekusi simulasi, dan output hasil.
- Mengimplementasikan aturan algoritma dan logika perhitungan.

1. Kolaborasi GitHub
- Version control untuk source code.
- Branching untuk fitur FCFS, LRU, dan UI.
- Pull request dan code review antar anggota tim.
- Dokumentasi proyek menggunakan README.md dan wiki.

---

## Deskripsi Modul
Aplikasi ini mengintegrasikan dua modul utama:

1. Modul CPU Scheduling - FCFS (Simulasi Kasir Pemesanan Makanan) Modul ini mensimulasikan algoritma penjadwalan proses First-Come First-Served (FCFS) dengan analogi sebuah antrian pemesanan di kasir.

- Sumber File: (*cpu_sceduler.py*)
- Data Input: data/sample_processes.csv

2. Modul Page Replecemenct - Recently Used (LRU).
LRU digunakan untuk menentukan halaman atau konten mana yang harus diganti ketika memori penuh, dengan mengganti halaman yang paling lama tidak digunakan.

- Sumber File: (*LRU_sosmed.py*)
  


## Demo Menalankan Aplikasi

- Skenario 1 (FCFS): untuk memuat data/sample_processes.csv dan menampilkan simulasi antrian kasir dengan algoritma FCFS, menampilkan waktu tunggu dan waktu selesai setiap pemesanan
- Skenario 2 (LRU): untuk memuat data/sample_processes.csv dan mengamati simulasi page replacement LRU dengan menampilkan chat (WA,IG,TT,TWITER)
  

## Bukti Eksekusi
screenshot hasil eksekusi program, baik tampilan menu utama maupun hasil tabel perhitungan, telah kami lampirkan dalam folder screenshots/ sebagai bukti validasi bahwa aplikasi berjalan sesuai spesifikasi.

## A. Hasil Pengujian Modul A (CPU Scheduling - FCFS)
Kami menggunakan dataset kasir pemesanan makanan (data/sample_processes.csv) dengan data pelanggan yang memiliki waktu layanan berbeda-beda. Simulasi ini menggambarkan situasi pelanggan yang datang secara berurutan ke kasir dan harus menunggu hingga pelanggan sebelumnya selesai dilayani.

Hasil Output

![Screenshot hasil](./screenshots/Hasil%20Pemesanan.jpeg)

Hasil Analisis Simulasi FCFS
- Sistem pemesanan makanan menggunakan algoritma First Come First Served (FCFS), di mana pelanggan dilayani sesuai urutan kedatangan.
- Pelanggan yang datang lebih awal akan diproses terlebih dahulu tanpa mempertimbangkan lama waktu memasak.
- Pelanggan Andi sebagai pemesan pertama tidak mengalami waktu tunggu (0 menit) karena sistem masih kosong.
- Pelanggan yang datang setelahnya harus menunggu hingga pesanan sebelumnya selesai diproses.
- Waktu tunggu pelanggan meningkat seiring dengan posisi antrian.
- Pelanggan Eko memiliki waktu tunggu paling lama (12 menit), meskipun waktu memasaknya relatif singkat.
- Hal ini menunjukkan adanya convoy effect, yaitu pesanan cepat harus menunggu pesanan yang lebih lama di depan antrian.
- Rata-rata waktu tunggu pelanggan sebesar 6,20 menit.
- Rata-rata total waktu penyelesaian pesanan sebesar 10,60 menit.
- Algoritma FCFS mudah diterapkan dan adil berdasarkan urutan kedatangan.
- Kelemahan FCFS terlihat pada efisiensi waktu tunggu yang kurang optimal bagi pelanggan yang datang belakangan.
- FCFS cocok digunakan pada sistem kasir sederhana dengan jumlah pesanan yang tidak terlalu banyak.

## B. Hasil Pengujian MOdul B (Page Replecement - LRU)


![Screenshot hasil](./screenshots/Hasil%20LRU%20medsos.jpeg)
![Screenshot hasil](./screenshots/Hasil%20LRU%20medsos%202.jpeg)
![Screenshot hasil](./screenshots/Hasil%20LRU%20medsos%203.jpeg)
![Screenshot hasil](./screenshots/Hasil%20LRU%20medsos%204.jpeg)

Hasil Analisis Simulasi LRU Cache – Media Sosial (Versi Singkat)

- Simulasi menggunakan algoritma Least Recently Used (LRU) untuk mengatur cache aplikasi media sosial.
- Cache berukuran 3 frame, sehingga hanya tiga aplikasi yang dapat disimpan secara bersamaan.
- Aplikasi yang pertama kali diakses akan mengalami cache miss dan dimasukkan ke cache.
- Jika cache sudah penuh, aplikasi yang paling lama tidak digunakan akan diganti.
- Aplikasi yang sering diakses, seperti WhatsApp dan Instagram, cenderung tetap berada di cache.
- Aplikasi yang jarang diakses akan lebih cepat dikeluarkan dari cache.
- Cache hit membuat akses aplikasi lebih cepat, sedangkan cache miss menambah waktu akses.
- Algoritma LRU terbukti efektif untuk meningkatkan performa aplikasi dengan pola penggunaan berulang.


## Tabel Perbandingan FCFS dan LRU

| Aspek            | FCFS                            | LRU                                  |
| ---------------- | ------------------------------- | ------------------------------------ |
| Fungsi           | Mengatur urutan antrian         | Mengatur penggunaan memori           |
| Prinsip          | Siapa datang dulu dilayani dulu | Data yang lama tidak dipakai diganti |
| Contoh Penerapan | Kasir pemesanan makanan         | Aplikasi media sosial                |
| Kelebihan        | Mudah dan adil                  | Akses data lebih cepat               |
| Kekurangan       | Waktu tunggu bisa lama          | Memori terbatas                      |
| Tujuan           | Menjaga urutan pelayanan        | Meningkatkan performa aplikasi       |



```
```

----

## Analisis
| No | Peran                                   | Nama                     | Tugas                                                                                                                                                                                                                                                                                                        |
| -- | --------------------------------------- | ------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| 1  | **Project Lead & Integrator**           | Aufaa Rifaah             | - Merancang struktur awal proyek dan file utama (`main.py`)  <br> - Mengelola repositori Git (merge PR, resolve conflict)  <br> - Membuat konfigurasi Dockerfile agar aplikasi berjalan di container  <br> - Melakukan pengujian fungsional seluruh modul  <br> - Mengumpulkan screenshot sebagai bukti demo |
| 2  | **Developer (Modul Scheduling – FCFS)** | Azid Mirza Maulana       | - Mengimplementasikan algoritma **FCFS** pada `kasir_FCFS.py`  <br> - Menyusun logika perhitungan **waktu tunggu** dan **waktu selesai**  <br> - Melakukan **unit testing** pada modul FCFS                                                                                                                  |
| 3  | **Developer (Modul Memory – LRU)**      | Azid Mirza Maulana       | - Mengimplementasikan algoritma **LRU** pada `page.py`  <br> - Membuat dataset `pelanggan.csv`  <br> - Melakukan **unit testing** pada modul LRU                                                                                                                                                             |
| 4  | **Documentation & QA**                  | Rafid Rehan Yuda Permana | - Menyusun file `README.md` dan dokumentasi penggunaan  <br> - Menyusun dokumen akhir `presentation.md`  <br> - Melakukan **testing integrasi antar modul**  <br> - Menyiapkan materi presentasi                                                                                                             |

---





## Quiz


---

### 1. Tantangan Terbesar Integrasi Modul dan Solusinya

Tantangan:

* Modul FCFS (kasir) dan LRU (media sosial) dikembangkan secara terpisah oleh developer berbeda.
* Perbedaan struktur kode, format input/output, dan dependensi bisa menyebabkan konflik saat digabungkan.
* Kesalahan integrasi dapat menyebabkan bug runtime, misalnya data tidak terbaca atau modul tidak berjalan sesuai urutan.

Solusi:

* Gunakan standarisasi input/output (misal semua data dimasukkan melalui CSV atau fungsi main.py).
* Lakukan unit testing terlebih dahulu pada tiap modul sebelum integrasi.
* Gunakan version control (Git) untuk mengelola merge dan menyelesaikan konflik kode.
* Jalankan integrasi bertahap, mulai dari gabungkan 2 modul, kemudian tambahkan modul lain.
* Gunakan dokumentasi modul agar setiap developer memahami format dan dependensi.

---

### 2. Mengapa Docker Membantu Proses Demo dan Penilaian Proyek

* Docker memungkinkan aplikasi dijalankan di container terisolasi, sehingga tidak tergantung konfigurasi OS host.
* Semua dependensi dan versi library sudah terpasang di Docker, sehingga mengurangi error saat demo
* Membuat proses demo lebih konsisten, karena semua reviewer/penilai bisa menjalankan proyek dengan hasil yang sama tanpa instalasi tambahan.
* Memudahkan deployment dan pengujian integrasi, karena seluruh modul (FCFS, LRU, main.py) bisa dijalankan dalam satu container.

---

### 3. Modul yang Paling Terdampak Jika Dataset Diperbesar 10x

* Modul LRU (Page Replacement / Memory) kemungkinan paling terdampak performanya.

Alasan:

* LRU menyimpan riwayat akses konten dalam memori dan mengecek posisi setiap halaman untuk menentukan mana yang diganti.
* Jika dataset diperbesar 10x, jumlah akses konten meningkat drastis → jumlah operasi insert, remove, dan update pada cache bertambah.
* FCFS juga terdampak (lebih banyak pesanan untuk dihitung waktu tunggu dan selesai), tetapi kompleksitasnya linear, sedangkan LRU memiliki overhead untuk memeriksa dan memindahkan elemen dalam cache setiap langkah.

**Solusi optimasi LRU untuk dataset besar:**

* Gunakan struktur data efisien, misal hash map + linked list*untuk mempercepat pencarian dan update cache.
* Batasi ukuran cache secara realistis untuk menjaga performa tetap stabil.

---


## Kesimpulan Proyek

1. FCFS (First Come First Served) berhasil mensimulasikan sistem kasir pemesanan makanan dengan melayani pelanggan sesuai urutan kedatangan.

   * Algoritma ini sederhana dan adil, tetapi dapat menyebabkan waktu tunggu lamabagi pelanggan yang datang belakangan (convoy effect).

2. LRU (Least Recently Used) efektif mengelola memori/cache pada aplikasi media sosial.

   * Algoritma ini menjaga aplikasi atau data yang sering diakses tetap berada di memori, sehingga meningkatkan **kecepatan akses** dan performa sistem.

3. Integrasi modul(FCFS dan LRU) membutuhkan standarisasi format input/output, unit testing, dan manajemen Git untuk menghindari konflik dan memastikan modul berjalan secara bersamaan.

4. Docker membantu proses demo dan penilaian proyek dengan menyediakan lingkungan terisolasi, memastikan semua modul dan dependensi berjalan konsisten di komputer manapun.

5. Skalabilitas dataset menunjukkan bahwa modul LRU lebih terdampak performanya jika jumlah data diperbesar, sehingga diperlukan optimasi struktur data untuk menjaga efisiensi.

6. Proyek ini membuktikan pentingnya penjadwalan dan manajemen sumber daya dalam sistem komputer, sekaligus memberikan pengalaman praktis dalam pengembangan, integrasi, dan dokumentasi proyek.

-


---

**Credit:**  
_Template laporan praktikum Sistem Operasi (SO-202501) – Universitas Putra Bangsa_
