import os
from colorama import Fore, Style
from datetime import datetime, timedelta

data_petani = {}
data_lahan = {}  
data_petugas = {}
data_jadwal_irigasi = {}  

counter_lahan = 1

def bersihkan_layar():
    os.system('cls' if os.name == 'nt' else 'clear')

def tampilkan_header():
    print()
    print(Fore.YELLOW + "    🌽 🌽 🌽 🌽 🌽 🌽 🌽 🌽 🌽 🌽 🌽 🌽 🌽 🌽 🌽 🌽 🌽 🌽 🌽 🌽 🌽 🌽 🌽 🌽 🌽 🌽 🌽 🌽 🌽")
    print()
    
    print(Fore.YELLOW + Style.BRIGHT + "SELAMAT DATANG DI".center(80))
    print()  
    
    print(Fore.CYAN + "                                                                                     ")
    print(Fore.CYAN + "       ██╗  ██╗██╗   ██╗██████╗ ██████╗  ██████╗ ████████╗███████╗ ██████╗██╗  ██╗   ")
    print(Fore.CYAN + "       ██║  ██║╚██╗ ██╔╝██╔══██╗██╔══██╗██╔═══██╗╚══██╔══╝██╔════╝██╔════╝██║  ██║   ")
    print(Fore.CYAN + "       ███████║ ╚████╔╝ ██║  ██║██████╔╝██║   ██║   ██║   █████╗  ██║     ███████║   ")
    print(Fore.CYAN + "       ██╔══██║  ╚██╔╝  ██║  ██║██╔══██╗██║   ██║   ██║   ██╔══╝  ██║     ██╔══██║   ")
    print(Fore.CYAN + "       ██║  ██║   ██║   ██████╔╝██║  ██║╚██████╔╝   ██║   ███████╗╚██████╗██║  ██║   ")
    print(Fore.CYAN + "       ╚═╝  ╚═╝   ╚═╝   ╚═════╝ ╚═╝  ╚═╝ ╚═════╝    ╚═╝   ╚══════╝ ╚═════╝╚═╝  ╚═╝   ")
    print(Fore.CYAN + "                                                                                     ")
    
    print()  

    print()
    print(Fore.YELLOW + Style.BRIGHT + "Air Tepat, Jadwal Cepat, Panen Hebat".center(80))

    print()
    print(Fore.YELLOW + "    🌽 🌽 🌽 🌽 🌽 🌽 🌽 🌽 🌽 🌽 🌽 🌽 🌽 🌽 🌽 🌽 🌽 🌽 🌽 🌽 🌽 🌽 🌽 🌽 🌽 🌽 🌽 🌽 🌽")
    
    print()
    
    print(Fore.GREEN + "="*80)
    print(Fore.YELLOW + "   Sistem Informasi Irigasi Jagung".center(80))
    print(Fore.GREEN + "="*80 + "\n")

def tekan_enter():
    input("\nTekan ENTER untuk melanjutkan...")

def hitung_durasi_irigasi(fase, luas_lahan, kondisi):
    durasi_dasar = {
        1: 4,  
        2: 1,  
        3: 1,  
        4: 1,  
        5: 1, 
        6: 1, 
        7: 1, 
        8: 1   
    }
    
    durasi = durasi_dasar[fase] * (float(luas_lahan) / 1000)
    
    if kondisi == "Panas":
        durasi += 1  
    elif kondisi == "Hujan":
        if fase == 1:
            durasi -= 1  
        else:
            durasi -= 0.5  
   
    if durasi < 0:
        durasi = 0.5
    
    return durasi

# ==================== MENU UTAMA ====================
def menu_utama():
    while True:
        bersihkan_layar()
        tampilkan_header()
        print("MASUK SEBAGAI:")
        print("1. Petani")
        print("2. Petugas Irigasi")
        print("3. Keluar")
        
        pilihan = input("\nPilihan Anda: ")
        
        if pilihan == "1":
            menu_pilih_petani()
        elif pilihan == "2":
            login_petugas()
        elif pilihan == "3":
            bersihkan_layar()
            print("\n\033[92m╔═══════════════════════════════════════╗")
            print("║  Terima kasih telah menggunakan      ║")
            print("║         HYDROTEC! 🌾💧               ║")
            print("║  Semoga panen Anda melimpah!         ║")
            print("╚═══════════════════════════════════════╝\033[0m\n")
            break
        else:
            print("\n\033[91m❌ Pilihan tidak valid!\033[0m")
            tekan_enter()

