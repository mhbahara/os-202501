# Program FCFS (First Come First Serve) - Pemesanan Makanan
# Algoritma Penjadwalan Sederhana

class Pesanan:
    def __init__(self, nama_pelanggan, nama_makanan, waktu_pesan, waktu_masak):
        self.nama_pelanggan = nama_pelanggan
        self.nama_makanan = nama_makanan
        self.waktu_pesan = waktu_pesan  # Arrival Time
        self.waktu_masak = waktu_masak  # Burst Time
        self.waktu_selesai = 0  # Completion Time
        self.total_waktu = 0  # Turnaround Time
        self.waktu_tunggu = 0  # Waiting Time

def hitung_fcfs(daftar_pesanan):
    # Urutkan pesanan berdasarkan waktu pesan (Arrival Time)
    daftar_pesanan.sort(key=lambda x: x.waktu_pesan)
    
    waktu_sekarang = 0
    
    for pesanan in daftar_pesanan:
        # Waktu mulai masak = max(waktu sekarang, waktu pesan)
        waktu_mulai = max(waktu_sekarang, pesanan.waktu_pesan)
        
        # Waktu selesai = waktu mulai + waktu masak
        pesanan.waktu_selesai = waktu_mulai + pesanan.waktu_masak
        
        # Total waktu = waktu selesai - waktu pesan
        pesanan.total_waktu = pesanan.waktu_selesai - pesanan.waktu_pesan
        
        # Waktu tunggu = total waktu - waktu masak
        pesanan.waktu_tunggu = pesanan.total_waktu - pesanan.waktu_masak
        
        # Update waktu sekarang
        waktu_sekarang = pesanan.waktu_selesai
    
    return daftar_pesanan

def tampilkan_hasil(daftar_pesanan):
    print("\n" + "="*90)
    print("HASIL SIMULASI FCFS - PEMESANAN MAKANAN")
    print("="*90)
    
    # Header tabel
    print(f"{'Pelanggan':<15} {'Makanan':<15} {'Pesan':<8} {'Masak':<8} {'Selesai':<10} {'Total':<10} {'Tunggu':<10}")
    print("-"*90)
    
    total_waktu_tunggu = 0
    total_waktu_total = 0
    
    # Data setiap pesanan
    for pesanan in daftar_pesanan:
        print(f"{pesanan.nama_pelanggan:<15} {pesanan.nama_makanan:<15} {pesanan.waktu_pesan:<8} "
              f"{pesanan.waktu_masak:<8} {pesanan.waktu_selesai:<10} {pesanan.total_waktu:<10} "
              f"{pesanan.waktu_tunggu:<10}")
        
        total_waktu_tunggu += pesanan.waktu_tunggu
        total_waktu_total += pesanan.total_waktu
    
    print("-"*90)
    
    # Rata-rata
    jumlah_pesanan = len(daftar_pesanan)
    rata_waktu_tunggu = total_waktu_tunggu / jumlah_pesanan
    rata_total_waktu = total_waktu_total / jumlah_pesanan
    
    print(f"\nRata-rata Waktu Tunggu    : {rata_waktu_tunggu:.2f} menit")
    print(f"Rata-rata Total Waktu     : {rata_total_waktu:.2f} menit")
    print("="*90)

def tampilkan_gantt_chart(daftar_pesanan):
    print("\n" + "="*90)
    print("GANTT CHART - TIMELINE PROSES MASAK")
    print("="*90)
    
    for pesanan in daftar_pesanan:
        waktu_mulai = pesanan.waktu_selesai - pesanan.waktu_masak
        bar = "█" * pesanan.waktu_masak
        print(f"{pesanan.nama_pelanggan:<15} | {waktu_mulai:>3} {bar} {pesanan.waktu_selesai:<3} | {pesanan.nama_makanan}")
    
    print("="*90)

def main():
    print("\n╔════════════════════════════════════════════════════════╗")
    print("║   SIMULASI FCFS - SISTEM PEMESANAN MAKANAN RESTORAN   ║")
    print("╚════════════════════════════════════════════════════════╝")
    
    # Data pesanan contoh
    daftar_pesanan = [
        Pesanan("Andi", "Nasi Goreng", 0, 5),
        Pesanan("Budi", "Mie Ayam", 2, 4),
        Pesanan("Citra", "Sate Ayam", 3, 6),
        Pesanan("Dina", "Bakso", 5, 3),
        Pesanan("Eko", "Gado-gado", 6, 4)
    ]
    
    print("\nData Pesanan Awal:")
    print("-" * 60)
    for i, p in enumerate(daftar_pesanan, 1):
        print(f"{i}. {p.nama_pelanggan} pesan {p.nama_makanan} pada menit ke-{p.waktu_pesan} (waktu masak: {p.waktu_masak} menit)")
    
    # Proses FCFS
    hasil = hitung_fcfs(daftar_pesanan)
    
    # Tampilkan hasil
    tampilkan_hasil(hasil)
    tampilkan_gantt_chart(hasil)
    
    # Penjelasan
    print("\nKETERANGAN:")
    print("• Pesan   : Waktu pelanggan memesan (Arrival Time)")
    print("• Masak   : Durasi waktu memasak (Burst Time)")
    print("• Selesai : Waktu pesanan selesai (Completion Time)")
    print("• Total   : Waktu dari pesan hingga selesai (Turnaround Time)")
    print("• Tunggu  : Waktu menunggu sebelum dimasak (Waiting Time)")
    print("\nFCFS: Pesanan yang datang lebih dulu akan diproses lebih dulu!\n")

if __name__ == "__main__":
    main()