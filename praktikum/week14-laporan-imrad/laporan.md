
# Laporan Praktikum Minggu [14]
Topik: Penyusunan Laporan Praktikum Format IMRAD
---

## Identitas
- **Nama**  : Aufaa Rifaah
- **NIM**   : 250202932
- **Kelas** : 1IKRB

---

## Topik: Simulasi dan Mendeteksi Deadlock Dalam Sistem Operasi 
---

## Pendahuluan (Introduction)
## A. Latar Belakang  
 Dalam sistem operasi modern, manajemen sumber daya seperti memori, prosesor, dan perangkat I/O menjadi krusial untuk menjaga kestabilan dan efisiensi sistem. Salah satu masalah klasik yang sering muncul adalah deadlock, kondisi di mana dua atau lebih proses saling menunggu pembebasan sumber daya yang dipegang oleh proses lain, sehingga menyebabkan kebuntuan total. Fenomena ini dapat terjadi pada sistem multi-tasking seperti Linux atau Windows, terutama di lingkungan dengan akses bersamaan ke sumber daya terbatas. Simulasi deadlock memungkinkan pemahaman mendalam tentang kondisi-kondisi Coffman (mutual exclusion, hold and wait, no preemption, circular wait) yang memicunya, sementara deteksi deadlock melalui algoritma seperti Resource Allocation Graph (RAG) atau Banker's Algorithm membantu sistem mencegah atau memulihkan dari keadaan tersebut. Penelitian ini relevan mengingat maraknya aplikasi real-time dan cloud computing di Indonesia, di mana deadlock dapat mengganggu layanan seperti e-commerce atau sistem perbankan.
## B. Rumusan Masalah
1. Bagaimana merancang simulasi proses yang menghasilkan kondisi deadlock dalam sistem operasi berbasis thread?
2. Apa algoritma efektif untuk mendeteksi keberadaan siklus (circular wait) pada Resource Allocation Graph dalam simulasi tersebut?
3. Bagaimana mengukur efisiensi deteksi deadlock dibandingkan dengan pendekatan preventif seperti Banker's Algorithm?
## C. Tujuan  
1. Mengembangkan simulasi interaktif untuk mereproduksi skenario deadlock guna memvisualisasikan keempat kondisi Coffman.
2. Menerapkan algoritma deteksi deadlock berbasis RAG untuk mengidentifikasi dan memetakan siklus secara otomatis.
3. Mengevaluasi performa simulasi dan deteksi dalam mengurangi waktu respons sistem, dengan metrik seperti waktu eksekusi dan tingkat akurasi deteksi.
---
## Metode (Metods)
## A. Lingkungan Uji
Praktikum ini berupa simulasi yang dijalankan dengan sistem operasi windows menggunakan bahasa pemograman python.
## B. Prosedur Eksperimen
1. Menyiapkan lingkungan uji dan perangkat lunak pendukung.
2. Menyusun dataset proses dan resource.
3. Mengimplementasikan algoritma deteksi deadlock.
4. Menjalankan program dengan dataset uji.
5. Menganalisis dan mendokumentasikan hasil eksperimen.
---
## Hasil (Results)
1. Dataset uji
    | Proses | Allocation | Request |
   |:--:|:--:|:--:|
   | P1 | R1 | R2 |
   | P2 | R2 | R3 |
   | P3 | R3 | R1 |
   | P4 | R4 | - |

    Keterangan:
- Process      : Menunjukkan proses yang sedang berjalan di dalam sistem (P1, P2, P3, P4).
- Allocation   : Menunjukkan resource (R1, R2, R3, R4) yang sudah dialokasikan atau sedang dipakai oleh suatu proses.
- Request      : Menunjukkan resource yang masih diminta/dibutuhkan oleh proses agar dapat melanjutkan atau menyelesaikan eksekusinya.
Jika bernilai “–”, berarti proses tidak sedang meminta resource lain.
1. Hasik eksekusi program
Program berhasil dijalankan dan menghasilkan output deteksi deadlock. Berikut adalah screenshot hasil eksekusi:
![hasil eksekusi](./screenshots/Screenshot%202026-01-19%20081959.png)
1. Tabel Hasil Deteksi  
Berdasarkan eksekusi program terhadap dataset uji, diperoleh hasil sebagai berikut:

| Process | Allocation | Request |  Status  | Keterangan                               |
| :-----: | :--------: | :-----: | :------: | :--------------------------------------- |
|    P1   |     R1     |    R2   | Deadlock | Menunggu R2 yang sedang dipegang oleh P2 |
|    P2   |     R2     |    R3   | Deadlock | Menunggu R3 yang sedang dipegang oleh P3 |
|    P3   |     R3     |    R1   | Deadlock | Menunggu R1 yang sedang dipegang oleh P1 |
|    P4   |     R4     |    –    |   Aman   | Tidak meminta resource lain              |