# ==================== MENU PILIH PETANI ====================
def menu_pilih_petani():
    while True:
        bersihkan_layar()
        tampilkan_header()
        print("PETANI")
        print("="*40)
        print("1. Registrasi")
        print("2. Login")
        print("3. Kembali")
        
        pilihan = input("\nPilihan Anda: ")
        
        if pilihan == "1":
            registrasi_petani()
        elif pilihan == "2":
            login_petani()
        elif pilihan == "3":
            break
        else:
            print("\n\033[91m❌ Pilihan tidak valid!\033[0m")
            tekan_enter()

# ==================== REGISTRASI PETANI ====================
def registrasi_petani():
    bersihkan_layar()
    tampilkan_header()
    print("📝 REGISTRASI PETANI")
    print("="*40)
    
    username = input("Username         : ")
    
    if username in data_petani:
        print("\n\033[91m❌ Username sudah terdaftar!\033[0m")
        tekan_enter()
        return
    
    nama_lengkap = input("Nama Lengkap     : ")
    no_telepon = input("No. Telepon      : ")
    alamat = input("Alamat           : ")
    email = input("Email            : ")
    password = input("Password         : ")
    
    data_petani[username] = {
        'nama_lengkap': nama_lengkap,
        'no_telepon': no_telepon,
        'alamat': alamat,
        'email': email,
        'password': password
    }
    
    data_lahan[username] = []
    
    print("\n\033[92m✅ Data petani berhasil disimpan!\033[0m")
    tekan_enter()
    
    input_data_lahan(username)

# ==================== INPUT DATA LAHAN ====================
def input_data_lahan(username):
    global counter_lahan
    
    bersihkan_layar()
    tampilkan_header()
    print("🌾 TAMBAH DATA LAHAN")
    print("="*40)
    print(f"Petani: {data_petani[username]['nama_lengkap']}")
    print()
    
    luas_lahan = input("Luas Lahan (m²)  : ")
    alamat_lahan = input("Alamat Lahan     : ")
    
    print("\nKondisi Lahan:")
    print("1. Panas ☀️")
    print("2. Cerah 🌤️")
    print("3. Hujan 🌧️")
    
    kondisi_pilihan = input("\nPilih Kondisi (1/2/3): ")
    
    if kondisi_pilihan == "1":
        kondisi_lahan = "Panas"
    elif kondisi_pilihan == "2":
        kondisi_lahan = "Cerah"
    elif kondisi_pilihan == "3":
        kondisi_lahan = "Hujan"
    else:
        kondisi_lahan = "Cerah"
    
    id_lahan = f"LHN{counter_lahan:03d}"
    counter_lahan += 1
    
    lahan_baru = {
        'id_lahan': id_lahan,
        'luas_lahan': luas_lahan,
        'alamat': alamat_lahan,
        'kondisi': kondisi_lahan
    }
    
    data_lahan[username].append(lahan_baru)
    
    print(f"\n\033[92m✅ Data lahan berhasil disimpan dengan ID: {id_lahan}!\033[0m")
    tekan_enter()
    dashboard_petani(username)

# ==================== LOGIN PETANI ====================
def login_petani():
    bersihkan_layar()
    tampilkan_header()
    print("🔐 LOGIN PETANI")
    print("="*40)
    
    username = input("Username : ")
    email = input("Email    : ")
    password = input("Password : ")
    
    if username in data_petani:
        petani = data_petani[username]
        if petani['email'] == email and petani['password'] == password:
            print("\n\033[92m✅ Login berhasil!\033[0m")
            tekan_enter()
            dashboard_petani(username)
        else:
            print("\n\033[91m❌ Email atau password salah!\033[0m")
            tekan_enter()
    else:
        print("\n\033[91m❌ Username tidak ditemukan!\033[0m")
        tekan_enter()

