# Aplikasi Pengelola Uang Saku
import json

saldo = 0
NAMA_FILE = "saldo.json"
NAMA_FILE_RIWAYAT = "riwayat.json"
riwayat_pemasukan = []
riwayat_pengeluaran = []

def simpan_saldo():
    # Menyimpan saldo ke file JSON
    data = {"saldo": saldo}
    with open(NAMA_FILE, "w") as file:
        json.dump(data, file)


def simpan_riwayat():
    # Menyimpan riwayat pemasukan dan pengeluaran ke file JSON
    data = {
        "pemasukan": riwayat_pemasukan,
        "pengeluaran": riwayat_pengeluaran
    }
    with open(NAMA_FILE_RIWAYAT, "w") as file:
        json.dump(data, file)


def baca_riwayat():
    # Membaca riwayat dari file JSON
    global riwayat_pemasukan, riwayat_pengeluaran
    try:
        with open(NAMA_FILE_RIWAYAT, "r") as file:
            data = json.load(file)
            riwayat_pemasukan = data["pemasukan"]
            riwayat_pengeluaran = data["pengeluaran"]
    except:
        # Jika file tidak ada, riwayat kosong
        riwayat_pemasukan = []
        riwayat_pengeluaran = []


def baca_saldo():
    # Membaca saldo dari file JSON
    global saldo
    try:
        with open(NAMA_FILE, "r") as file:
            data = json.load(file)
            saldo = data["saldo"]
    except:
        # Jika file tidak ada, saldo tetap 0
        saldo = 0


def tambahan_pemasukan():
    global saldo
    
    # Meminta input jumlah pemasukan dari user
    jumlah = float(input("Masukkan jumlah pemasukan: "))
    
    # Menambahkan ke variabel saldo
    saldo = saldo + jumlah
    
    # Mencatat ke riwayat pemasukan
    riwayat_pemasukan.append(jumlah)
    
    # Menampilkan pesan berhasil
    print(f"Pemasukan berhasil ditambahkan!")
    print(f"Saldo anda sekarang: Rp {saldo:,.2f}")
    
    # Menyimpan saldo dan riwayat ke file JSON
    simpan_saldo()
    simpan_riwayat()


def tambah_pengeluaran():
    global saldo
    
    # Meminta input jumlah pengeluaran dari user
    jumlah = float(input("Masukkan jumlah pengeluaran: "))
    
    # Cek apakah saldo cukup
    if jumlah > saldo:
        # Jika saldo tidak cukup, tampilkan peringatan
        print(f"⚠️  Peringatan! Saldo tidak cukup!")
        print(f"Saldo anda: Rp {saldo:,.2f}")
        print(f"Pengeluaran: Rp {jumlah:,.2f}")
    else:
        # Jika saldo cukup, kurangi saldo
        saldo = saldo - jumlah
        
        # Mencatat ke riwayat pengeluaran
        riwayat_pengeluaran.append(jumlah)
        
        print(f"Pengeluaran berhasil dicatat!")
        print(f"Saldo anda sekarang: Rp {saldo:,.2f}")
        
        # Menyimpan saldo dan riwayat ke file JSON
        simpan_saldo()
        simpan_riwayat()


def lihat_saldo():
    # Menampilkan saldo saat ini dengan rapi
    print("\n" + "="*40)
    print("        💰 SALDO SAAT INI 💰")
    print("="*40)
    print(f"   Rp {saldo:,.2f}")
    print("="*40 + "\n")


def lihat_laporan():
    # Menampilkan laporan rekap pemasukan dan pengeluaran
    print("\n" + "="*50)
    print("         📊 LAPORAN KEUANGAN 📊")
    print("="*50)
    
    # Total pemasukan
    total_pemasukan = sum(riwayat_pemasukan) if riwayat_pemasukan else 0
    print(f"\n📈 Total Pemasukan: Rp {total_pemasukan:,.2f}")
    print(f"   Jumlah transaksi: {len(riwayat_pemasukan)}x")
    
    # Total pengeluaran
    total_pengeluaran = sum(riwayat_pengeluaran) if riwayat_pengeluaran else 0
    print(f"\n📉 Total Pengeluaran: Rp {total_pengeluaran:,.2f}")
    print(f"   Jumlah transaksi: {len(riwayat_pengeluaran)}x")
    
    # Saldo saat ini
    print(f"\n💳 Saldo Saat Ini: Rp {saldo:,.2f}")
    
    # Rincian pemasukan
    if riwayat_pemasukan:
        print(f"\n--- Riwayat Pemasukan ---")
        for i, item in enumerate(riwayat_pemasukan, 1):
            print(f"  {i}. Rp {item:,.2f}")
    
    # Rincian pengeluaran
    if riwayat_pengeluaran:
        print(f"\n--- Riwayat Pengeluaran ---")
        for i, item in enumerate(riwayat_pengeluaran, 1):
            print(f"  {i}. Rp {item:,.2f}")
    
    print("\n" + "="*50 + "\n")


# Contoh penggunaan
if __name__ == "__main__":
    print("=== Aplikasi Pengelola Uang Saku ===")
    
    # Membaca saldo dan riwayat dari file JSON saat program dimulai
    baca_saldo()
    baca_riwayat()
    print(f"Saldo awal: Rp {saldo:,.2f}\n")
    
    tambahan_pemasukan()