---
## Pembahasan (Discussion)

## A. Interpretasi Hasil
Hasil pengujian menunjukkan bahwa proses P1, P2, dan P3 mengalami deadlock karena terjadi circular wait antar proses, sedangkan proses P4 berada dalam kondisi aman. Deadlock terjadi akibat proses saling menunggu resource yang dipegang oleh proses lain, sehingga tidak ada proses yang dapat melanjutkan eksekusi. Hasil ini membuktikan bahwa algoritma deteksi deadlock dapat bekerja dengan baik dalam mengidentifikasi kondisi deadlock.

## B. Analisis Kondisi Deadlock
Deadlock terjadi pada proses P1, P2, dan P3 karena terpenuhinya keempat kondisi deadlock. Resource yang digunakan bersifat mutual exclusion sehingga hanya dapat digunakan oleh satu proses dalam satu waktu. Setiap proses menahan satu resource sambil menunggu resource lain (hold and wait). Resource yang telah dialokasikan tidak dapat diambil secara paksa (no preemption). Selain itu, terdapat siklus permintaan resource (circular wait) antara P1, P2, dan P3.

Sebaliknya, proses P4 tidak mengalami deadlock karena tidak memiliki permintaan resource tambahan dan tidak terlibat dalam siklus permintaan resource.

---
## Kesimpulan
Berdasarkan hasil praktikum, dapat disimpulkan bahwa algoritma deteksi deadlock berhasil mengidentifikasi proses-proses yang mengalami deadlock berdasarkan hubungan alokasi dan permintaan resource. Deadlock terjadi ketika keempat kondisi deadlock terpenuhi secara bersamaan, khususnya adanya circular wait antar proses. Dengan demikian, mekanisme deadlock detection penting untuk membantu sistem operasi mengenali dan menangani kondisi deadlock secara efektif.

## Quiz

1. Mengapa format IMRAD membantu membuat laporan praktikum lebih ilmiah dan mudah dievaluasi?
 Format IMRAD (Introduction, Methods, Results, and Discussion) menyediakan struktur standar yang memisahkan setiap aspek penelitian secara jelas. Pendahuluan menetapkan konteks dan tujuan, Metode memungkinkan replikasi eksperimen, Hasil menyajikan temuan objektif tanpa interpretasi, dan Diskusi memberikan ruang analisis kritis. Pemisahan ini memudahkan reviewer atau pembaca untuk mengevaluasi validitas eksperimen, mengidentifikasi metodologi yang digunakan, dan memahami kontribusi penelitian tanpa harus membaca keseluruhan dokumen secara linear. Format ini juga merupakan standar internasional dalam publikasi ilmiah, sehingga melatih mahasiswa menulis dengan standar akademik profesional.

2. Apa perbedaan antara bagian Hasil dan Pembahasan?
  Bagian Hasil menyajikan data dan temuan faktual dari eksperimen secara objektif tanpa interpretasi, biasanya dalam bentuk tabel, grafik, atau deskripsi observasi. Contohnya: "FIFO menghasilkan 15 page fault sedangkan LRU 13 page fault pada 3 frame." Sebaliknya, bagian Pembahasan menginterpretasi hasil tersebut, menjelaskan makna temuan, membandingkan dengan teori atau penelitian lain, mengidentifikasi implikasi, dan mendiskusikan keterbatasan. Contohnya: "Perbedaan 2 page fault menunjukkan LRU 13% lebih efisien karena memanfaatkan temporal locality, sesuai prediksi teoritis Denning (1970)." Hasil menjawab "apa yang terjadi", sedangkan Pembahasan menjawab "mengapa hal itu terjadi dan apa artinya".

3. Mengapa sitasi dan daftar pustaka penting, bahkan untuk laporan praktikum?
  Sitasi dan daftar pustaka penting karena beberapa alasan: (1) Integritas akademik - mengakui kontribusi peneliti/penulis lain dan menghindari plagiarisme, (2) Kredibilitas - menunjukkan bahwa argumen atau metodologi didukung oleh literatur yang valid dan peer-reviewed, (3) Traceability - memungkinkan pembaca memverifikasi sumber informasi dan melakukan penelitian lanjutan, (4) Konteks ilmiah - menempatkan praktikum dalam konteks body of knowledge yang lebih luas, menunjukkan bahwa eksperimen bukan dilakukan dalam vacuum, dan (5) Pembelajaran - melatih mahasiswa membiasakan diri dengan praktik riset yang etis dan profesional sejak dini. Bahkan laporan praktikum sederhana 
  memerlukan referensi untuk konsep teoritis, parameter standar, atau metodologi yang digunakan.

## Daftar Pustaka
1. Silberschatz, A., Galvin, P. B., & Gagne, G. Operating System Concepts.
2. Tanenbaum, A. S. Modern Operating Systems.
3. OSTEP – Deadlock Detection.