# ==================== DASHBOARD PETANI ====================
def dashboard_petani(username):
    while True:
        bersihkan_layar()
        tampilkan_header()
        petani = data_petani[username]
        
        print(f"👤 DASHBOARD PETANI - {petani['nama_lengkap']}")
        print("="*50)
        
        print("\nMENU:")
        print("1. Tambah Lahan")
        print("2. Lihat Daftar Lahan")
        print("3. Tambah Petugas Irigasi")
        print("4. Tambah Fase Tanam")
        print("5. Lihat Jadwal Irigasi")
        print("6. Tambah Jadwal Irigasi Manual")
        print("7. Ubah Kondisi Lahan")
        print("8. Lihat Daftar Petugas")
        print("9. Logout")
        
        pilihan = input("\nPilihan Anda: ")
        
        if pilihan == "1":
            input_data_lahan(username)
        elif pilihan == "2":
            lihat_daftar_lahan(username)
        elif pilihan == "3":
            tambah_petugas(username)
        elif pilihan == "4":
            tambah_fase_tanam(username)
        elif pilihan == "5":
            lihat_jadwal_irigasi(username)
        elif pilihan == "6":
            tambah_jadwal_manual(username)
        elif pilihan == "7":
            ubah_kondisi_lahan(username)
        elif pilihan == "8":
            lihat_daftar_petugas(username)
        elif pilihan == "9":
            print("\n\033[92m✅ Logout berhasil!\033[0m")
            tekan_enter()
            break
        else:
            print("\n\033[91m❌ Pilihan tidak valid!\033[0m")
            tekan_enter()

# ==================== LIHAT DAFTAR LAHAN ====================
def lihat_daftar_lahan(username):
    bersihkan_layar()
    tampilkan_header()
    print("🌾 DAFTAR LAHAN")
    print("="*50)
    
    if username not in data_lahan or len(data_lahan[username]) == 0:
        print("\n⚠️  Belum ada lahan yang terdaftar.")
    else:
        for i, lahan in enumerate(data_lahan[username], 1):
            print(f"\n{i}. ID Lahan: {lahan['id_lahan']}")
            print(f"   Luas       : {lahan['luas_lahan']} m²")
            print(f"   Alamat     : {lahan['alamat']}")
            print(f"   Kondisi    : {lahan['kondisi']}")
            print("-" * 50)
    
    tekan_enter()

# ==================== TAMBAH PETUGAS ====================
def tambah_petugas(username_petani):
    bersihkan_layar()
    tampilkan_header()
    print("👷 TAMBAH PETUGAS IRIGASI")
    print("="*40)
    
    username = input("Username Petugas : ")
    
    if username in data_petugas:
        print("\n\033[91m❌ Username sudah terdaftar!\033[0m")
        tekan_enter()
        return
    
    nama_lengkap = input("Nama Lengkap     : ")
    no_telepon = input("No. Telepon      : ")
    alamat = input("Alamat           : ")
    email = input("Email            : ")
    password = input("Password         : ")
    
    data_petugas[username] = {
        'nama_lengkap': nama_lengkap,
        'no_telepon': no_telepon,
        'alamat': alamat,
        'email': email,
        'password': password,
        'dibuat_oleh': username_petani
    }
    
    print("\n\033[92m✅ Petugas berhasil ditambahkan!\033[0m")
    print("Petugas dapat login dengan username, email, dan password ini.")
    tekan_enter()

