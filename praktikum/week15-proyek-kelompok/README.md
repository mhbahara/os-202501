# CPU Scheduling Simulator (FCFS & SJF)

Simulasi algoritma CPU Scheduling untuk **First Come First Serve (FCFS)** dan **Shortest Job First (SJF)** dalam bentuk aplikasi terminal berbasis Python.

## 📋 Fitur

- ✅ Algoritma FCFS (First Come First Serve)
- ✅ Algoritma SJF (Shortest Job First) - Non-preemptive
- ✅ Input dari CSV file atau manual
- ✅ Output tabel hasil scheduling
- ✅ Gantt Chart visual
- ✅ Perhitungan metrik (Average Waiting Time & Turnaround Time)
- ✅ Export hasil ke CSV
- ✅ Docker support untuk reproducible environment

## 🚀 Cara Menjalankan

### Opsi 1: Run Langsung dengan Python

**Requirements:**
- Python 3.8+

**Langkah:**
```bash
# 1. Jalankan program
python cpu_scheduler.py

# 2. Ikuti menu interaktif
```

### Opsi 2: Run dengan Docker (Recommended)

**Requirements:**
- Docker

**Langkah:**
```bash
# 1. Build Docker image
docker build -t cpu-scheduler .

# 2. Run container (interactive mode)
docker run -it cpu-scheduler

# 3. (Opsional) Run dengan volume untuk akses file lokal
docker run -it -v $(pwd)/data:/app/data cpu-scheduler
```

## 📁 Struktur File

```
code/
├── cpu_scheduler.py       # Source code utama
├── Dockerfile            # Docker configuration
├── README.md            # Dokumentasi ini
└── data/
    └── sample_processes.csv  # Sample dataset
```

## 📊 Format Input CSV

File CSV harus memiliki header dan format sebagai berikut:

```csv
pid,arrival_time,burst_time
P1,0,5
P2,1,3
P3,2,8
P4,3,6
```

**Keterangan:**
- `pid`: Process ID (string)
- `arrival_time`: Waktu kedatangan proses (integer)
- `burst_time`: Waktu eksekusi yang dibutuhkan (integer)

## 🎮 Cara Penggunaan

### Menu Utama

```
MENU:
1. Load dari CSV file
2. Input manual
3. Gunakan sample data
0. Exit
```

### Pilih Algoritma

```
ALGORITMA:
1. FCFS (First Come First Serve)
2. SJF (Shortest Job First)
3. Keduanya
```

### Contoh Output

```
================================================================================
HASIL SCHEDULING - FCFS
================================================================================
PID      Arrival    Burst    Start    Completion   Waiting    Turnaround
--------------------------------------------------------------------------------
P1       0          5        0        5            0          5
P2       1          3        5        8            4          7
P3       2          8        8        16           6          14
P4       3          6        16       22           13         19

--------------------------------------------------------------------------------
METRIK PERFORMA:
  Average Waiting Time     : 5.75 ms
  Average Turnaround Time  : 11.25 ms
  Total Processes          : 4
================================================================================

GANTT CHART:
| P1          | P2      | P3                | P4            |
|      0      |    5    |        8          |      16       |22
```

## 📐 Rumus Perhitungan

### Waiting Time
```
WT = Start Time - Arrival Time
```

### Turnaround Time
```
TAT = Completion Time - Arrival Time
TAT = WT + Burst Time
```

### Average Waiting Time
```
Avg WT = Σ(Waiting Time) / n
```

### Average Turnaround Time
```
Avg TAT = Σ(Turnaround Time) / n
```

## 🧪 Testing dengan Sample Data

Program sudah menyediakan sample data yang bisa digunakan:

```bash
# Run program
python cpu_scheduler.py

# Pilih menu: 3 (Gunakan sample data)
# Pilih algoritma yang diinginkan
```

Sample data yang digunakan:
- P1: Arrival=0, Burst=5
- P2: Arrival=1, Burst=3
- P3: Arrival=2, Burst=8
- P4: Arrival=3, Burst=6

## 📤 Export Hasil

Setelah menjalankan scheduling, program akan menanyakan apakah ingin export hasil ke CSV:

```
Export hasil ke CSV? (y/n): y
✓ Hasil disimpan ke: results_fcfs.csv
```

File CSV yang dihasilkan berisi:
- Process ID
- Arrival Time
- Burst Time
- Start Time
- Completion Time
- Waiting Time
- Turnaround Time

## 🔧 Troubleshooting

### Error: ModuleNotFoundError
**Solusi:** Pastikan Python 3.8+ terinstall
```bash
python --version
```

### Error: Permission denied (Docker)
**Solusi:** Jalankan dengan sudo atau tambahkan user ke docker group
```bash
sudo docker run -it cpu-scheduler
```

### File CSV tidak ditemukan
**Solusi:** Pastikan file CSV ada di folder yang benar dan path-nya sesuai

## 📚 Referensi Algoritma

### FCFS (First Come First Serve)
- **Karakteristik:** Non-preemptive
- **Kelebihan:** Sederhana, mudah diimplementasi
- **Kekurangan:** Convoy effect, average waiting time tinggi

### SJF (Shortest Job First)
- **Karakteristik:** Non-preemptive
- **Kelebihan:** Optimal untuk meminimalkan average waiting time
- **Kekurangan:** Starvation untuk proses dengan burst time besar

## 👥 Kontributor

- Developer:
- Mata Kuliah: Sistem Operasi
- Praktikum Minggu 15 - Modul A

## 📝 Lisensi

Project ini dibuat untuk keperluan praktikum mata kuliah Sistem Operasi.

---

**Catatan:** Pastikan semua file (cpu_scheduler.py, Dockerfile, dan data/) berada dalam satu folder sebelum menjalankan.