# ==================== TAMBAH FASE TANAM ====================
def tambah_fase_tanam(username):
    bersihkan_layar()
    tampilkan_header()
    print("🌱 TAMBAH FASE TANAM")
    print("="*40)
    
    if username not in data_lahan or len(data_lahan[username]) == 0:
        print("\n⚠️  Belum ada lahan. Silakan tambah lahan terlebih dahulu.")
        tekan_enter()
        return
    
    print("\nPilih Lahan:")
    for i, lahan in enumerate(data_lahan[username], 1):
        print(f"{i}. {lahan['id_lahan']} - {lahan['alamat']} ({lahan['luas_lahan']} m²)")
    
    pilih_lahan = input("\nPilih nomor lahan: ")
    
    try:
        pilih_lahan = int(pilih_lahan) - 1
        if pilih_lahan < 0 or pilih_lahan >= len(data_lahan[username]):
            print("\n\033[91m❌ Pilihan tidak valid!\033[0m")
            tekan_enter()
            return
        
        lahan_dipilih = data_lahan[username][pilih_lahan]
        id_lahan = lahan_dipilih['id_lahan']
        
    except:
        print("\n\033[91m❌ Input tidak valid!\033[0m")
        tekan_enter()
        return
    
    print("\n8 FASE TANAM:")
    print("1. Pembajakan")
    print("2. Penanaman")
    print("3. Pemupukan")
    print("4. Pemupukan")
    print("5. Pemupukan")
    print("6. Pengairan")
    print("7. Pengairan")
    print("8. Panen")
    
    fase_mulai = input("\nMulai dari fase ke (1-8): ")
    
    try:
        fase_mulai = int(fase_mulai)
        if fase_mulai < 1 or fase_mulai > 8:
            print("\n\033[91m❌ Fase harus antara 1-8!\033[0m")
            tekan_enter()
            return
    except:
        print("\n\033[91m❌ Input tidak valid!\033[0m")
        tekan_enter()
        return
    
    tanggal_input = input("Tanggal mulai (DD/MM/YYYY): ")
    waktu_input = input("Waktu irigasi (HH:MM): ")
    
    try:
        tanggal_mulai = datetime.strptime(tanggal_input, "%d/%m/%Y")
    except:
        print("\n\033[91m❌ Format tanggal salah! Gunakan DD/MM/YYYY\033[0m")
        tekan_enter()
        return
    
    nama_fase = {
        1: "Pembajakan",
        2: "Penanaman",
        3: "Pemupukan",
        4: "Pemupukan",
        5: "Pemupukan",
        6: "Pengairan",
        7: "Pengairan",
        8: "Panen"
    }
    
    if id_lahan not in data_jadwal_irigasi:
        data_jadwal_irigasi[id_lahan] = []
    
    tanggal_fase = tanggal_mulai
    
    for fase in range(fase_mulai, 9):
        luas = float(lahan_dipilih['luas_lahan'])
        kondisi = lahan_dipilih['kondisi']
        durasi = hitung_durasi_irigasi(fase, luas, kondisi)
        
        jadwal = {
            'fase': fase,
            'nama_fase': nama_fase[fase],
            'tanggal': tanggal_fase.strftime("%d/%m/%Y"),
            'waktu': waktu_input,
            'durasi': durasi,
            'petugas': '',
            'status': 'Dijadwalkan',
            'laporan': ''
        }
        
        data_jadwal_irigasi[id_lahan].append(jadwal)
        
        tanggal_fase += timedelta(days=14)
    
    print(f"\n\033[92m✅ Jadwal fase {fase_mulai} hingga fase 8 berhasil dibuat untuk lahan {id_lahan}!\033[0m")
    tekan_enter()

# ==================== LIHAT JADWAL IRIGASI ====================
def lihat_jadwal_irigasi(username):
    bersihkan_layar()
    tampilkan_header()
    print("📅 JADWAL IRIGASI")
    print("="*50)
    
    if username not in data_lahan or len(data_lahan[username]) == 0:
        print("\n⚠️  Belum ada lahan.")
        tekan_enter()
        return
    
    print("\nPilih Lahan:")
    for i, lahan in enumerate(data_lahan[username], 1):
        print(f"{i}. {lahan['id_lahan']} - {lahan['alamat']}")
    
    pilih_lahan = input("\nPilih nomor lahan (0 untuk kembali): ")
    
    try:
        pilih_lahan = int(pilih_lahan)
        if pilih_lahan == 0:
            return
        if pilih_lahan < 1 or pilih_lahan > len(data_lahan[username]):
            print("\n\033[91m❌ Pilihan tidak valid!\033[0m")
            tekan_enter()
            return
        
        id_lahan = data_lahan[username][pilih_lahan - 1]['id_lahan']
        
        if id_lahan not in data_jadwal_irigasi or len(data_jadwal_irigasi[id_lahan]) == 0:
            print(f"\n⚠️  Belum ada jadwal irigasi untuk lahan {id_lahan}.")
            tekan_enter()
            return
        
        bersihkan_layar()
        tampilkan_header()
        print(f"📅 JADWAL IRIGASI - LAHAN {id_lahan}")
        print("="*50)
        
        for i, jadwal in enumerate(data_jadwal_irigasi[id_lahan]):
            print(f"{i+1}. Fase {jadwal['fase']}: {jadwal['nama_fase']} - {jadwal['tanggal']} - {jadwal['status']}")
        
        pilih_fase = input("\nPilih nomor fase untuk detail (0 untuk kembali): ")
        
        pilih_fase = int(pilih_fase)
        if pilih_fase == 0:
            return
        if pilih_fase < 1 or pilih_fase > len(data_jadwal_irigasi[id_lahan]):
            print("\n\033[91m❌ Pilihan tidak valid!\033[0m")
            tekan_enter()
            return
        
        jadwal = data_jadwal_irigasi[id_lahan][pilih_fase - 1]
        
        bersihkan_layar()
        tampilkan_header()
        print(f"📋 DETAIL FASE {jadwal['fase']}")
        print("="*50)
        print(f"Fase Irigasi      : Fase {jadwal['fase']} - {jadwal['nama_fase']}")
        print(f"Tanggal           : {jadwal['tanggal']}")
        print(f"Waktu Irigasi     : {jadwal['waktu']} WIB")
        print(f"Durasi Irigasi    : {jadwal['durasi']:.1f} jam")
        print(f"Nama Petugas      : {jadwal['petugas'] if jadwal['petugas'] else 'Belum ditentukan'}")
        print(f"Status Irigasi    : {jadwal['status']}")
        print(f"Laporan           : {jadwal['laporan'] if jadwal['laporan'] else 'Belum ada laporan'}")
        print("="*50)
        
        tekan_enter()
        
    except:
        print("\n\033[91m❌ Input tidak valid!\033[0m")
        tekan_enter()

# ==================== TAMBAH JADWAL MANUAL ====================
def tambah_jadwal_manual(username):
    bersihkan_layar()
    tampilkan_header()
    print("➕ TAMBAH JADWAL IRIGASI MANUAL")
    print("="*40)
    
    if username not in data_lahan or len(data_lahan[username]) == 0:
        print("\n⚠️  Belum ada lahan.")
        tekan_enter()
        return
    
    print("\nPilih Lahan:")
    for i, lahan in enumerate(data_lahan[username], 1):
        print(f"{i}. {lahan['id_lahan']} - {lahan['alamat']}")
    
    pilih_lahan = input("\nPilih nomor lahan: ")
    
    try:
        pilih_lahan = int(pilih_lahan) - 1
        if pilih_lahan < 0 or pilih_lahan >= len(data_lahan[username]):
            print("\n\033[91m❌ Pilihan tidak valid!\033[0m")
            tekan_enter()
            return
        
        id_lahan = data_lahan[username][pilih_lahan]['id_lahan']
        
    except:
        print("\n\033[91m❌ Input tidak valid!\033[0m")
        tekan_enter()
        return
    
    print("\n(Jadwal di luar 8 fase tanam)")
    nama_kegiatan = input("Nama Kegiatan       : ")
    tanggal = input("Tanggal (DD/MM/YYYY): ")
    waktu = input("Waktu (HH:MM)       : ")
    durasi = input("Durasi (jam)        : ")
    
    try:
        datetime.strptime(tanggal, "%d/%m/%Y")
        durasi_float = float(durasi)
    except:
        print("\n\033[91m❌ Format input salah!\033[0m")
        tekan_enter()
        return
    
    if id_lahan not in data_jadwal_irigasi:
        data_jadwal_irigasi[id_lahan] = []
    
    jadwal = {
        'fase': 'Manual',
        'nama_fase': nama_kegiatan,
        'tanggal': tanggal,
        'waktu': waktu,
        'durasi': durasi_float,
        'petugas': '',
        'status': 'Dijadwalkan',
        'laporan': ''
    }
    
    data_jadwal_irigasi[id_lahan].append(jadwal)
    
    print(f"\n\033[92m✅ Jadwal manual berhasil ditambahkan ke lahan {id_lahan}!\033[0m")
    tekan_enter()

# ==================== UBAH KONDISI LAHAN ====================
def ubah_kondisi_lahan(username):
    bersihkan_layar()
    tampilkan_header()
    print("🌦️  UBAH KONDISI LAHAN")
    print("="*40)
    
    if username not in data_lahan or len(data_lahan[username]) == 0:
        print("\n⚠️  Belum ada lahan.")
        tekan_enter()
        return
    
    print("\nPilih Lahan:")
    for i, lahan in enumerate(data_lahan[username], 1):
        print(f"{i}. {lahan['id_lahan']} - Kondisi: {lahan['kondisi']}")
    
    pilih_lahan = input("\nPilih nomor lahan: ")
    
    try:
        pilih_lahan = int(pilih_lahan) - 1
        if pilih_lahan < 0 or pilih_lahan >= len(data_lahan[username]):
            print("\n\033[91m❌ Pilihan tidak valid!\033[0m")
            tekan_enter()
            return
        
        print("\nKondisi Baru:")
        print("1. Panas ☀️  (Durasi +1 jam)")
        print("2. Cerah 🌤️ (Durasi standar)")
        print("3. Hujan 🌧️ (Fase 1: -1 jam, Fase 2-8: -30 menit)")
        
        pilihan = input("\nPilih kondisi (1/2/3): ")
        
        if pilihan == "1":
            data_lahan[username][pilih_lahan]['kondisi'] = "Panas"
        elif pilihan == "2":
            data_lahan[username][pilih_lahan]['kondisi'] = "Cerah"
        elif pilihan == "3":
            data_lahan[username][pilih_lahan]['kondisi'] = "Hujan"
        else:
            print("\n\033[91m❌ Pilihan tidak valid!\033[0m")
            tekan_enter()
            return
        
        print(f"\n\033[92m✅ Kondisi lahan diubah ke {data_lahan[username][pilih_lahan]['kondisi']}!\033[0m")
        tekan_enter()
        
    except:
        print("\n\033[91m❌ Input tidak valid!\033[0m")
        tekan_enter()

# ==================== LIHAT DAFTAR PETUGAS ====================
def lihat_daftar_petugas(username_petani):
    bersihkan_layar()
    tampilkan_header()
    print("👷 DAFTAR PETUGAS IRIGASI")
    print("="*50)
    
    ada_petugas = False
    for username, petugas in data_petugas.items():
        if petugas['dibuat_oleh'] == username_petani:
            ada_petugas = True
            print(f"\nUsername     : {username}")
            print(f"Nama         : {petugas['nama_lengkap']}")
            print(f"No. Telepon  : {petugas['no_telepon']}")
            print(f"Email        : {petugas['email']}")
            print("-" * 50)
    
    if not ada_petugas:
        print("\n⚠️  Belum ada petugas yang terdaftar.")
    
    tekan_enter()

# ==================== LOGIN PETUGAS ====================
def login_petugas():
    bersihkan_layar()
    tampilkan_header()
    print("🔐 LOGIN PETUGAS IRIGASI")
    print("="*40)
    
    username = input("Username : ")
    email = input("Email    : ")
    password = input("Password : ")
    
    if username in data_petugas:
        petugas = data_petugas[username]
        if petugas['email'] == email and petugas['password'] == password:
            print("\n\033[92m✅ Login berhasil!\033[0m")
            tekan_enter()
            dashboard_petugas(username)
        else:
            print("\n\033[91m❌ Email atau password salah!\033[0m")
            tekan_enter()
    else:
        print("\n\033[91m❌ Username tidak ditemukan!\033[0m")
        tekan_enter()

# ==================== DASHBOARD PETUGAS ====================
def dashboard_petugas(username):
    while True:
        bersihkan_layar()
        tampilkan_header()
        petugas = data_petugas[username]
        
        print(f"👷 DASHBOARD PETUGAS - {petugas['nama_lengkap']}")
        print("="*50)
        
        print("\nMENU:")
        print("1. Lihat Jadwal Irigasi")
        print("2. Update Status Irigasi")
        print("3. Tambah Laporan")
        print("4. Logout")
        
        pilihan = input("\nPilihan Anda: ")
        
        if pilihan == "1":
            lihat_jadwal_petugas(username)
        elif pilihan == "2":
            update_status_irigasi(username)
        elif pilihan == "3":
            tambah_laporan_petugas(username)
        elif pilihan == "4":
            print("\n\033[92m✅ Logout berhasil!\033[0m")
            tekan_enter()
            break
        else:
            print("\n\033[91m❌ Pilihan tidak valid!\033[0m")
            tekan_enter()

# ==================== LIHAT JADWAL PETUGAS ====================
def lihat_jadwal_petugas(username_petugas):
    bersihkan_layar()
    tampilkan_header()
    print("📅 JADWAL IRIGASI")
    print("="*50)
    
    username_petani = data_petugas[username_petugas]['dibuat_oleh']
    
    if username_petani not in data_lahan or len(data_lahan[username_petani]) == 0:
        print("\n⚠️  Belum ada lahan.")
        tekan_enter()
        return
    
    print("\nDaftar Lahan:")
    for i, lahan in enumerate(data_lahan[username_petani], 1):
        id_lahan = lahan['id_lahan']
        jumlah_jadwal = len(data_jadwal_irigasi.get(id_lahan, []))
        print(f"{i}. {id_lahan} - {lahan['alamat']} ({jumlah_jadwal} jadwal)")
    
    pilih = input("\nPilih nomor lahan (0 untuk kembali): ")
    
    try:
        pilih = int(pilih)
        if pilih == 0:
            return
        if pilih < 1 or pilih > len(data_lahan[username_petani]):
            print("\n\033[91m❌ Pilihan tidak valid!\033[0m")
            tekan_enter()
            return
        
        id_lahan = data_lahan[username_petani][pilih - 1]['id_lahan']
        
        if id_lahan not in data_jadwal_irigasi or len(data_jadwal_irigasi[id_lahan]) == 0:
            print(f"\n⚠️  Belum ada jadwal untuk lahan {id_lahan}.")
            tekan_enter()
            return
        
        bersihkan_layar()
        tampilkan_header()
        print(f"📅 JADWAL - LAHAN {id_lahan}")
        print("="*50)
        
        for i, jadwal in enumerate(data_jadwal_irigasi[id_lahan]):
            print(f"\n{i+1}. Fase {jadwal['fase']}: {jadwal['nama_fase']}")
            print(f"   Tanggal: {jadwal['tanggal']} | Waktu: {jadwal['waktu']} WIB")
            print(f"   Durasi: {jadwal['durasi']:.1f} jam | Status: {jadwal['status']}")
        
        tekan_enter()
        
    except:
        print("\n\033[91m❌ Input tidak valid!\033[0m")
        tekan_enter()

# ==================== UPDATE STATUS IRIGASI ====================
def update_status_irigasi(username_petugas):
    bersihkan_layar()
    tampilkan_header()
    print("🔄 UPDATE STATUS IRIGASI")
    print("="*40)
    
    username_petani = data_petugas[username_petugas]['dibuat_oleh']
    
    if username_petani not in data_lahan:
        print("\n⚠️  Belum ada lahan.")
        tekan_enter()
        return
    
    print("\nDaftar Lahan:")
    for i, lahan in enumerate(data_lahan[username_petani], 1):
        print(f"{i}. {lahan['id_lahan']} - {lahan['alamat']}")
    
    pilih_lahan = input("\nPilih nomor lahan: ")
    
    try:
        pilih_lahan = int(pilih_lahan) - 1
        if pilih_lahan < 0 or pilih_lahan >= len(data_lahan[username_petani]):
            print("\n\033[91m❌ Pilihan tidak valid!\033[0m")
            tekan_enter()
            return
        
        id_lahan = data_lahan[username_petani][pilih_lahan]['id_lahan']
        
        if id_lahan not in data_jadwal_irigasi or len(data_jadwal_irigasi[id_lahan]) == 0:
            print(f"\n⚠️  Belum ada jadwal untuk lahan {id_lahan}.")
            tekan_enter()
            return
        
        print("\nDaftar Jadwal:")
        for i, jadwal in enumerate(data_jadwal_irigasi[id_lahan]):
            print(f"{i+1}. Fase {jadwal['fase']}: {jadwal['nama_fase']} - Status: {jadwal['status']}")
        
        pilih_jadwal = input("\nPilih nomor jadwal: ")
        pilih_jadwal = int(pilih_jadwal) - 1
        
        if pilih_jadwal < 0 or pilih_jadwal >= len(data_jadwal_irigasi[id_lahan]):
            print("\n\033[91m❌ Pilihan tidak valid!\033[0m")
            tekan_enter()
            return
        
        print("\nStatus Baru:")
        print("1. Dijadwalkan")
        print("2. Sedang Berjalan")
        print("3. Selesai")
        print("4. Dibatalkan")
        
        status = input("\nPilih status (1-4): ")
        
        status_map = {
            "1": "Dijadwalkan",
            "2": "Sedang Berjalan",
            "3": "Selesai",
            "4": "Dibatalkan"
        }
        
        if status in status_map:
            data_jadwal_irigasi[id_lahan][pilih_jadwal]['status'] = status_map[status]
            data_jadwal_irigasi[id_lahan][pilih_jadwal]['petugas'] = data_petugas[username_petugas]['nama_lengkap']
            print("\n\033[92m✅ Status berhasil diupdate!\033[0m")
        else:
            print("\n\033[91m❌ Pilihan tidak valid!\033[0m")
        
        tekan_enter()
        
    except:
        print("\n\033[91m❌ Input tidak valid!\033[0m")
        tekan_enter()

# ==================== TAMBAH LAPORAN PETUGAS ====================
def tambah_laporan_petugas(username_petugas):
    bersihkan_layar()
    tampilkan_header()
    print("📝 TAMBAH LAPORAN")
    print("="*40)
    
    username_petani = data_petugas[username_petugas]['dibuat_oleh']
    
    if username_petani not in data_lahan:
        print("\n⚠️  Belum ada lahan.")
        tekan_enter()
        return
    
    print("\nDaftar Lahan:")
    for i, lahan in enumerate(data_lahan[username_petani], 1):
        print(f"{i}. {lahan['id_lahan']} - {lahan['alamat']}")
    
    pilih_lahan = input("\nPilih nomor lahan: ")
    
    try:
        pilih_lahan = int(pilih_lahan) - 1
        if pilih_lahan < 0 or pilih_lahan >= len(data_lahan[username_petani]):
            print("\n\033[91m❌ Pilihan tidak valid!\033[0m")
            tekan_enter()
            return
        
        id_lahan = data_lahan[username_petani][pilih_lahan]['id_lahan']
        
        if id_lahan not in data_jadwal_irigasi or len(data_jadwal_irigasi[id_lahan]) == 0:
            print(f"\n⚠️  Belum ada jadwal untuk lahan {id_lahan}.")
            tekan_enter()
            return
        
        print("\nDaftar Jadwal:")
        for i, jadwal in enumerate(data_jadwal_irigasi[id_lahan]):
            print(f"{i+1}. Fase {jadwal['fase']}: {jadwal['nama_fase']}")
        
        pilih_jadwal = input("\nPilih nomor jadwal: ")
        pilih_jadwal = int(pilih_jadwal) - 1
        
        if pilih_jadwal < 0 or pilih_jadwal >= len(data_jadwal_irigasi[id_lahan]):
            print("\n\033[91m❌ Pilihan tidak valid!\033[0m")
            tekan_enter()
            return
        
        laporan = input("\nMasukkan laporan: ")
        data_jadwal_irigasi[id_lahan][pilih_jadwal]['laporan'] = laporan
        
        print("\n\033[92m✅ Laporan berhasil ditambahkan!\033[0m")
        tekan_enter()
        
    except:
        print("\n\033[91m❌ Input tidak valid!\033[0m")
        tekan_enter()

# ==================== JALANKAN APLIKASI ====================
if __name__ == "__main__":
    menu_utama()