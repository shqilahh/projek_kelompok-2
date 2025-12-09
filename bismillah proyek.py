from datetime import datetime, timedelta
import os
import psycopg2
from psycopg2.extras import RealDictCursor
from colorama import init, Fore, Back, Style
init(autoreset=True)

DB_CONFIG = {
    "host": "localhost",
    "port": "5432",
    "database": "hydrotech",
    "user": "postgres",
    "password": "123456789",
}

def get_db_connection():
    """Membuat koneksi ke database PostgreSQL"""
    try:
        conn = psycopg2.connect(**DB_CONFIG)
        return conn
    except Exception as e:
        print(f"\n❌ ERROR: Gagal koneksi ke database!")
        print(f"Detail: {e}")
        input("\nTekan Enter untuk keluar...")
        exit(1)

def execute_query(query, params=None, fetch=False):
    """Eksekusi query SQL"""
    conn = get_db_connection()
    cur = conn.cursor(cursor_factory=RealDictCursor)
    try:
        cur.execute(query, params)
        if fetch:
            result = cur.fetchall()
            conn.close()
            return result
        else:
            conn.commit()
            conn.close()
            return True
    except Exception as e:
        conn.rollback()
        conn.close()
        print(f"\n❌ ERROR Query: {e}")
        return None if fetch else False

def execute_query_one(query, params=None):
    """Eksekusi query dan ambil satu hasil"""
    conn = get_db_connection()
    cur = conn.cursor(cursor_factory=RealDictCursor)
    try:
        cur.execute(query, params)
        result = cur.fetchone()
        conn.close()
        return result
    except Exception as e:
        conn.close()
        print(f"\n❌ ERROR Query: {e}")
        return None

def clear_screen():
    """Membersihkan layar terminal"""
    os.system('cls' if os.name == 'nt' else 'clear')

def get_next_id(prefix, table, id_column):
    """Generate ID berikutnya (L001, J001, dst)"""
    query = f"SELECT {id_column} FROM {table} WHERE {id_column} LIKE %s ORDER BY {id_column} DESC LIMIT 1"
    result = execute_query_one(query, (f"{prefix}%",))
    
    if result:
        last_id = result[id_column]
        num = int(last_id[1:]) + 1
        return f"{prefix}{num:03d}"
    else:
        return f"{prefix}001"

def hitung_durasi(fase, kondisi_lahan, luas_lahan):
    """Menghitung durasi irigasi menggunakan function PostgreSQL"""
    query = "SELECT hitung_durasi_irigasi(%s, %s, %s) as durasi"
    result = execute_query_one(query, (fase, kondisi_lahan, luas_lahan))
    return result['durasi'] if result else 1.0

def tampilkan_header():
    print()
    print(f"{Fore.CYAN}SELAMAT DATANG DI".center(80))
    print()  
    print("                                                                                     ")
    print(f"{Fore.GREEN}       ██╗  ██╗██╗   ██╗██████╗ ██████╗  ██████╗ ████████╗███████╗ ██████╗██╗  ██╗   ")
    print(f"{Fore.GREEN}       ██║  ██║╚██╗ ██╔╝██╔══██╗██╔══██╗██╔═══██╗╚══██╔══╝██╔════╝██╔════╝██║  ██║   ")
    print(f"{Fore.GREEN}       ███████║ ╚████╔╝ ██║  ██║██████╔╝██║   ██║   ██║   █████╗  ██║     ███████║   ")
    print(f"{Fore.GREEN}       ██╔══██║  ╚██╔╝  ██║  ██║██╔══██╗██║   ██║   ██║   ██╔══╝  ██║     ██╔══██║   ")
    print(f"{Fore.GREEN}       ██║  ██║   ██║   ██████╔╝██║  ██║╚██████╔╝   ██║   ███████╗╚██████╗██║  ██║   ")
    print(f"{Fore.GREEN}       ╚═╝  ╚═╝   ╚═╝   ╚═════╝ ╚═╝  ╚═╝ ╚═════╝    ╚═╝   ╚══════╝ ╚═════╝╚═╝  ╚═╝   ")
    print("                                                                                     ")
    print()  
    print()
    print(f"{Fore.CYAN}Air Tepat, Jadwal Cepat, Panen Hebat".center(80))
    print()
    print(f"{Fore.YELLOW}" + "="*80)
    print(f"{Fore.YELLOW}   Sistem Informasi Irigasi Jagung".center(80))
    print(f"{Fore.YELLOW}" + "="*80 + "\n")

def menu_utama():
    print(f"\n{Fore.CYAN}" + "="*60)
    print(f"{Fore.CYAN}{' '*20}MENU UTAMA")
    print(f"{Fore.CYAN}" + "="*60)
    print(f"{Fore.WHITE}{' '*18}Login sebagai :")
    print(f"{Fore.CYAN}" + "="*60)
    print(f"{Fore.GREEN}1. Petani")
    print(f"{Fore.BLUE}2. Petugas Irigasi")
    print(f"{Fore.MAGENTA}3. Admin")
    print(f"{Fore.RED}4. Keluar")
    print(f"{Fore.CYAN}" + "="*60)
    return input(f"{Fore.YELLOW}Pilih menu (1-4): ")

# FUNGSI PETANI
def menu_auth_petani():
    print("\n=== PETANI ===")
    print("1. Login")
    print("2. Registrasi")
    print("3. Kembali")
    return input("Pilih menu (1-3): ")

def registrasi_petani():
    clear_screen()
    print("\n" + "="*60)
    print(" "*20 + "REGISTRASI PETANI")
    print("="*60)
    
    username = input("Masukkan Username: ")
    
    query = "SELECT username FROM petani WHERE username = %s"
    if execute_query_one(query, (username,)):
        print("Username sudah terdaftar!")
        input("\nTekan Enter untuk kembali...")
        return None
    
    nama = input("Masukkan Nama Lengkap: ")
    telepon = input("Masukkan No. Telepon: ")
    alamat = input("Masukkan Alamat: ")
    email = input("Masukkan Email: ")
    password = input("Masukkan Password: ")
    
    query = """
        INSERT INTO petani (username, nama, telepon, alamat, email, password)
        VALUES (%s, %s, %s, %s, %s, %s)
    """
    if execute_query(query, (username, nama, telepon, alamat, email, password)):
        print("\n" + "="*60)
        print("Registrasi berhasil!")
        print("="*60)
        input("\nTekan Enter untuk melanjutkan ke data lahan...")
        
        tambah_lahan_awal(username)
        return username
    else:
        print("Gagal registrasi!")
        return None

def tambah_lahan_awal(username):
    clear_screen()
    print("\n" + "="*60)
    print(" "*22 + "DATA LAHAN")
    print("="*60)
    
    luas = float(input("Masukkan Luas Lahan (m2): "))
    alamat = input("Masukkan Alamat Lahan: ")
    
    print("\nKondisi Lahan:")
    print("1. Panas")
    print("2. Cerah")
    print("3. Hujan")
    kondisi_pilihan = input("Pilih kondisi (1-3): ")
    kondisi_map = {'1': 'panas', '2': 'cerah', '3': 'hujan'}
    kondisi = kondisi_map.get(kondisi_pilihan, 'cerah')
    
    query = "SELECT username, nama FROM petugas_irigasi WHERE petani_username = %s"
    petugas_list = execute_query(query, (username,), fetch=True)
    
    petugas_terpilih = None
    if petugas_list:
        print("\nPilih Petugas Irigasi untuk lahan ini:")
        print("0. Tanpa petugas (atur nanti)")
        for i, petugas in enumerate(petugas_list, 1):
            print(f"{i}. {petugas['nama']}")
        
        try:
            pilih_petugas = int(input("\nPilih nomor petugas: "))
            if pilih_petugas > 0 and pilih_petugas <= len(petugas_list):
                petugas_terpilih = petugas_list[pilih_petugas - 1]['username']
        except:
            pass
    
    lahan_id = get_next_id('L', 'lahan', 'lahan_id')
    
    query = """
        INSERT INTO lahan (lahan_id, pemilik_username, luas, alamat, kondisi, petugas_username)
        VALUES (%s, %s, %s, %s, %s, %s)
    """
    if execute_query(query, (lahan_id, username, luas, alamat, kondisi, petugas_terpilih)):
        print("\n" + "="*60)
        print(f"Data lahan berhasil disimpan! ID Lahan: {lahan_id}")
        if petugas_terpilih:
            petugas_nama = execute_query_one("SELECT nama FROM petugas_irigasi WHERE username = %s", (petugas_terpilih,))
            print(f"Petugas: {petugas_nama['nama']}")
        print("="*60)
    
    input("\nTekan Enter untuk kembali...")

def login_petani():
    clear_screen()
    print("\n" + "="*60)
    print(" "*22 + "LOGIN PETANI")
    print("="*60)
    
    username = input("Username: ")
    email = input("Email: ")
    password = input("Password: ")
    
    query = "SELECT * FROM petani WHERE username = %s AND email = %s AND password = %s"
    petani = execute_query_one(query, (username, email, password))
    
    if petani:
        print("\n" + "="*60)
        print(f"Login berhasil! Selamat datang {petani['nama']}")
        print("="*60)
        input("\nTekan Enter untuk melanjutkan...")
        return username
    
    print("\nLogin gagal! Username, email, atau password salah.")
    input("\nTekan Enter untuk kembali...")
    return None

def menu_petani(username):
    while True:
        clear_screen()
        
        query = "SELECT * FROM petani WHERE username = %s"
        petani = execute_query_one(query, (username,))
        
        print(f"\n{'='*60}")
        print(f" MENU PETANI - {petani['nama']}")
        print(f"{'='*60}")
        print("1. Lihat Data Diri")
        print("2. Lihat Data Lahan")
        print("3. Tambah Petugas Irigasi")
        print("4. Tambah Fase Tanam untuk Pengirigasian")
        print("5. Lihat Jadwal Irigasi")
        print("6. Tambah Jadwal Irigasi Manual")
        print("7. Tambah Lahan")
        print("8. Ubah Kondisi Lahan")
        print("9. Edit Petugas Lahan")
        print("10. Keluar")
        print("="*60)
        
        pilihan = input("Pilih menu (1-10): ")
        
        if pilihan == '1':
            lihat_data_diri_petani(username)
        elif pilihan == '2':
            lihat_data_lahan_petani(username)
        elif pilihan == '3':
            tambah_petugas_irigasi(username)
        elif pilihan == '4':
            tambah_fase_tanam(username)
        elif pilihan == '5':
            lihat_jadwal_irigasi(username)
        elif pilihan == '6':
            tambah_jadwal_manual(username)
        elif pilihan == '7':
            tambah_lahan_baru(username)
        elif pilihan == '8':
            ubah_kondisi_lahan(username)
        elif pilihan == '9':
            edit_petugas_lahan(username)
        elif pilihan == '10':
            break

def lihat_data_diri_petani(username):
    clear_screen()
    print("\n" + "="*60)
    print(" "*23 + "DATA DIRI PETANI")
    print("="*60)
    
    query = "SELECT * FROM view_petani_statistik WHERE username = %s"
    petani = execute_query_one(query, (username,))
    
    if petani:
        print(f"\nUsername       : {petani['username']}")
        print(f"Nama Lengkap   : {petani['nama']}")
        print(f"No. Telepon    : {petani['telepon']}")
        print(f"Alamat         : {petani['alamat']}")
        print(f"Email          : {petani['email']}")
        
        print(f"\n--- STATISTIK ---")
        print(f"Jumlah Lahan   : {petani['jumlah_lahan']}")
        print(f"Jumlah Petugas : {petani['jumlah_petugas']}")
        print(f"Total Luas Lahan: {petani['total_luas_lahan']:.2f} m2")
        print(f"Total Jadwal Irigasi: {petani['total_jadwal']}")
        
        query_petugas = "SELECT username, nama, telepon FROM petugas_irigasi WHERE petani_username = %s"
        petugas_list = execute_query(query_petugas, (username,), fetch=True)
        
        print("\n--- DAFTAR PETUGAS IRIGASI ---")
        if petugas_list:
            for petugas in petugas_list:
                print(f"• {petugas['nama']} ({petugas['username']})")
                print(f"  Telepon: {petugas['telepon']}")
        else:
            print("Belum ada petugas irigasi")
    
    print("="*60)
    input("\nTekan Enter untuk kembali...")

def lihat_data_lahan_petani(username):
    clear_screen()
    print("\n" + "="*60)
    print(" "*23 + "DATA LAHAN")
    print("="*60)
    
    query = """
        SELECT l.*, p.nama as nama_petugas,
               COUNT(j.jadwal_id) as jumlah_jadwal
        FROM lahan l
        LEFT JOIN petugas_irigasi p ON l.petugas_username = p.username
        LEFT JOIN jadwal_irigasi j ON l.lahan_id = j.lahan_id
        WHERE l.pemilik_username = %s
        GROUP BY l.lahan_id, l.pemilik_username, l.luas, l.alamat, l.kondisi, 
                 l.petugas_username, l.created_at, p.nama
        ORDER BY l.lahan_id
    """
    lahan_list = execute_query(query, (username,), fetch=True)
    
    if not lahan_list:
        print("\nAnda belum memiliki lahan!")
        input("\nTekan Enter untuk kembali...")
        return
    
    print(f"\nJumlah Lahan: {len(lahan_list)}")
    
    total_luas = sum(float(lahan['luas']) for lahan in lahan_list)
    print(f"Total Luas: {total_luas:.2f} m2")
    
    print("\n" + "="*60)
    
    for i, lahan in enumerate(lahan_list, 1):
        print(f"\n--- LAHAN {i} ---")
        print(f"ID Lahan       : {lahan['lahan_id']}")
        print(f"Alamat         : {lahan['alamat']}")
        print(f"Luas           : {lahan['luas']} m2")
        print(f"Kondisi        : {lahan['kondisi'].capitalize()}")
        
        if lahan['nama_petugas']:
            print(f"Petugas        : {lahan['nama_petugas']}")
        else:
            print(f"Petugas        : Belum ditugaskan")
        
        print(f"Jumlah Jadwal  : {lahan['jumlah_jadwal']}")
        
        query_jadwal = """
            SELECT status, fase, nama_fase
            FROM jadwal_irigasi
            WHERE lahan_id = %s
            ORDER BY tanggal DESC, created_at DESC
            LIMIT 1
        """
        jadwal_terbaru = execute_query_one(query_jadwal, (lahan['lahan_id'],))
        
        if jadwal_terbaru:
            print(f"Status Terbaru : {jadwal_terbaru['status'].capitalize()}")
            print(f"Fase Terakhir  : Fase {jadwal_terbaru['fase']} - {jadwal_terbaru['nama_fase']}")
    
    print("\n" + "="*60)
    input("\nTekan Enter untuk kembali...")

def tambah_petugas_irigasi(username):
    clear_screen()
    print("\n" + "="*60)
    print(" "*15 + "REGISTRASI PETUGAS IRIGASI")
    print("="*60)
    
    username_petugas = input("Masukkan Username Petugas: ")
    
    query = "SELECT username FROM petugas_irigasi WHERE username = %s"
    if execute_query_one(query, (username_petugas,)):
        print("Username petugas sudah terdaftar!")
        input("\nTekan Enter untuk kembali...")
        return
    
    nama = input("Masukkan Nama Lengkap: ")
    telepon = input("Masukkan No. Telepon: ")
    alamat = input("Masukkan Alamat: ")
    email = input("Masukkan Email: ")
    password = input("Masukkan Password: ")
    
    query = """
        INSERT INTO petugas_irigasi (username, nama, telepon, alamat, email, password, petani_username)
        VALUES (%s, %s, %s, %s, %s, %s, %s)
    """
    if execute_query(query, (username_petugas, nama, telepon, alamat, email, password, username)):
        print("\n" + "="*60)
        print(f"Petugas {nama} berhasil didaftarkan!")
        print("="*60)
    else:
        print("Gagal mendaftarkan petugas!")
    
    input("\nTekan Enter untuk kembali...")

def tambah_fase_tanam(username):
    clear_screen()
    print("\n" + "="*60)
    print(" "*20 + "TAMBAH FASE TANAM")
    print("="*60)
    
    query = """
        SELECT l.lahan_id, l.alamat, l.luas, l.petugas_username, p.nama as nama_petugas
        FROM lahan l
        LEFT JOIN petugas_irigasi p ON l.petugas_username = p.username
        WHERE l.pemilik_username = %s
        ORDER BY l.lahan_id
    """
    lahan_list = execute_query(query, (username,), fetch=True)
    
    if not lahan_list:
        print("Anda belum memiliki lahan!")
        input("\nTekan Enter untuk kembali...")
        return
    
    print("\nDaftar Lahan Anda:")
    for i, lahan in enumerate(lahan_list, 1):
        petugas_info = lahan['nama_petugas'] if lahan['nama_petugas'] else "Belum ada petugas"
        print(f"{i}. {lahan['lahan_id']} - {lahan['alamat']} ({lahan['luas']} m2)")
        print(f"   Petugas: {petugas_info}")
    
    try:
        pilih_lahan = int(input("\nPilih nomor lahan: ")) - 1
        if pilih_lahan < 0 or pilih_lahan >= len(lahan_list):
            print("Pilihan tidak valid!")
            input("\nTekan Enter untuk kembali...")
            return
        
        lahan = lahan_list[pilih_lahan]
        
        if not lahan['petugas_username']:
            print("\nLahan ini belum memiliki petugas irigasi!")
            print("Silakan atur petugas terlebih dahulu di menu 'Edit Petugas Lahan'.")
            input("\nTekan Enter untuk kembali...")
            return
        
        query_fase = "SELECT fase, nama_fase FROM konfigurasi_fase ORDER BY fase"
        fase_list = execute_query(query_fase, fetch=True)
        
        print("\n" + "="*60)
        print(" "*20 + "8 FASE TANAM")
        print("="*60)
        for fase in fase_list:
            print(f"Fase {fase['fase']}: {fase['nama_fase']}")
        
        fase_awal = int(input("\nMulai dari fase ke berapa? (1-8): "))
        if fase_awal < 1 or fase_awal > 8:
            print("Fase tidak valid!")
            input("\nTekan Enter untuk kembali...")
            return
        
        print(f"\nTanggal untuk Fase {fase_awal}:")
        tanggal_str = input("Masukkan tanggal (DD-MM-YYYY): ")
        try:
            tanggal_awal = datetime.strptime(tanggal_str, "%d-%m-%Y")
        except:
            print("Format tanggal salah!")
            input("\nTekan Enter untuk kembali...")
            return
        
        waktu_str = input("Masukkan waktu mulai irigasi (HH:MM): ")
        try:
            waktu = datetime.strptime(waktu_str, "%H:%M").time()
        except:
            print("Format waktu salah!")
            input("\nTekan Enter untuk kembali...")
            return
        
        tanggal_current = tanggal_awal
        
        query_kondisi = "SELECT kondisi, luas FROM lahan WHERE lahan_id = %s"
        lahan_detail = execute_query_one(query_kondisi, (lahan['lahan_id'],))
        
        jadwal_dibuat = 0
        for fase_num in range(fase_awal, 9):
            
            query_nama = "SELECT nama_fase FROM konfigurasi_fase WHERE fase = %s"
            fase_info = execute_query_one(query_nama, (fase_num,))
            nama_fase = fase_info['nama_fase'] if fase_info else f"Fase {fase_num}"
            
            durasi = hitung_durasi(fase_num, lahan_detail['kondisi'], float(lahan_detail['luas']))
            
            jadwal_id = get_next_id('J', 'jadwal_irigasi', 'jadwal_id')
            
            query_insert = """
                INSERT INTO jadwal_irigasi 
                (jadwal_id, lahan_id, fase, nama_fase, tanggal, waktu, durasi, 
                 petugas_username, status, waktu_mulai)
                VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
            """
            if execute_query(query_insert, (
                jadwal_id, lahan['lahan_id'], fase_num, nama_fase,
                tanggal_current.date(), waktu, durasi,
                lahan['petugas_username'], 'dijadwalkan', waktu.strftime('%H:%M')
            )):
                jadwal_dibuat += 1
            
            if fase_num < 8:
                tanggal_current += timedelta(days=14)
        
        print("\n" + "="*60)
        print(f"Berhasil membuat {jadwal_dibuat} jadwal irigasi dari Fase {fase_awal} hingga Fase 8!")
        print(f"Petugas: {lahan['nama_petugas']}")
        print("="*60)
        
    except ValueError:
        print("Input tidak valid!")
    
    input("\nTekan Enter untuk kembali...")

def lihat_jadwal_irigasi(username):
    clear_screen()
    print("\n" + "="*60)
    print(" "*20 + "JADWAL IRIGASI")
    print("="*60)
    
    query = """
        SELECT DISTINCT l.lahan_id, l.alamat
        FROM lahan l
        JOIN jadwal_irigasi j ON l.lahan_id = j.lahan_id
        WHERE l.pemilik_username = %s
        ORDER BY l.lahan_id
    """
    lahan_list = execute_query(query, (username,), fetch=True)
    
    if not lahan_list:
        print("\nBelum ada jadwal irigasi!")
        input("\nTekan Enter untuk kembali...")
        return
    
    print("\nPilih Lahan:")
    for i, lahan in enumerate(lahan_list, 1):
        print(f"{i}. {lahan['lahan_id']} - {lahan['alamat']}")
    
    try:
        pilih_lahan = int(input("\nPilih nomor lahan: ")) - 1
        if pilih_lahan < 0 or pilih_lahan >= len(lahan_list):
            print("Pilihan tidak valid!")
            input("\nTekan Enter untuk kembali...")
            return
        
        lahan_id = lahan_list[pilih_lahan]['lahan_id']
        
        query_fase = """
            SELECT DISTINCT fase, nama_fase
            FROM jadwal_irigasi
            WHERE lahan_id = %s
            ORDER BY fase
        """
        fase_list = execute_query(query_fase, (lahan_id,), fetch=True)
        
        print("\nPilih Fase:")
        for fase in fase_list:
            if fase['fase'] <= 8:
                print(f"{fase['fase']}. Fase {fase['fase']} - {fase['nama_fase']}")
            else:
                print(f"{fase['fase']}. Jadwal Manual - {fase['nama_fase']}")
        
        pilih_fase = int(input("\nPilih nomor fase: "))
        
        query_detail = """
            SELECT j.*, l.luas, l.kondisi, l.alamat as alamat_lahan, p.nama as nama_petugas
            FROM jadwal_irigasi j
            JOIN lahan l ON j.lahan_id = l.lahan_id
            LEFT JOIN petugas_irigasi p ON j.petugas_username = p.username
            WHERE j.lahan_id = %s AND j.fase = %s
            ORDER BY j.tanggal
        """
        jadwal_list = execute_query(query_detail, (lahan_id, pilih_fase), fetch=True)
        
        if not jadwal_list:
            print("Tidak ada jadwal untuk fase ini!")
            input("\nTekan Enter untuk kembali...")
            return
        
        clear_screen()
        print("\n" + "="*60)
        print(f" DETAIL JADWAL - FASE {pilih_fase}")
        print("="*60)
        
        for jadwal in jadwal_list:
            print(f"\nID Jadwal       : {jadwal['jadwal_id']}")
            print(f"Fase Irigasi    : Fase {jadwal['fase']} - {jadwal['nama_fase']}")
            print(f"Lahan           : {jadwal['alamat_lahan']}")
            print(f"Luas Lahan      : {jadwal['luas']} m2")
            print(f"Kondisi Lahan   : {jadwal['kondisi'].capitalize()}")
            print(f"Tanggal         : {jadwal['tanggal'].strftime('%d-%m-%Y')}")
            print(f"Waktu Mulai     : {jadwal['waktu_mulai']} WIB")
            
            if jadwal['waktu_selesai']:
                print(f"Waktu Selesai   : {jadwal['waktu_selesai']} WIB")
            else:
                print(f"Waktu Selesai   : Belum selesai")
            
            print(f"Durasi Target   : {jadwal['durasi']:.1f} jam")
            
            if jadwal['nama_petugas']:
                print(f"Nama Petugas    : {jadwal['nama_petugas']}")
            
            print(f"Status          : {jadwal['status'].upper()}")
            
            if jadwal['laporan']:
                print(f"\nLaporan Irigasi :")
                print(jadwal['laporan'])
            else:
                print(f"\nLaporan Irigasi : Belum ada laporan")
            
            print("-"*60)
        
        input("\nTekan Enter untuk kembali...")
        
    except ValueError:
        print("Input tidak valid!")
        input("\nTekan Enter untuk kembali...")

def tambah_jadwal_manual(username):
    clear_screen()
    print("\n" + "="*60)
    print(" "*15 + "TAMBAH JADWAL IRIGASI MANUAL")
    print("="*60)
    
    query = """
        SELECT l.lahan_id, l.alamat, l.luas, l.petugas_username, p.nama as nama_petugas
        FROM lahan l
        LEFT JOIN petugas_irigasi p ON l.petugas_username = p.username
        WHERE l.pemilik_username = %s
        ORDER BY l.lahan_id
    """
    lahan_list = execute_query(query, (username,), fetch=True)
    
    if not lahan_list:
        print("Anda belum memiliki lahan!")
        input("\nTekan Enter untuk kembali...")
        return
    
    print("\nDaftar Lahan Anda:")
    for i, lahan in enumerate(lahan_list, 1):
        petugas_info = lahan['nama_petugas'] if lahan['nama_petugas'] else "Belum ada petugas"
        print(f"{i}. {lahan['lahan_id']} - {lahan['alamat']}")
        print(f"   Petugas: {petugas_info}")
    
    try:
        pilih_lahan = int(input("\nPilih nomor lahan: ")) - 1
        if pilih_lahan < 0 or pilih_lahan >= len(lahan_list):
            print("Pilihan tidak valid!")
            input("\nTekan Enter untuk kembali...")
            return
        
        lahan = lahan_list[pilih_lahan]
        
        if not lahan['petugas_username']:
            print("\nLahan ini belum memiliki petugas irigasi!")
            print("Silakan atur petugas terlebih dahulu di menu 'Edit Petugas Lahan'.")
            input("\nTekan Enter untuk kembali...")
            return
        
        print("\n" + "="*60)
        nama_kegiatan = input("Nama kegiatan irigasi: ")
        tanggal_str = input("Tanggal (DD-MM-YYYY): ")
        waktu_str = input("Waktu mulai (HH:MM): ")
        durasi = float(input("Durasi (jam): "))
        
        tanggal = datetime.strptime(tanggal_str, "%d-%m-%Y")
        waktu = datetime.strptime(waktu_str, "%H:%M").time()
        
        query_max_fase = """
            SELECT MAX(fase) as max_fase
            FROM jadwal_irigasi
            WHERE lahan_id = %s AND fase >= 9
        """
        result = execute_query_one(query_max_fase, (lahan['lahan_id'],))
        fase_manual = result['max_fase'] + 1 if result and result['max_fase'] else 9
        
        jadwal_id = get_next_id('J', 'jadwal_irigasi', 'jadwal_id')
        
        query_insert = """
            INSERT INTO jadwal_irigasi 
            (jadwal_id, lahan_id, fase, nama_fase, tanggal, waktu, durasi,
             petugas_username, status, waktu_mulai)
            VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
        """
        if execute_query(query_insert, (
            jadwal_id, lahan['lahan_id'], fase_manual, nama_kegiatan,
            tanggal.date(), waktu, durasi,
            lahan['petugas_username'], 'dijadwalkan', waktu.strftime('%H:%M')
        )):
            print("\n" + "="*60)
            print(f"Jadwal irigasi manual berhasil ditambahkan! ID: {jadwal_id}")
            print(f"Fase: {fase_manual}")
            print(f"Petugas: {lahan['nama_petugas']}")
            print("="*60)
        
    except Exception as e:
        print(f"Error: {e}")
    
    input("\nTekan Enter untuk kembali...")

def tambah_lahan_baru(username):
    clear_screen()
    print("\n" + "="*60)
    print(" "*20 + "TAMBAH LAHAN BARU")
    print("="*60)
    
    luas = float(input("Masukkan Luas Lahan (m2): "))
    alamat = input("Masukkan Alamat Lahan: ")
    
    print("\nKondisi Lahan:")
    print("1. Panas")
    print("2. Cerah")
    print("3. Hujan")
    kondisi_pilihan = input("Pilih kondisi (1-3): ")
    kondisi_map = {'1': 'panas', '2': 'cerah', '3': 'hujan'}
    kondisi = kondisi_map.get(kondisi_pilihan, 'cerah')
    
    query = "SELECT username, nama FROM petugas_irigasi WHERE petani_username = %s"
    petugas_list = execute_query(query, (username,), fetch=True)
    
    if not petugas_list:
        print("\nAnda belum memiliki petugas irigasi!")
        print("Silakan tambahkan petugas terlebih dahulu.")
        input("\nTekan Enter untuk kembali...")
        return
    
    print("\nPilih Petugas Irigasi untuk lahan ini:")
    print("0. Tanpa petugas (atur nanti)")
    for i, petugas in enumerate(petugas_list, 1):
        print(f"{i}. {petugas['nama']}")
    
    petugas_terpilih = None
    try:
        pilih_petugas = int(input("\nPilih nomor petugas: "))
        if pilih_petugas > 0 and pilih_petugas <= len(petugas_list):
            petugas_terpilih = petugas_list[pilih_petugas - 1]['username']
    except:
        print("Pilihan tidak valid! Lahan akan dibuat tanpa petugas.")
    
    lahan_id = get_next_id('L', 'lahan', 'lahan_id')
    
    query_insert = """
        INSERT INTO lahan (lahan_id, pemilik_username, luas, alamat, kondisi, petugas_username)
        VALUES (%s, %s, %s, %s, %s, %s)
    """
    if execute_query(query_insert, (lahan_id, username, luas, alamat, kondisi, petugas_terpilih)):
        print("\n" + "="*60)
        print(f"Lahan berhasil ditambahkan! ID Lahan: {lahan_id}")
        if petugas_terpilih:
            petugas_nama = next((p['nama'] for p in petugas_list if p['username'] == petugas_terpilih), '')
            print(f"Petugas yang ditugaskan: {petugas_nama}")
        else:
            print("Petugas: Belum ditugaskan")
        print("="*60)
    
    input("\nTekan Enter untuk kembali...")

def ubah_kondisi_lahan(username):
    clear_screen()
    print("\n" + "="*60)
    print(" "*20 + "UBAH KONDISI LAHAN")
    print("="*60)
    
    query = "SELECT lahan_id, alamat, kondisi FROM lahan WHERE pemilik_username = %s ORDER BY lahan_id"
    lahan_list = execute_query(query, (username,), fetch=True)
    
    if not lahan_list:
        print("Anda belum memiliki lahan!")
        input("\nTekan Enter untuk kembali...")
        return
    
    print("\nDaftar Lahan Anda:")
    for i, lahan in enumerate(lahan_list, 1):
        print(f"{i}. {lahan['lahan_id']} - {lahan['alamat']} (Kondisi: {lahan['kondisi'].capitalize()})")
    
    try:
        pilih_lahan = int(input("\nPilih nomor lahan: ")) - 1
        if pilih_lahan < 0 or pilih_lahan >= len(lahan_list):
            print("Pilihan tidak valid!")
            input("\nTekan Enter untuk kembali...")
            return
        
        lahan = lahan_list[pilih_lahan]
        kondisi_lama = lahan['kondisi']
        
        print("\nKondisi Lahan Baru:")
        print("1. Panas")
        print("2. Cerah")
        print("3. Hujan")
        kondisi_pilihan = input("Pilih kondisi (1-3): ")
        kondisi_map = {'1': 'panas', '2': 'cerah', '3': 'hujan'}
        kondisi_baru = kondisi_map.get(kondisi_pilihan, 'cerah')
        
        query_update = "UPDATE lahan SET kondisi = %s WHERE lahan_id = %s"
        execute_query(query_update, (kondisi_baru, lahan['lahan_id']))
        
        query_jadwal = """
            SELECT jadwal_id, fase
            FROM jadwal_irigasi
            WHERE lahan_id = %s AND status != 'selesai'
        """
        jadwal_list = execute_query(query_jadwal, (lahan['lahan_id'],), fetch=True)
        
        query_luas = "SELECT luas FROM lahan WHERE lahan_id = %s"
        lahan_detail = execute_query_one(query_luas, (lahan['lahan_id'],))
        
        jadwal_diupdate = 0
        for jadwal in jadwal_list:
            durasi_baru = hitung_durasi(jadwal['fase'], kondisi_baru, float(lahan_detail['luas']))
            query_update_jadwal = "UPDATE jadwal_irigasi SET durasi = %s WHERE jadwal_id = %s"
            if execute_query(query_update_jadwal, (durasi_baru, jadwal['jadwal_id'])):
                jadwal_diupdate += 1
        
        print("\n" + "="*60)
        print(f"Kondisi lahan berhasil diubah!")
        print(f"Kondisi lama: {kondisi_lama.capitalize()}")
        print(f"Kondisi baru: {kondisi_baru.capitalize()}")
        if jadwal_diupdate > 0:
            print(f"\n{jadwal_diupdate} jadwal irigasi telah diperbarui durasinya")
            print("sesuai dengan kondisi lahan yang baru.")
        print("="*60)
        
    except Exception as e:
        print(f"Error: {e}")
    
    input("\nTekan Enter untuk kembali...")

def edit_petugas_lahan(username):
    clear_screen()
    print("\n" + "="*60)
    print(" "*18 + "EDIT PETUGAS LAHAN")
    print("="*60)
    
    query = """
        SELECT l.lahan_id, l.alamat, l.petugas_username, p.nama as nama_petugas
        FROM lahan l
        LEFT JOIN petugas_irigasi p ON l.petugas_username = p.username
        WHERE l.pemilik_username = %s
        ORDER BY l.lahan_id
    """
    lahan_list = execute_query(query, (username,), fetch=True)
    
    if not lahan_list:
        print("Anda belum memiliki lahan!")
        input("\nTekan Enter untuk kembali...")
        return
    
    print("\nDaftar Lahan Anda:")
    for i, lahan in enumerate(lahan_list, 1):
        petugas_nama = lahan['nama_petugas'] if lahan['nama_petugas'] else "Belum ada petugas"
        print(f"{i}. {lahan['lahan_id']} - {lahan['alamat']}")
        print(f"   Petugas saat ini: {petugas_nama}")
    
    try:
        pilih_lahan = int(input("\nPilih nomor lahan: ")) - 1
        if pilih_lahan < 0 or pilih_lahan >= len(lahan_list):
            print("Pilihan tidak valid!")
            input("\nTekan Enter untuk kembali...")
            return
        
        lahan_id = lahan_list[pilih_lahan]['lahan_id']
        
        query_petugas = "SELECT username, nama FROM petugas_irigasi WHERE petani_username = %s"
        petugas_list = execute_query(query_petugas, (username,), fetch=True)
        
        if not petugas_list:
            print("\nAnda belum memiliki petugas irigasi!")
            print("Silakan tambahkan petugas terlebih dahulu di menu 'Tambah Petugas Irigasi'.")
            input("\nTekan Enter untuk kembali...")
            return
        
        print("\nPilih Petugas Irigasi:")
        for i, petugas in enumerate(petugas_list, 1):
            print(f"{i}. {petugas['nama']}")
        
        pilih_petugas = int(input("\nPilih nomor petugas: "))
        
        if pilih_petugas > 0 and pilih_petugas <= len(petugas_list):
            petugas_username = petugas_list[pilih_petugas - 1]['username']
            
            query_update = "UPDATE lahan SET petugas_username = %s WHERE lahan_id = %s"
            execute_query(query_update, (petugas_username, lahan_id))
            
            query_update_jadwal = "UPDATE jadwal_irigasi SET petugas_username = %s WHERE lahan_id = %s"
            execute_query(query_update_jadwal, (petugas_username, lahan_id))
            
            query_count = "SELECT COUNT(*) as total FROM jadwal_irigasi WHERE lahan_id = %s"
            result = execute_query_one(query_count, (lahan_id,))
            jadwal_diupdate = result['total'] if result else 0
            
            print("\n" + "="*60)
            print(f"Petugas {petugas_list[pilih_petugas - 1]['nama']} berhasil ditugaskan ke lahan {lahan_id}!")
            if jadwal_diupdate > 0:
                print(f"{jadwal_diupdate} jadwal irigasi telah diperbarui petugasnya.")
            print("="*60)
        else:
            print("Pilihan tidak valid!")
        
    except Exception as e:
        print(f"Error: {e}")
    
    input("\nTekan Enter untuk kembali...")

# FUNGSI PETUGAS
def login_petugas():
    clear_screen()
    print("\n" + "="*60)
    print(" "*18 + "LOGIN PETUGAS IRIGASI")
    print("="*60)
    
    username = input("Username: ")
    email = input("Email: ")
    password = input("Password: ")
    
    query = "SELECT * FROM petugas_irigasi WHERE username = %s AND email = %s AND password = %s"
    petugas = execute_query_one(query, (username, email, password))
    
    if petugas:
        print("\n" + "="*60)
        print(f"Login berhasil! Selamat datang {petugas['nama']}")
        print("="*60)
        input("\nTekan Enter untuk melanjutkan...")
        return username
    
    print("\nLogin gagal! Username, email, atau password salah.")
    input("\nTekan Enter untuk kembali...")
    return None

def menu_petugas(username):
    while True:
        clear_screen()
        
        query = "SELECT * FROM petugas_irigasi WHERE username = %s"
        petugas = execute_query_one(query, (username,))
        
        print(f"\n{'='*60}")
        print(f" MENU PETUGAS - {petugas['nama']}")
        print(f"{'='*60}")
        print("1. Lihat Data Diri")
        print("2. Lihat Jadwal Irigasi")
        print("3. Lihat Riwayat Laporan & Kegiatan")
        print("4. Logout")
        print("="*60)
        
        pilihan = input("Pilih menu (1-4): ")
        
        if pilihan == '1':
            lihat_data_diri_petugas(username)
        elif pilihan == '2':
            lihat_jadwal_petugas(username)
        elif pilihan == '3':
            lihat_riwayat_petugas(username)
        elif pilihan == '4':
            print(f"\n{petugas['nama']} berhasil logout!")
            input("\nTekan Enter untuk kembali...")
            break

def lihat_data_diri_petugas(username):
    clear_screen()
    print("\n" + "="*60)
    print(" "*20 + "DATA DIRI PETUGAS")
    print("="*60)
    
    query = "SELECT * FROM view_petugas_statistik WHERE username = %s"
    petugas = execute_query_one(query, (username,))
    
    if petugas:
        print(f"\nUsername       : {petugas['username']}")
        print(f"Nama Lengkap   : {petugas['nama']}")
        print(f"No. Telepon    : {petugas['telepon']}")
        print(f"Alamat         : {petugas['alamat']}")
        print(f"Email          : {petugas['email']}")
        print(f"Petani         : {petugas['nama_petani']}")
        
        print(f"\n--- STATISTIK PEKERJAAN ---")
        print(f"Total Jadwal         : {petugas['total_jadwal']}")
        print(f"Dijadwalkan          : {petugas['jadwal_dijadwalkan']}")
        print(f"Sedang Berjalan      : {petugas['jadwal_berjalan']}")
        print(f"Selesai              : {petugas['jadwal_selesai']}")
        print(f"Dibatalkan           : {petugas['jadwal_dibatalkan']}")
        
        hari_ini = datetime.now().date()
        query_hari_ini = """
            SELECT j.*, l.alamat
            FROM jadwal_irigasi j
            JOIN lahan l ON j.lahan_id = l.lahan_id
            WHERE j.petugas_username = %s AND j.tanggal = %s
            ORDER BY j.waktu
        """
        jadwal_hari_ini = execute_query(query_hari_ini, (username, hari_ini), fetch=True)
        
        if jadwal_hari_ini:
            print(f"\n--- JADWAL HARI INI ({hari_ini.strftime('%d-%m-%Y')}) ---")
            for jadwal in jadwal_hari_ini:
                print(f"• Fase {jadwal['fase']} - {jadwal['nama_fase']}")
                print(f"  Lahan: {jadwal['alamat']}")
                print(f"  Waktu: {jadwal['waktu_mulai']} WIB")
                print(f"  Status: {jadwal['status'].capitalize()}")
        else:
            print(f"\n--- JADWAL HARI INI ---")
            print("Tidak ada jadwal untuk hari ini")
    
    print("\n" + "="*60)
    input("\nTekan Enter untuk kembali...")

def lihat_jadwal_petugas(username):
    clear_screen()
    print("\n" + "="*60)
    print(" "*20 + "JADWAL IRIGASI")
    print("="*60)
    
    query = """
        SELECT DISTINCT l.lahan_id, l.alamat, l.pemilik_username, p.nama as nama_petani
        FROM lahan l
        JOIN petani p ON l.pemilik_username = p.username
        WHERE l.petugas_username = %s OR EXISTS (
            SELECT 1 FROM jadwal_irigasi j 
            WHERE j.lahan_id = l.lahan_id AND j.petugas_username = %s
        )
        ORDER BY l.lahan_id
    """
    lahan_list = execute_query(query, (username, username), fetch=True)
    
    if not lahan_list:
        print("\nAnda belum ditugaskan ke lahan manapun!")
        input("\nTekan Enter untuk kembali...")
        return
    
    print("\n--- LAHAN YANG DITUGASKAN ---")
    for i, lahan in enumerate(lahan_list, 1):
        query_count = """
            SELECT COUNT(*) as jumlah 
            FROM jadwal_irigasi 
            WHERE lahan_id = %s AND petugas_username = %s
        """
        result = execute_query_one(query_count, (lahan['lahan_id'], username))
        jumlah_jadwal = result['jumlah'] if result else 0
        
        print(f"{i}. {lahan['lahan_id']} - {lahan['alamat']}")
        print(f"   Petani: {lahan['nama_petani']} | Jumlah Jadwal: {jumlah_jadwal}")
    
    try:
        pilih_lahan = int(input("\nPilih nomor lahan (0 untuk kembali): "))
        
        if pilih_lahan == 0:
            return
        
        if pilih_lahan < 1 or pilih_lahan > len(lahan_list):
            print("Pilihan tidak valid!")
            input("\nTekan Enter untuk kembali...")
            return
        
        lahan_id_terpilih = lahan_list[pilih_lahan - 1]['lahan_id']
        
        query_fase = """
            SELECT DISTINCT fase, nama_fase
            FROM jadwal_irigasi
            WHERE petugas_username = %s AND lahan_id = %s
            ORDER BY fase
        """
        fase_list = execute_query(query_fase, (username, lahan_id_terpilih), fetch=True)
        
        if not fase_list:
            print(f"\nBelum ada jadwal irigasi untuk lahan ini!")
            input("\nTekan Enter untuk kembali...")
            return
        
        clear_screen()
        lahan_terpilih = lahan_list[pilih_lahan - 1]
        print(f"\n{'='*60}")
        print(f" JADWAL IRIGASI - {lahan_id_terpilih}")
        print(f" {lahan_terpilih['alamat']}")
        print(f"{'='*60}")
        
        print("\nPilih Fase:")
        for fase in fase_list:
            if fase['fase'] <= 8:
                print(f"{fase['fase']}. Fase {fase['fase']} - {fase['nama_fase']}")
            else:
                print(f"{fase['fase']}. Fase {fase['fase']} - {fase['nama_fase']} (Fase Tambahan)")
        
        pilih_fase = int(input("\nPilih nomor fase (0 untuk kembali): "))
        
        if pilih_fase == 0:
            return
        
        if not any(f['fase'] == pilih_fase for f in fase_list):
            print("Fase tidak valid!")
            input("\nTekan Enter untuk kembali...")
            return
        
        while True:
            clear_screen()
            fase_info = next((f for f in fase_list if f['fase'] == pilih_fase), None)
            if pilih_fase <= 8:
                print(f"\n{'='*60}")
                print(f" FASE {pilih_fase} - {fase_info['nama_fase']}")
                print(f" Lahan: {lahan_terpilih['alamat']}")
                print(f"{'='*60}")
            else:
                print(f"\n{'='*60}")
                print(f" FASE {pilih_fase} - {fase_info['nama_fase']} (FASE TAMBAHAN)")
                print(f" Lahan: {lahan_terpilih['alamat']}")
                print(f"{'='*60}")
            
            print("1. Lihat Jadwal")
            print("2. Ubah Status Irigasi")
            print("3. Input Waktu Selesai")
            print("4. Buat/Edit Laporan")
            print("5. Kembali")
            print("="*60)
            
            sub_pilihan = input("Pilih menu (1-5): ")
            
            if sub_pilihan == '1':
                lihat_detail_jadwal_fase(username, pilih_fase, lahan_id_terpilih)
            elif sub_pilihan == '2':
                ubah_status_irigasi_petugas(username, pilih_fase, lahan_id_terpilih)
            elif sub_pilihan == '3':
                input_waktu_selesai(username, pilih_fase, lahan_id_terpilih)
            elif sub_pilihan == '4':
                buat_laporan_fase(username, pilih_fase, lahan_id_terpilih)
            elif sub_pilihan == '5':
                break
    
    except ValueError:
        print("Input tidak valid!")
        input("\nTekan Enter untuk kembali...")

def lihat_detail_jadwal_fase(username, fase, lahan_id):
    clear_screen()
    if fase <= 8:
        query_nama = "SELECT nama_fase FROM konfigurasi_fase WHERE fase = %s"
        fase_info = execute_query_one(query_nama, (fase,))
        nama_fase_str = fase_info['nama_fase'] if fase_info else "Manual"
        print(f"\n{'='*60}")
        print(f" DETAIL JADWAL - FASE {fase} - {nama_fase_str}")
        print(f"{'='*60}")
    else:
        print(f"\n{'='*60}")
        print(f" DETAIL JADWAL - FASE {fase} - FASE TAMBAHAN")
        print(f"{'='*60}")
    
    query = """
        SELECT j.*, l.luas, l.kondisi, l.alamat as alamat_lahan, l.pemilik_username,
               pet.nama as nama_petani
        FROM jadwal_irigasi j
        JOIN lahan l ON j.lahan_id = l.lahan_id
        JOIN petani pet ON l.pemilik_username = pet.username
        WHERE j.petugas_username = %s AND j.fase = %s AND j.lahan_id = %s
        ORDER BY j.tanggal
    """
    jadwal_list = execute_query(query, (username, fase, lahan_id), fetch=True)
    
    if not jadwal_list:
        print("\nTidak ada jadwal untuk fase ini!")
        input("\nTekan Enter untuk kembali...")
        return
    
    for jadwal in jadwal_list:
        print(f"\nID Jadwal         : {jadwal['jadwal_id']}")
        print(f"Petani            : {jadwal['nama_petani']}")
        print(f"Fase Irigasi      : Fase {jadwal['fase']} - {jadwal['nama_fase']}")
        print(f"Informasi Lahan   : {jadwal['alamat_lahan']}")
        print(f"Luas Lahan        : {jadwal['luas']} m2")
        print(f"Kondisi Lahan     : {jadwal['kondisi'].capitalize()}")
        print(f"Tanggal Dijadwalkan: {jadwal['tanggal'].strftime('%d-%m-%Y')}")
        print(f"Waktu Dimulai     : {jadwal['waktu_mulai']} WIB")
        
        if jadwal['waktu_selesai']:
            print(f"Waktu Selesai     : {jadwal['waktu_selesai']} WIB")
        else:
            print(f"Waktu Selesai     : Belum selesai")
        
        print(f"Durasi Target     : {jadwal['durasi']:.1f} jam")
        print(f"Status Irigasi    : {jadwal['status'].upper()}")
        
        if jadwal['laporan']:
            print(f"\nLaporan Irigasi:")
            print(jadwal['laporan'])
        else:
            print(f"\nLaporan Irigasi   : Belum ada laporan")
        
        print("-"*60)
    
    input("\nTekan Enter untuk kembali...")

def ubah_status_irigasi_petugas(username, fase, lahan_id):
    clear_screen()
    print(f"\n{'='*60}")
    print(f" UBAH STATUS IRIGASI - FASE {fase}")
    print(f"{'='*60}")
    
    query = """
        SELECT j.jadwal_id, j.status, l.alamat
        FROM jadwal_irigasi j
        JOIN lahan l ON j.lahan_id = l.lahan_id
        WHERE j.petugas_username = %s AND j.fase = %s AND j.lahan_id = %s
        ORDER BY j.tanggal
    """
    jadwal_list = execute_query(query, (username, fase, lahan_id), fetch=True)
    
    if not jadwal_list:
        print("\nTidak ada jadwal untuk fase ini!")
        input("\nTekan Enter untuk kembali...")
        return
    
    print("\nDaftar Jadwal:")
    for i, jadwal in enumerate(jadwal_list, 1):
        print(f"{i}. {jadwal['jadwal_id']} - {jadwal['alamat']} - Status: {jadwal['status']}")
    
    try:
        pilih = int(input("\nPilih nomor jadwal: ")) - 1
        if pilih < 0 or pilih >= len(jadwal_list):
            print("Pilihan tidak valid!")
            input("\nTekan Enter untuk kembali...")
            return
        
        jadwal_id = jadwal_list[pilih]['jadwal_id']
        status_saat_ini = jadwal_list[pilih]['status']
        
        print(f"\nStatus saat ini: {status_saat_ini.upper()}")
        print("\n=== UBAH STATUS ===")
        print("1. Dijadwalkan")
        print("2. Sedang Berjalan")
        print("3. Selesai")
        print("4. Dibatalkan")
        
        status_pilihan = input("Pilih status baru (1-4): ")
        status_map = {
            '1': 'dijadwalkan',
            '2': 'sedang berjalan',
            '3': 'selesai',
            '4': 'dibatalkan'
        }
        
        if status_pilihan in status_map:
            status_baru = status_map[status_pilihan]
            
            query_update = "UPDATE jadwal_irigasi SET status = %s WHERE jadwal_id = %s"
            execute_query(query_update, (status_baru, jadwal_id))
            
            if status_pilihan == '4':
                alasan = input("\nAlasan pembatalan: ")
                query_laporan = "SELECT laporan FROM jadwal_irigasi WHERE jadwal_id = %s"
                result = execute_query_one(query_laporan, (jadwal_id,))
                
                laporan_baru = result['laporan'] if result and result['laporan'] else ""
                if laporan_baru:
                    laporan_baru += f"\n\nDibatalkan: {alasan}"
                else:
                    laporan_baru = f"Dibatalkan: {alasan}"
                
                query_update_laporan = "UPDATE jadwal_irigasi SET laporan = %s WHERE jadwal_id = %s"
                execute_query(query_update_laporan, (laporan_baru, jadwal_id))
            
            print("\n" + "="*60)
            print(f"Status berhasil diubah menjadi: {status_baru.upper()}")
            print("="*60)
        else:
            print("\nPilihan tidak valid!")
        
        input("\nTekan Enter untuk kembali...")
    
    except ValueError:
        print("Input tidak valid!")
        input("\nTekan Enter untuk kembali...")

def input_waktu_selesai(username, fase, lahan_id):
    clear_screen()
    print(f"\n{'='*60}")
    print(f" INPUT WAKTU SELESAI - FASE {fase}")
    print(f"{'='*60}")
    
    query = """
        SELECT j.jadwal_id, j.waktu_mulai, j.waktu_selesai, l.alamat
        FROM jadwal_irigasi j
        JOIN lahan l ON j.lahan_id = l.lahan_id
        WHERE j.petugas_username = %s AND j.fase = %s AND j.lahan_id = %s
        ORDER BY j.tanggal
    """
    jadwal_list = execute_query(query, (username, fase, lahan_id), fetch=True)
    
    if not jadwal_list:
        print("\nTidak ada jadwal untuk fase ini!")
        input("\nTekan Enter untuk kembali...")
        return
    
    print("\nDaftar Jadwal:")
    for i, jadwal in enumerate(jadwal_list, 1):
        waktu_selesai = jadwal['waktu_selesai'] if jadwal['waktu_selesai'] else "Belum diisi"
        print(f"{i}. {jadwal['jadwal_id']} - {jadwal['alamat']} - Waktu Selesai: {waktu_selesai}")
    
    try:
        pilih = int(input("\nPilih nomor jadwal: ")) - 1
        if pilih < 0 or pilih >= len(jadwal_list):
            print("Pilihan tidak valid!")
            input("\nTekan Enter untuk kembali...")
            return
        
        jadwal_id = jadwal_list[pilih]['jadwal_id']
        waktu_mulai = jadwal_list[pilih]['waktu_mulai']
        
        print(f"\nWaktu Mulai: {waktu_mulai} WIB")
        waktu_selesai = input("Masukkan waktu selesai (HH:MM): ")
        
        try:
            datetime.strptime(waktu_selesai, "%H:%M")
            
            query_update = "UPDATE jadwal_irigasi SET waktu_selesai = %s WHERE jadwal_id = %s"
            execute_query(query_update, (waktu_selesai, jadwal_id))
            
            mulai = datetime.strptime(waktu_mulai, "%H:%M")
            selesai = datetime.strptime(waktu_selesai, "%H:%M")
            
            if selesai < mulai:
                selesai = datetime.combine(datetime.now().date() + timedelta(days=1), selesai.time())
                mulai = datetime.combine(datetime.now().date(), mulai.time())
            else:
                selesai = datetime.combine(datetime.now().date(), selesai.time())
                mulai = datetime.combine(datetime.now().date(), mulai.time())
            
            durasi_aktual = (selesai - mulai).seconds / 3600
            
            query_durasi = "UPDATE jadwal_irigasi SET durasi_aktual = %s WHERE jadwal_id = %s"
            execute_query(query_durasi, (durasi_aktual, jadwal_id))
            
            print("\n" + "="*60)
            print(f"Waktu selesai berhasil disimpan: {waktu_selesai} WIB")
            print(f"Durasi aktual: {durasi_aktual:.1f} jam")
            print("="*60)
        except:
            print("\nFormat waktu salah! Gunakan format HH:MM")
        
        input("\nTekan Enter untuk kembali...")
    
    except ValueError:
        print("Input tidak valid!")
        input("\nTekan Enter untuk kembali...")

def buat_laporan_fase(username, fase, lahan_id):
    clear_screen()
    print(f"\n{'='*60}")
    print(f" BUAT/EDIT LAPORAN - FASE {fase}")
    print(f"{'='*60}")
    
    query = """
        SELECT j.jadwal_id, j.laporan, l.alamat
        FROM jadwal_irigasi j
        JOIN lahan l ON j.lahan_id = l.lahan_id
        WHERE j.petugas_username = %s AND j.fase = %s AND j.lahan_id = %s
        ORDER BY j.tanggal
    """
    jadwal_list = execute_query(query, (username, fase, lahan_id), fetch=True)
    
    if not jadwal_list:
        print("\nTidak ada jadwal untuk fase ini!")
        input("\nTekan Enter untuk kembali...")
        return
    
    print("\nDaftar Jadwal:")
    for i, jadwal in enumerate(jadwal_list, 1):
        status_laporan = "Ada laporan" if jadwal['laporan'] else "Belum ada laporan"
        print(f"{i}. {jadwal['jadwal_id']} - {jadwal['alamat']} - {status_laporan}")
    
    try:
        pilih = int(input("\nPilih nomor jadwal: ")) - 1
        if pilih < 0 or pilih >= len(jadwal_list):
            print("Pilihan tidak valid!")
            input("\nTekan Enter untuk kembali...")
            return
        
        jadwal_id = jadwal_list[pilih]['jadwal_id']
        laporan_lama = jadwal_list[pilih]['laporan']
        
        query_detail = """
            SELECT j.*, l.alamat
            FROM jadwal_irigasi j
            JOIN lahan l ON j.lahan_id = l.lahan_id
            WHERE j.jadwal_id = %s
        """
        jadwal = execute_query_one(query_detail, (jadwal_id,))
        
        clear_screen()
        print(f"\n{'='*60}")
        print(f" LAPORAN IRIGASI - {jadwal_id}")
        print(f"{'='*60}")
        print(f"Kegiatan: {jadwal['nama_fase']}")
        print(f"Tanggal: {jadwal['tanggal'].strftime('%d-%m-%Y')}")
        
        pilihan_laporan = '2'
        if laporan_lama:
            print(f"\nLaporan sebelumnya:")
            print("-"*60)
            print(laporan_lama)
            print("-"*60)
            print("\n1. Tambahkan ke laporan")
            print("2. Ganti laporan")
            print("3. Batal")
            pilihan_laporan = input("Pilih (1-3): ")
            
            if pilihan_laporan == '3':
                return
        
        print("\n--- Buat Laporan ---")
        print("Silakan isi informasi berikut:")
        kondisi_umum = input("Kondisi umum irigasi (lancar/ada hambatan): ")
        hambatan = input("Hambatan yang ditemui (kosongkan jika tidak ada): ")
        kerusakan = input("Kerusakan yang ditemui (kosongkan jika tidak ada): ")
        catatan = input("Catatan tambahan: ")
        
        query_petugas = "SELECT nama FROM petugas_irigasi WHERE username = %s"
        petugas = execute_query_one(query_petugas, (username,))
        nama_petugas = petugas['nama'] if petugas else username
        
        laporan_baru = f"=== LAPORAN IRIGASI ===\n"
        laporan_baru += f"Tanggal Laporan: {datetime.now().strftime('%d-%m-%Y %H:%M')}\n"
        laporan_baru += f"Petugas: {nama_petugas}\n"
        laporan_baru += f"Kondisi Umum: {kondisi_umum}\n"
        if hambatan:
            laporan_baru += f"Hambatan: {hambatan}\n"
        if kerusakan:
            laporan_baru += f"Kerusakan: {kerusakan}\n"
        if catatan:
            laporan_baru += f"Catatan: {catatan}\n"
        
        laporan_baru += f"Waktu Mulai: {jadwal['waktu_mulai']} WIB\n"
        if jadwal['waktu_selesai']:
            laporan_baru += f"Waktu Selesai: {jadwal['waktu_selesai']} WIB\n"
        if jadwal['durasi_aktual']:
            laporan_baru += f"Durasi Aktual: {jadwal['durasi_aktual']:.1f} jam\n"
            laporan_baru += f"Durasi Target: {jadwal['durasi']:.1f} jam\n"
        
        if pilihan_laporan == '1' and laporan_lama:
            laporan_final = f"{laporan_lama}\n\n{laporan_baru}"
        else:
            laporan_final = laporan_baru
        
        query_update = "UPDATE jadwal_irigasi SET laporan = %s WHERE jadwal_id = %s"
        execute_query(query_update, (laporan_final, jadwal_id))
        
        print("\n" + "="*60)
        print(f"Laporan berhasil disimpan untuk {jadwal_id}!")
        print("="*60)
        input("\nTekan Enter untuk kembali...")
    
    except ValueError:
        print("Input tidak valid!")
        input("\nTekan Enter untuk kembali...")

def lihat_riwayat_petugas(username):
    clear_screen()
    print("\n" + "="*60)
    print(" "*17 + "RIWAYAT LAPORAN & KEGIATAN")
    print("="*60)
    
    query_lahan = """
        SELECT DISTINCT l.lahan_id, l.alamat, l.pemilik_username, p.nama as nama_petani
        FROM lahan l
        JOIN petani p ON l.pemilik_username = p.username
        WHERE l.petugas_username = %s OR EXISTS (
            SELECT 1 FROM jadwal_irigasi j 
            WHERE j.lahan_id = l.lahan_id AND j.petugas_username = %s
        )
        ORDER BY l.lahan_id
    """
    lahan_list = execute_query(query_lahan, (username, username), fetch=True)
    
    if not lahan_list:
        print("\nAnda belum ditugaskan ke lahan manapun!")
        input("\nTekan Enter untuk kembali...")
        return
    
    print("\n--- PILIH LAHAN ---")
    print("0. Semua Lahan")
    for i, lahan in enumerate(lahan_list, 1):
        query_count = """
            SELECT COUNT(*) as jumlah 
            FROM jadwal_irigasi 
            WHERE lahan_id = %s AND petugas_username = %s
        """
        result = execute_query_one(query_count, (lahan['lahan_id'], username))
        jumlah_riwayat = result['jumlah'] if result else 0
        
        print(f"{i}. {lahan['lahan_id']} - {lahan['alamat']}")
        print(f"   Petani: {lahan['nama_petani']} | Jumlah Riwayat: {jumlah_riwayat}")
    
    try:
        pilih_lahan = int(input("\nPilih nomor lahan: "))
        
        if pilih_lahan == 0:
            query_riwayat = """
                SELECT j.*, l.alamat as alamat_lahan
                FROM jadwal_irigasi j
                JOIN lahan l ON j.lahan_id = l.lahan_id
                WHERE j.petugas_username = %s
                ORDER BY j.tanggal DESC
            """
            riwayat = execute_query(query_riwayat, (username,), fetch=True)
        elif pilih_lahan > 0 and pilih_lahan <= len(lahan_list):
            lahan_id_terpilih = lahan_list[pilih_lahan - 1]['lahan_id']
            query_riwayat = """
                SELECT j.*, l.alamat as alamat_lahan
                FROM jadwal_irigasi j
                JOIN lahan l ON j.lahan_id = l.lahan_id
                WHERE j.petugas_username = %s AND j.lahan_id = %s
                ORDER BY j.tanggal DESC
            """
            riwayat = execute_query(query_riwayat, (username, lahan_id_terpilih), fetch=True)
        else:
            print("Pilihan tidak valid!")
            input("\nTekan Enter untuk kembali...")
            return
        
        if not riwayat:
            print("\nBelum ada riwayat kegiatan!")
            input("\nTekan Enter untuk kembali...")
            return
        
        clear_screen()
        print("\n" + "="*60)
        print(" "*20 + "DAFTAR RIWAYAT")
        print("="*60)
        
        for i, jadwal in enumerate(riwayat, 1):
            print(f"{i}. {jadwal['jadwal_id']} - {jadwal['nama_fase']}")
            print(f"   Lahan: {jadwal['alamat_lahan']} - {jadwal['tanggal'].strftime('%d-%m-%Y')} - {jadwal['status']}")
        
        pilih = input("\nPilih nomor untuk melihat detail (0 untuk kembali): ")
        
        if pilih == '0':
            return
        
        idx = int(pilih) - 1
        if 0 <= idx < len(riwayat):
            jadwal = riwayat[idx]
            
            query_detail = """
                SELECT j.*, l.alamat as alamat_lahan, l.luas, l.kondisi, 
                       p.nama as nama_petani
                FROM jadwal_irigasi j
                JOIN lahan l ON j.lahan_id = l.lahan_id
                JOIN petani p ON l.pemilik_username = p.username
                WHERE j.jadwal_id = %s
            """
            jadwal_detail = execute_query_one(query_detail, (jadwal['jadwal_id'],))
            
            clear_screen()
            print(f"\n{'='*60}")
            print(f" DETAIL RIWAYAT - {jadwal_detail['jadwal_id']}")
            print(f"{'='*60}")
            print(f"Petani            : {jadwal_detail['nama_petani']}")
            print(f"Lahan             : {jadwal_detail['lahan_id']} - {jadwal_detail['alamat_lahan']}")
            print(f"Luas              : {jadwal_detail['luas']} m2")
            print(f"Kondisi Lahan     : {jadwal_detail['kondisi'].capitalize()}")
            
            if jadwal_detail['fase'] <= 8:
                print(f"Kegiatan          : Fase {jadwal_detail['fase']} - {jadwal_detail['nama_fase']}")
            else:
                print(f"Kegiatan          : Fase {jadwal_detail['fase']} - {jadwal_detail['nama_fase']} (Fase Tambahan)")
            
            print(f"Tanggal           : {jadwal_detail['tanggal'].strftime('%d-%m-%Y')}")
            print(f"Waktu Dijadwalkan : {jadwal_detail['waktu'].strftime('%H:%M')} WIB")
            print(f"Durasi Target     : {jadwal_detail['durasi']:.1f} jam")
            
            if jadwal_detail['waktu_mulai']:
                print(f"Waktu Mulai Aktual: {jadwal_detail['waktu_mulai']} WIB")
            if jadwal_detail['waktu_selesai']:
                print(f"Waktu Selesai Aktual: {jadwal_detail['waktu_selesai']} WIB")
            if jadwal_detail['durasi_aktual']:
                print(f"Durasi Aktual     : {jadwal_detail['durasi_aktual']:.1f} jam")
            
            print(f"Status            : {jadwal_detail['status'].upper()}")
            
            print(f"\n{'='*60}")
            print("LAPORAN:")
            print(f"{'='*60}")
            if jadwal_detail['laporan']:
                print(jadwal_detail['laporan'])
            else:
                print("Belum ada laporan untuk kegiatan ini")
            print(f"{'='*60}")
            
            input("\nTekan Enter untuk kembali...")
        else:
            print("Pilihan tidak valid!")
            input("\nTekan Enter untuk kembali...")
    
    except ValueError:
        print("Input tidak valid!")
        input("\nTekan Enter untuk kembali...")

def lihat_detail_jadwal_fase(username, fase, lahan_id):
    clear_screen()
    
    # Ambil nama fase dari konfigurasi
    if fase <= 8:
        query_nama = "SELECT nama_fase FROM konfigurasi_fase WHERE fase = %s"
        fase_info = execute_query_one(query_nama, (fase,))
        nama_fase_str = fase_info['nama_fase'] if fase_info else "Manual"
        print(f"\n{'='*60}")
        print(f" DETAIL JADWAL - FASE {fase} - {nama_fase_str}")
        print(f"{'='*60}")
    else:
        print(f"\n{'='*60}")
        print(f" DETAIL JADWAL - FASE {fase} - FASE TAMBAHAN")
        print(f"{'='*60}")
    
    # Query yang lebih simple dan debug-friendly
    query = """
        SELECT j.jadwal_id, j.nama_fase, j.fase, j.tanggal, j.waktu, j.waktu_mulai, 
               j.waktu_selesai, j.durasi, j.durasi_aktual, j.status, j.laporan,
               j.lahan_id, l.alamat as alamat_lahan, l.luas, l.kondisi, 
               l.pemilik_username
        FROM jadwal_irigasi j
        JOIN lahan l ON j.lahan_id = l.lahan_id
        WHERE j.petugas_username = %s AND j.fase = %s AND j.lahan_id = %s
        ORDER BY j.tanggal
    """
    
    print(f"\n[DEBUG] Mencari jadwal untuk:")
    print(f"  - Petugas: {username}")
    print(f"  - Fase: {fase}")
    print(f"  - Lahan: {lahan_id}")
    
    jadwal_list = execute_query(query, (username, fase, lahan_id), fetch=True)
    
    if not jadwal_list:
        print("\n❌ Tidak ada jadwal untuk fase ini!")
        print("\n[DEBUG] Coba cek dengan query manual:")
        print(f"  SELECT * FROM jadwal_irigasi WHERE petugas_username='{username}' AND fase={fase} AND lahan_id='{lahan_id}'")
        input("\nTekan Enter untuk kembali...")
        return
    
    # Ambil nama petani
    query_petani = "SELECT nama FROM petani WHERE username = %s"
    
    for jadwal in jadwal_list:
        petani = execute_query_one(query_petani, (jadwal['pemilik_username'],))
        nama_petani = petani['nama'] if petani else jadwal['pemilik_username']
        
        print(f"\n{'='*60}")
        print(f"ID Jadwal         : {jadwal['jadwal_id']}")
        print(f"Petani            : {nama_petani}")
        print(f"Fase Irigasi      : Fase {jadwal['fase']} - {jadwal['nama_fase']}")
        print(f"Informasi Lahan   : {jadwal['alamat_lahan']}")
        print(f"Luas Lahan        : {jadwal['luas']} m2")
        print(f"Kondisi Lahan     : {jadwal['kondisi'].capitalize()}")
        print(f"Tanggal Dijadwalkan: {jadwal['tanggal'].strftime('%d-%m-%Y')}")
        print(f"Waktu Dijadwalkan : {jadwal['waktu'].strftime('%H:%M')} WIB")
        print(f"Waktu Dimulai     : {jadwal['waktu_mulai']} WIB")
        
        if jadwal['waktu_selesai']:
            print(f"Waktu Selesai     : {jadwal['waktu_selesai']} WIB")
        else:
            print(f"Waktu Selesai     : Belum selesai")
        
        print(f"Durasi Target     : {jadwal['durasi']:.1f} jam")
        
        if jadwal['durasi_aktual']:
            print(f"Durasi Aktual     : {jadwal['durasi_aktual']:.1f} jam")
        
        print(f"Status Irigasi    : {jadwal['status'].upper()}")
        
        if jadwal['laporan']:
            print(f"\n--- LAPORAN IRIGASI ---")
            print(jadwal['laporan'])
        else:
            print(f"\nLaporan Irigasi   : Belum ada laporan")
        
        print("="*60)
    
    print(f"\nTotal: {len(jadwal_list)} jadwal ditemukan")
    input("\nTekan Enter untuk kembali...")

def lihat_riwayat_petugas(username):
    clear_screen()
    print("\n" + "="*60)
    print(" "*17 + "RIWAYAT LAPORAN & KEGIATAN")
    print("="*60)
    
    query_lahan = """
        SELECT DISTINCT l.lahan_id, l.alamat, l.pemilik_username, p.nama as nama_petani
        FROM lahan l
        JOIN petani p ON l.pemilik_username = p.username
        WHERE l.petugas_username = %s OR EXISTS (
            SELECT 1 FROM jadwal_irigasi j 
            WHERE j.lahan_id = l.lahan_id AND j.petugas_username = %s
        )
        ORDER BY l.lahan_id
    """
    lahan_list = execute_query(query_lahan, (username, username), fetch=True)
    
    if not lahan_list:
        print("\nAnda belum ditugaskan ke lahan manapun!")
        input("\nTekan Enter untuk kembali...")
        return
    
    print("\n--- PILIH LAHAN ---")
    print("0. Semua Lahan")
    for i, lahan in enumerate(lahan_list, 1):
        query_count = """
            SELECT COUNT(*) as jumlah 
            FROM jadwal_irigasi 
            WHERE lahan_id = %s AND petugas_username = %s
        """
        result = execute_query_one(query_count, (lahan['lahan_id'], username))
        jumlah_riwayat = result['jumlah'] if result else 0
        
        print(f"{i}. {lahan['lahan_id']} - {lahan['alamat']}")
        print(f"   Petani: {lahan['nama_petani']} | Jumlah Riwayat: {jumlah_riwayat}")
    
    try:
        pilih_lahan = int(input("\nPilih nomor lahan: "))
        
        if pilih_lahan == 0:
            query_riwayat = """
                SELECT j.*, l.alamat as alamat_lahan
                FROM jadwal_irigasi j
                JOIN lahan l ON j.lahan_id = l.lahan_id
                WHERE j.petugas_username = %s
                ORDER BY j.tanggal DESC
            """
            riwayat = execute_query(query_riwayat, (username,), fetch=True)
        elif pilih_lahan > 0 and pilih_lahan <= len(lahan_list):
            lahan_id_terpilih = lahan_list[pilih_lahan - 1]['lahan_id']
            query_riwayat = """
                SELECT j.*, l.alamat as alamat_lahan
                FROM jadwal_irigasi j
                JOIN lahan l ON j.lahan_id = l.lahan_id
                WHERE j.petugas_username = %s AND j.lahan_id = %s
                ORDER BY j.tanggal DESC
            """
            riwayat = execute_query(query_riwayat, (username, lahan_id_terpilih), fetch=True)
        else:
            print("Pilihan tidak valid!")
            input("\nTekan Enter untuk kembali...")
            return
        
        if not riwayat:
            print("\nBelum ada riwayat kegiatan!")
            input("\nTekan Enter untuk kembali...")
            return
        
        clear_screen()
        print("\n" + "="*60)
        print(" "*20 + "DAFTAR RIWAYAT")
        print("="*60)
        
        for i, jadwal in enumerate(riwayat, 1):
            print(f"{i}. {jadwal['jadwal_id']} - {jadwal['nama_fase']}")
            print(f"   Lahan: {jadwal['alamat_lahan']} - {jadwal['tanggal'].strftime('%d-%m-%Y')} - {jadwal['status']}")
        
        pilih = input("\nPilih nomor untuk melihat detail (0 untuk kembali): ")
        
        if pilih == '0':
            return
        
        idx = int(pilih) - 1
        if 0 <= idx < len(riwayat):
            jadwal = riwayat[idx]
            
            query_detail = """
                SELECT j.*, l.alamat as alamat_lahan, l.luas, l.kondisi, 
                       p.nama as nama_petani
                FROM jadwal_irigasi j
                JOIN lahan l ON j.lahan_id = l.lahan_id
                JOIN petani p ON l.pemilik_username = p.username
                WHERE j.jadwal_id = %s
            """
            jadwal_detail = execute_query_one(query_detail, (jadwal['jadwal_id'],))
            
            clear_screen()
            print(f"\n{'='*60}")
            print(f" DETAIL RIWAYAT - {jadwal_detail['jadwal_id']}")
            print(f"{'='*60}")
            print(f"Petani            : {jadwal_detail['nama_petani']}")
            print(f"Lahan             : {jadwal_detail['lahan_id']} - {jadwal_detail['alamat_lahan']}")
            print(f"Luas              : {jadwal_detail['luas']} m2")
            print(f"Kondisi Lahan     : {jadwal_detail['kondisi'].capitalize()}")
            
            if jadwal_detail['fase'] <= 8:
                print(f"Kegiatan          : Fase {jadwal_detail['fase']} - {jadwal_detail['nama_fase']}")
            else:
                print(f"Kegiatan          : Fase {jadwal_detail['fase']} - {jadwal_detail['nama_fase']} (Fase Tambahan)")
            
            print(f"Tanggal           : {jadwal_detail['tanggal'].strftime('%d-%m-%Y')}")
            print(f"Waktu Dijadwalkan : {jadwal_detail['waktu'].strftime('%H:%M')} WIB")
            print(f"Durasi Target     : {jadwal_detail['durasi']:.1f} jam")
            
            if jadwal_detail['waktu_mulai']:
                print(f"Waktu Mulai Aktual: {jadwal_detail['waktu_mulai']} WIB")
            if jadwal_detail['waktu_selesai']:
                print(f"Waktu Selesai Aktual: {jadwal_detail['waktu_selesai']} WIB")
            if jadwal_detail['durasi_aktual']:
                print(f"Durasi Aktual     : {jadwal_detail['durasi_aktual']:.1f} jam")
            
            print(f"Status            : {jadwal_detail['status'].upper()}")
            
            print(f"\n{'='*60}")
            print("LAPORAN:")
            print(f"{'='*60}")
            if jadwal_detail['laporan']:
                print(jadwal_detail['laporan'])
            else:
                print("Belum ada laporan untuk kegiatan ini")
            print(f"{'='*60}")
            
            input("\nTekan Enter untuk kembali...")
        else:
            print("Pilihan tidak valid!")
            input("\nTekan Enter untuk kembali...")
    
    except ValueError:
        print("Input tidak valid!")
        input("\nTekan Enter untuk kembali...")

# FUNGSI ADMIN
def login_admin():
    clear_screen()
    print("\n" + "="*60)
    print(" "*23 + "LOGIN ADMIN")
    print("="*60)
    
    username = input("Username: ")
    password = input("Password: ")
    
    query = "SELECT * FROM admin WHERE username = %s AND password = %s"
    admin = execute_query_one(query, (username, password))
    
    if admin:
        print("\n" + "="*60)
        print(f"Login berhasil! Selamat datang {admin['nama']}")
        print("="*60)
        input("\nTekan Enter untuk melanjutkan...")
        return username
    
    print("\nLogin gagal! Username atau password salah.")
    input("\nTekan Enter untuk kembali...")
    return None

def menu_admin(username):
    while True:
        clear_screen()
        
        query = "SELECT * FROM admin WHERE username = %s"
        admin = execute_query_one(query, (username,))
        
        print(f"\n{'='*60}")
        print(f" MENU ADMIN - {admin['nama']}")
        print(f"{'='*60}")
        print("1. Dashboard Monitoring Irigasi")
        print("2. Kelola Data Petani")
        print("3. Kelola Data Petugas Irigasi")
        print("4. Kelola Fase Tanam")
        print("5. Atur Jadwal Irigasi")
        print("6. Lihat Semua Jadwal Irigasi")
        print("7. Lihat Laporan Irigasi")
        print("8. Logout")
        print("="*60)
        
        pilihan = input("Pilih menu (1-8): ")
        
        if pilihan == '1':
            dashboard_monitoring()
        elif pilihan == '2':
            kelola_data_petani()
        elif pilihan == '3':
            kelola_data_petugas_irigasi()
        elif pilihan == '4':
            kelola_fase_tanam()
        elif pilihan == '5':
            atur_jadwal_irigasi_admin()
        elif pilihan == '6':
            lihat_semua_jadwal()
        elif pilihan == '7':
            lihat_laporan_irigasi_admin()
        elif pilihan == '8':
            print(f"\n{admin['nama']} berhasil logout!")
            input("\nTekan Enter untuk kembali...")
            break

def dashboard_monitoring():
    clear_screen()
    print("\n" + "="*60)
    print(" "*15 + "DASHBOARD MONITORING IRIGASI")
    print("="*60)
    
    query_stats = """
        SELECT 
            (SELECT COUNT(*) FROM petani) as total_petani,
            (SELECT COUNT(*) FROM petugas_irigasi) as total_petugas,
            (SELECT COUNT(*) FROM lahan) as total_lahan,
            (SELECT COUNT(*) FROM jadwal_irigasi) as total_jadwal,
            (SELECT COALESCE(SUM(luas), 0) FROM lahan) as total_luas
    """
    stats = execute_query_one(query_stats)
    
    print(f"\n--- STATISTIK UMUM ---")
    print(f"Total Petani  : {stats['total_petani']}")
    print(f"Total Petugas : {stats['total_petugas']}")
    print(f"Total Lahan   : {stats['total_lahan']}")
    print(f"Total Jadwal  : {stats['total_jadwal']}")
    print(f"Total Luas Lahan: {stats['total_luas']:.2f} m2")
    
    query_kondisi = """
        SELECT kondisi, COUNT(*) as jumlah
        FROM lahan
        GROUP BY kondisi
    """
    kondisi_list = execute_query(query_kondisi, fetch=True)
    
    if kondisi_list:
        print(f"\n--- KONDISI LAHAN ---")
        for kondisi in kondisi_list:
            print(f"{kondisi['kondisi'].capitalize():<15}: {kondisi['jumlah']} lahan")
    
    query_status = """
        SELECT status, COUNT(*) as jumlah
        FROM jadwal_irigasi
        GROUP BY status
    """
    status_list = execute_query(query_status, fetch=True)
    
    if status_list:
        print(f"\n--- STATUS JADWAL IRIGASI ---")
        for status in status_list:
            print(f"{status['status'].capitalize():<20}: {status['jumlah']} jadwal")
    
    hari_ini = datetime.now().date()
    query_hari_ini = """
        SELECT j.jadwal_id, j.nama_fase, l.alamat, p.nama as nama_petugas, j.status
        FROM jadwal_irigasi j
        JOIN lahan l ON j.lahan_id = l.lahan_id
        JOIN petugas_irigasi p ON j.petugas_username = p.username
        WHERE j.tanggal = %s
        ORDER BY j.waktu
    """
    jadwal_hari_ini = execute_query(query_hari_ini, (hari_ini,), fetch=True)
    
    if jadwal_hari_ini:
        print(f"\n--- JADWAL HARI INI ({hari_ini.strftime('%d-%m-%Y')}) ---")
        for jadwal in jadwal_hari_ini:
            print(f"{jadwal['jadwal_id']} | {jadwal['nama_fase']:<15} | {jadwal['alamat']:<20} | {jadwal['nama_petugas']:<15} | {jadwal['status']}")
    
    input("\nTekan Enter untuk kembali...")

def kelola_data_petani():
    while True:
        clear_screen()
        print("\n" + "="*60)
        print(" "*20 + "KELOLA DATA PETANI")
        print("="*60)
        print("1. Lihat Semua Petani")
        print("2. Lihat Detail Petani")
        print("3. Hapus Petani")
        print("4. Kembali")
        print("="*60)
        
        pilihan = input("Pilih menu (1-4): ")
        
        if pilihan == '1':
            lihat_semua_petani()
        elif pilihan == '2':
            lihat_detail_petani()
        elif pilihan == '3':
            hapus_petani()
        elif pilihan == '4':
            break

def lihat_semua_petani():
    clear_screen()
    print("\n" + "="*60)
    print(" "*22 + "DAFTAR PETANI")
    print("="*60)
    
    query = """
        SELECT p.username, p.nama, COUNT(DISTINCT l.lahan_id) as jumlah_lahan
        FROM petani p
        LEFT JOIN lahan l ON p.username = l.pemilik_username
        GROUP BY p.username, p.nama
        ORDER BY p.username
    """
    petani_list = execute_query(query, fetch=True)
    
    if not petani_list:
        print("\nBelum ada data petani!")
        input("\nTekan Enter untuk kembali...")
        return
    
    print(f"\n{'No':<5} {'Username':<15} {'Nama':<25} {'Jumlah Lahan':<15}")
    print("="*60)
    for i, petani in enumerate(petani_list, 1):
        print(f"{i:<5} {petani['username']:<15} {petani['nama']:<25} {petani['jumlah_lahan']:<15}")
    
    input("\nTekan Enter untuk kembali...")

def lihat_detail_petani():
    clear_screen()
    print("\n" + "="*60)
    print(" "*22 + "DETAIL PETANI")
    print("="*60)
    
    query_check = "SELECT COUNT(*) as jumlah FROM petani"
    result = execute_query_one(query_check)
    if result['jumlah'] == 0:
        print("\nBelum ada data petani!")
        input("\nTekan Enter untuk kembali...")
        return
    
    username = input("\nMasukkan username petani: ")
    
    query = "SELECT * FROM view_petani_statistik WHERE username = %s"
    petani = execute_query_one(query, (username,))
    
    if not petani:
        print("Petani tidak ditemukan!")
        input("\nTekan Enter untuk kembali...")
        return
    
    print(f"\n{'='*60}")
    print(f"Username : {petani['username']}")
    print(f"Nama     : {petani['nama']}")
    print(f"Telepon  : {petani['telepon']}")
    print(f"Alamat   : {petani['alamat']}")
    print(f"Email    : {petani['email']}")
    
    print(f"\n--- LAHAN ({petani['jumlah_lahan']}) ---")
    query_lahan = "SELECT lahan_id, alamat, luas, kondisi FROM lahan WHERE pemilik_username = %s"
    lahan_list = execute_query(query_lahan, (username,), fetch=True)
    for lahan in lahan_list:
        print(f"  {lahan['lahan_id']}: {lahan['alamat']} - {lahan['luas']} m2 - {lahan['kondisi']}")
    
    print(f"\n--- PETUGAS ({petani['jumlah_petugas']}) ---")
    query_petugas = "SELECT username, nama FROM petugas_irigasi WHERE petani_username = %s"
    petugas_list = execute_query(query_petugas, (username,), fetch=True)
    for petugas in petugas_list:
        print(f"  {petugas['username']}: {petugas['nama']}")
    
    input("\nTekan Enter untuk kembali...")

def hapus_petani():
    clear_screen()
    print("\n" + "="*60)
    print(" "*23 + "HAPUS PETANI")
    print("="*60)
    
    query_check = "SELECT COUNT(*) as jumlah FROM petani"
    result = execute_query_one(query_check)
    if result['jumlah'] == 0:
        print("\nBelum ada data petani!")
        input("\nTekan Enter untuk kembali...")
        return
    
    username = input("\nMasukkan username petani yang akan dihapus: ")
    
    query = "SELECT * FROM view_petani_statistik WHERE username = %s"
    petani = execute_query_one(query, (username,))
    
    if not petani:
        print("Petani tidak ditemukan!")
        input("\nTekan Enter untuk kembali...")
        return
    
    print(f"\nPetani: {petani['nama']}")
    print(f"Jumlah lahan: {petani['jumlah_lahan']}")
    print(f"Jumlah petugas: {petani['jumlah_petugas']}")
    
    konfirmasi = input("\nApakah Anda yakin ingin menghapus? (ya/tidak): ")
    
    if konfirmasi.lower() == 'ya':
        query_delete = "DELETE FROM petani WHERE username = %s"
        if execute_query(query_delete, (username,)):
            print("\n" + "="*60)
            print(f"Petani {username} berhasil dihapus!")
            print("="*60)
        else:
            print("\nGagal menghapus petani!")
    else:
        print("\nPenghapusan dibatalkan.")
    
    input("\nTekan Enter untuk kembali...")

def kelola_data_petugas_irigasi():
    while True:
        clear_screen()
        print("\n" + "="*60)
        print(" "*15 + "KELOLA DATA PETUGAS IRIGASI")
        print("="*60)
        print("1. Lihat Semua Petugas Irigasi")
        print("2. Lihat Detail Petugas")
        print("3. Hapus Petugas")
        print("4. Kembali")
        print("="*60)
        
        pilihan = input("Pilih menu (1-4): ")
        
        if pilihan == '1':
            lihat_semua_petugas()
        elif pilihan == '2':
            lihat_detail_petugas()
        elif pilihan == '3':
            hapus_petugas()
        elif pilihan == '4':
            break

def lihat_semua_petugas():
    clear_screen()
    print("\n" + "="*60)
    print(" "*18 + "DAFTAR PETUGAS IRIGASI")
    print("="*60)
    
    query = """
        SELECT pt.username, pt.nama, p.nama as nama_petani
        FROM petugas_irigasi pt
        JOIN petani p ON pt.petani_username = p.username
        ORDER BY pt.username
    """
    petugas_list = execute_query(query, fetch=True)
    
    if not petugas_list:
        print("\nBelum ada data petugas!")
        input("\nTekan Enter untuk kembali...")
        return
    
    print(f"\n{'No':<5} {'Username':<15} {'Nama':<25} {'Petani':<20}")
    print("="*65)
    for i, petugas in enumerate(petugas_list, 1):
        print(f"{i:<5} {petugas['username']:<15} {petugas['nama']:<25} {petugas['nama_petani']:<20}")
    
    input("\nTekan Enter untuk kembali...")

def lihat_detail_petugas():
    clear_screen()
    print("\n" + "="*60)
    print(" "*22 + "DETAIL PETUGAS")
    print("="*60)
    
    query_check = "SELECT COUNT(*) as jumlah FROM petugas_irigasi"
    result = execute_query_one(query_check)
    if result['jumlah'] == 0:
        print("\nBelum ada data petugas!")
        input("\nTekan Enter untuk kembali...")
        return
    
    username = input("\nMasukkan username petugas: ")
    
    query = "SELECT * FROM view_petugas_statistik WHERE username = %s"
    petugas = execute_query_one(query, (username,))
    
    if not petugas:
        print("Petugas tidak ditemukan!")
        input("\nTekan Enter untuk kembali...")
        return
    
    print(f"\n{'='*60}")
    print(f"Username : {petugas['username']}")
    print(f"Nama     : {petugas['nama']}")
    print(f"Telepon  : {petugas['telepon']}")
    print(f"Alamat   : {petugas['alamat']}")
    print(f"Email    : {petugas['email']}")
    print(f"Petani   : {petugas['nama_petani']}")
    print(f"\nJumlah Jadwal: {petugas['total_jadwal']}")
    
    input("\nTekan Enter untuk kembali...")

def hapus_petugas():
    clear_screen()
    print("\n" + "="*60)
    print(" "*23 + "HAPUS PETUGAS")
    print("="*60)
    
    query_check = "SELECT COUNT(*) as jumlah FROM petugas_irigasi"
    result = execute_query_one(query_check)
    if result['jumlah'] == 0:
        print("\nBelum ada data petugas!")
        input("\nTekan Enter untuk kembali...")
        return
    
    username = input("\nMasukkan username petugas yang akan dihapus: ")
    
    query = "SELECT * FROM view_petugas_statistik WHERE username = %s"
    petugas = execute_query_one(query, (username,))
    
    if not petugas:
        print("Petugas tidak ditemukan!")
        input("\nTekan Enter untuk kembali...")
        return
    
    print(f"\nPetugas: {petugas['nama']}")
    print(f"Jumlah jadwal aktif: {petugas['total_jadwal']}")
    
    if petugas['total_jadwal'] > 0:
        print("\nPeringatan: Petugas ini memiliki jadwal aktif!")
    
    konfirmasi = input("\nApakah Anda yakin ingin menghapus? (ya/tidak): ")
    
    if konfirmasi.lower() == 'ya':
        query_delete = "DELETE FROM petugas_irigasi WHERE username = %s"
        if execute_query(query_delete, (username,)):
            print("\n" + "="*60)
            print(f"Petugas {username} berhasil dihapus!")
            print("Catatan: Jadwal yang ada tidak dihapus, tapi perlu ditugaskan ulang.")
            print("="*60)
        else:
            print("\nGagal menghapus petugas!")
    else:
        print("\nPenghapusan dibatalkan.")
    
    input("\nTekan Enter untuk kembali...")

def kelola_fase_tanam():
    while True:
        clear_screen()
        print("\n" + "="*60)
        print(" "*20 + "KELOLA FASE TANAM")
        print("="*60)
        print("1. Lihat Konfigurasi Fase Tanam")
        print("2. Ubah Durasi Fase")
        print("3. Ubah Nama Fase")
        print("4. Kembali")
        print("="*60)
        
        pilihan = input("Pilih menu (1-4): ")
        
        if pilihan == '1':
            lihat_konfigurasi_fase()
        elif pilihan == '2':
            ubah_durasi_fase()
        elif pilihan == '3':
            ubah_nama_fase()
        elif pilihan == '4':
            break

def lihat_konfigurasi_fase():
    clear_screen()
    print("\n" + "="*60)
    print(" "*17 + "KONFIGURASI 8 FASE TANAM")
    print("="*60)
    
    query = "SELECT fase, nama_fase, durasi_jam FROM konfigurasi_fase ORDER BY fase"
    fase_list = execute_query(query, fetch=True)
    
    print(f"\n{'Fase':<8} {'Nama Fase':<20} {'Durasi (jam/1000m2)':<25}")
    print("="*53)
    for fase in fase_list:
        print(f"Fase {fase['fase']:<3} {fase['nama_fase']:<20} {fase['durasi_jam']:<25}")
    
    print("\n--- PENYESUAIAN KONDISI LAHAN ---")
    print("Kondisi Panas : +1 jam per fase")
    print("Kondisi Hujan : Fase 1: -1 jam, Fase 2-8: -0.5 jam")
    print("Kondisi Cerah : Sesuai durasi standar")
    
    input("\nTekan Enter untuk kembali...")

def ubah_durasi_fase():
    clear_screen()
    print("\n" + "="*60)
    print(" "*22 + "UBAH DURASI FASE")
    print("="*60)
    
    try:
        fase = int(input("\nMasukkan nomor fase (1-8): "))
        if fase < 1 or fase > 8:
            print("Nomor fase tidak valid!")
            input("\nTekan Enter untuk kembali...")
            return
        
        query = "SELECT nama_fase, durasi_jam FROM konfigurasi_fase WHERE fase = %s"
        fase_info = execute_query_one(query, (fase,))
        
        if not fase_info:
            print("Fase tidak ditemukan!")
            input("\nTekan Enter untuk kembali...")
            return
        
        print(f"\nFase {fase}: {fase_info['nama_fase']}")
        print(f"Durasi saat ini: {fase_info['durasi_jam']} jam/1000m2")
        
        durasi_baru = float(input("Masukkan durasi baru (jam): "))
        if durasi_baru <= 0:
            print("Durasi harus lebih dari 0!")
            input("\nTekan Enter untuk kembali...")
            return
        
        query_update = "UPDATE konfigurasi_fase SET durasi_jam = %s WHERE fase = %s"
        execute_query(query_update, (durasi_baru, fase))
        
        print("\n" + "="*60)
        print(f"Durasi fase {fase} berhasil diubah menjadi {durasi_baru} jam!")
        print("="*60)
        input("\nTekan Enter untuk kembali...")
    except:
        print("Input tidak valid!")
        input("\nTekan Enter untuk kembali...")

def ubah_nama_fase():
    clear_screen()
    print("\n" + "="*60)
    print(" "*22 + "UBAH NAMA FASE")
    print("="*60)
    
    try:
        fase = int(input("\nMasukkan nomor fase (1-8): "))
        if fase < 1 or fase > 8:
            print("Nomor fase tidak valid!")
            input("\nTekan Enter untuk kembali...")
            return
        
        query = "SELECT nama_fase FROM konfigurasi_fase WHERE fase = %s"
        fase_info = execute_query_one(query, (fase,))
        
        if not fase_info:
            print("Fase tidak ditemukan!")
            input("\nTekan Enter untuk kembali...")
            return
        
        print(f"\nFase {fase}")
        print(f"Nama saat ini: {fase_info['nama_fase']}")
        
        nama_baru = input("Masukkan nama baru: ")
        if not nama_baru.strip():
            print("Nama tidak boleh kosong!")
            input("\nTekan Enter untuk kembali...")
            return
        
        query_update = "UPDATE konfigurasi_fase SET nama_fase = %s WHERE fase = %s"
        execute_query(query_update, (nama_baru, fase))
        
        print("\n" + "="*60)
        print(f"Nama fase {fase} berhasil diubah menjadi '{nama_baru}'!")
        print("="*60)
        input("\nTekan Enter untuk kembali...")
    except:
        print("Input tidak valid!")
        input("\nTekan Enter untuk kembali...")

def atur_jadwal_irigasi_admin():
    while True:
        clear_screen()
        print("\n" + "="*60)
        print(" "*20 + "ATUR JADWAL IRIGASI")
        print("="*60)
        print("1. Buat Jadwal Baru")
        print("2. Ubah Jadwal")
        print("3. Hapus Jadwal")
        print("4. Tugaskan Ulang Petugas")
        print("5. Kembali")
        print("="*60)
        
        pilihan = input("Pilih menu (1-5): ")
        
        if pilihan == '1':
            buat_jadwal_admin()
        elif pilihan == '2':
            ubah_jadwal_admin()
        elif pilihan == '3':
            hapus_jadwal_admin()
        elif pilihan == '4':
            tugaskan_ulang_petugas()
        elif pilihan == '5':
            break

def buat_jadwal_admin():
    clear_screen()
    print("\n" + "="*60)
    print(" "*22 + "BUAT JADWAL BARU")
    print("="*60)
    
    query_check = "SELECT COUNT(*) as jumlah FROM lahan"
    result = execute_query_one(query_check)
    if result['jumlah'] == 0:
        print("\nBelum ada data lahan!")
        input("\nTekan Enter untuk kembali...")
        return
    
    query_lahan = """
        SELECT l.lahan_id, l.alamat, p.nama as nama_petani
        FROM lahan l
        JOIN petani p ON l.pemilik_username = p.username
        ORDER BY l.lahan_id
    """
    lahan_list = execute_query(query_lahan, fetch=True)
    
    print("\nDaftar Lahan:")
    for i, lahan in enumerate(lahan_list, 1):
        print(f"{i}. {lahan['lahan_id']} - {lahan['alamat']} - Petani: {lahan['nama_petani']}")
    
    try:
        pilih = int(input("\nPilih nomor lahan: ")) - 1
        if pilih < 0 or pilih >= len(lahan_list):
            print("Pilihan tidak valid!")
            input("\nTekan Enter untuk kembali...")
            return
        
        lahan_id = lahan_list[pilih]['lahan_id']
        
        query_petugas_check = "SELECT COUNT(*) as jumlah FROM petugas_irigasi"
        result = execute_query_one(query_petugas_check)
        if result['jumlah'] == 0:
            print("Belum ada petugas irigasi!")
            input("\nTekan Enter untuk kembali...")
            return
        
        query_petugas = "SELECT username, nama FROM petugas_irigasi ORDER BY nama"
        petugas_list = execute_query(query_petugas, fetch=True)
        
        print("\nDaftar Petugas:")
        for i, petugas in enumerate(petugas_list, 1):
            print(f"{i}. {petugas['nama']}")
        
        pilih_petugas = int(input("Pilih nomor petugas: ")) - 1
        if pilih_petugas < 0 or pilih_petugas >= len(petugas_list):
            print("Pilihan tidak valid!")
            input("\nTekan Enter untuk kembali...")
            return
        
        petugas_username = petugas_list[pilih_petugas]['username']
        
        nama_kegiatan = input("\nNama kegiatan: ")
        tanggal_str = input("Tanggal (DD-MM-YYYY): ")
        waktu_str = input("Waktu mulai (HH:MM): ")
        durasi = float(input("Durasi (jam): "))
        
        tanggal = datetime.strptime(tanggal_str, "%d-%m-%Y")
        waktu = datetime.strptime(waktu_str, "%H:%M").time()
        
        query_max_fase = """
            SELECT MAX(fase) as max_fase
            FROM jadwal_irigasi
            WHERE lahan_id = %s AND fase >= 9
        """
        result = execute_query_one(query_max_fase, (lahan_id,))
        fase_manual = result['max_fase'] + 1 if result and result['max_fase'] else 9
        
        jadwal_id = get_next_id('J', 'jadwal_irigasi', 'jadwal_id')
        
        query_insert = """
            INSERT INTO jadwal_irigasi 
            (jadwal_id, lahan_id, fase, nama_fase, tanggal, waktu, durasi, 
             petugas_username, status, waktu_mulai)
            VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
        """
        if execute_query(query_insert, (
            jadwal_id, lahan_id, fase_manual, nama_kegiatan,
            tanggal.date(), waktu, durasi,
            petugas_username, 'dijadwalkan', waktu.strftime('%H:%M')
        )):
            print("\n" + "="*60)
            print(f"Jadwal {jadwal_id} berhasil dibuat!")
            print("="*60)
        
        input("\nTekan Enter untuk kembali...")
    except Exception as e:
        print(f"Error: {e}")
        input("\nTekan Enter untuk kembali...")

def ubah_jadwal_admin():
    clear_screen()
    print("\n" + "="*60)
    print(" "*23 + "UBAH JADWAL")
    print("="*60)
    
    jadwal_id = input("\nMasukkan ID Jadwal: ")
    
    query = """
        SELECT j.*, l.alamat
        FROM jadwal_irigasi j
        JOIN lahan l ON j.lahan_id = l.lahan_id
        WHERE j.jadwal_id = %s
    """
    jadwal = execute_query_one(query, (jadwal_id,))
    
    if not jadwal:
        print("Jadwal tidak ditemukan!")
        input("\nTekan Enter untuk kembali...")
        return
    
    print(f"\nJadwal: {jadwal_id}")
    print(f"Kegiatan: {jadwal['nama_fase']}")
    print(f"Lahan: {jadwal['alamat']}")
    print(f"Tanggal: {jadwal['tanggal'].strftime('%d-%m-%Y')}")
    print(f"Waktu: {jadwal['waktu_mulai']}")
    
    print("\nApa yang ingin diubah?")
    print("1. Tanggal")
    print("2. Waktu Mulai")
    print("3. Durasi")
    print("4. Petugas")
    print("5. Status")
    print("6. Kembali")
    
    pilihan = input("Pilih (1-6): ")
    
    try:
        if pilihan == '1':
            tanggal_str = input("Tanggal baru (DD-MM-YYYY): ")
            tanggal = datetime.strptime(tanggal_str, "%d-%m-%Y")
            query_update = "UPDATE jadwal_irigasi SET tanggal = %s WHERE jadwal_id = %s"
            execute_query(query_update, (tanggal.date(), jadwal_id))
            print("\n" + "="*60)
            print("Tanggal berhasil diubah!")
            print("="*60)
        elif pilihan == '2':
            waktu_str = input("Waktu baru (HH:MM): ")
            waktu = datetime.strptime(waktu_str, "%H:%M").time()
            query_update = "UPDATE jadwal_irigasi SET waktu = %s, waktu_mulai = %s WHERE jadwal_id = %s"
            execute_query(query_update, (waktu, waktu.strftime('%H:%M'), jadwal_id))
            print("\n" + "="*60)
            print("Waktu berhasil diubah!")
            print("="*60)
        elif pilihan == '3':
            durasi = float(input("Durasi baru (jam): "))
            query_update = "UPDATE jadwal_irigasi SET durasi = %s WHERE jadwal_id = %s"
            execute_query(query_update, (durasi, jadwal_id))
            print("\n" + "="*60)
            print("Durasi berhasil diubah!")
            print("="*60)
        elif pilihan == '4':
            query_petugas = "SELECT username, nama FROM petugas_irigasi ORDER BY nama"
            petugas_list = execute_query(query_petugas, fetch=True)
            
            if not petugas_list:
                print("Belum ada petugas!")
                input("\nTekan Enter untuk kembali...")
                return
            
            print("\nDaftar Petugas:")
            for i, petugas in enumerate(petugas_list, 1):
                print(f"{i}. {petugas['nama']}")
            
            pilih_petugas = int(input("Pilih nomor petugas: ")) - 1
            if 0 <= pilih_petugas < len(petugas_list):
                petugas_username = petugas_list[pilih_petugas]['username']
                query_update = "UPDATE jadwal_irigasi SET petugas_username = %s WHERE jadwal_id = %s"
                execute_query(query_update, (petugas_username, jadwal_id))
                print("\n" + "="*60)
                print("Petugas berhasil diubah!")
                print("="*60)
        elif pilihan == '5':
            print("\n1. Dijadwalkan")
            print("2. Sedang Berjalan")
            print("3. Selesai")
            print("4. Dibatalkan")
            status_pilihan = input("Pilih status: ")
            status_map = {'1': 'dijadwalkan', '2': 'sedang berjalan', '3': 'selesai', '4': 'dibatalkan'}
            if status_pilihan in status_map:
                status = status_map[status_pilihan]
                query_update = "UPDATE jadwal_irigasi SET status = %s WHERE jadwal_id = %s"
                execute_query(query_update, (status, jadwal_id))
                print("\n" + "="*60)
                print("Status berhasil diubah!")
                print("="*60)
        elif pilihan == '6':
            return
        
        input("\nTekan Enter untuk kembali...")
    except Exception as e:
        print(f"Error: {e}")
        input("\nTekan Enter untuk kembali...")

def hapus_jadwal_admin():
    clear_screen()
    print("\n" + "="*60)
    print(" "*23 + "HAPUS JADWAL")
    print("="*60)
    
    jadwal_id = input("\nMasukkan ID Jadwal: ")
    
    query = """
        SELECT j.*, l.alamat
        FROM jadwal_irigasi j
        JOIN lahan l ON j.lahan_id = l.lahan_id
        WHERE j.jadwal_id = %s
    """
    jadwal = execute_query_one(query, (jadwal_id,))
    
    if not jadwal:
        print("Jadwal tidak ditemukan!")
        input("\nTekan Enter untuk kembali...")
        return
    
    print(f"\nJadwal: {jadwal_id}")
    print(f"Kegiatan: {jadwal['nama_fase']}")
    print(f"Lahan: {jadwal['alamat']}")
    print(f"Status: {jadwal['status']}")
    
    konfirmasi = input("\nYakin ingin menghapus? (ya/tidak): ")
    
    if konfirmasi.lower() == 'ya':
        query_delete = "DELETE FROM jadwal_irigasi WHERE jadwal_id = %s"
        if execute_query(query_delete, (jadwal_id,)):
            print("\n" + "="*60)
            print(f"Jadwal {jadwal_id} berhasil dihapus!")
            print("="*60)
        else:
            print("\nGagal menghapus jadwal!")
    else:
        print("\nPenghapusan dibatalkan.")
    
    input("\nTekan Enter untuk kembali...")

def tugaskan_ulang_petugas():
    clear_screen()
    print("\n" + "="*60)
    print(" "*20 + "TUGASKAN ULANG PETUGAS")
    print("="*60)
    
    jadwal_id = input("\nMasukkan ID Jadwal: ")
    
    query = "SELECT * FROM jadwal_irigasi WHERE jadwal_id = %s"
    jadwal = execute_query_one(query, (jadwal_id,))
    
    if not jadwal:
        print("Jadwal tidak ditemukan!")
        input("\nTekan Enter untuk kembali...")
        return
    
    query_petugas_check = "SELECT COUNT(*) as jumlah FROM petugas_irigasi"
    result = execute_query_one(query_petugas_check)
    if result['jumlah'] == 0:
        print("Belum ada petugas!")
        input("\nTekan Enter untuk kembali...")
        return
    
    print(f"\nJadwal: {jadwal_id} - {jadwal['nama_fase']}")
    
    query_petugas_lama = "SELECT nama FROM petugas_irigasi WHERE username = %s"
    petugas_lama = execute_query_one(query_petugas_lama, (jadwal['petugas_username'],))
    if petugas_lama:
        print(f"Petugas saat ini: {petugas_lama['nama']}")
    
    query_petugas = "SELECT username, nama FROM petugas_irigasi ORDER BY nama"
    petugas_list = execute_query(query_petugas, fetch=True)
    
    print("\nDaftar Petugas:")
    for i, petugas in enumerate(petugas_list, 1):
        print(f"{i}. {petugas['nama']}")
    
    try:
        pilih = int(input("\nPilih nomor petugas baru: ")) - 1
        if 0 <= pilih < len(petugas_list):
            petugas_username = petugas_list[pilih]['username']
            query_update = "UPDATE jadwal_irigasi SET petugas_username = %s WHERE jadwal_id = %s"
            execute_query(query_update, (petugas_username, jadwal_id))
            print("\n" + "="*60)
            print(f"Petugas berhasil ditugaskan ke {petugas_list[pilih]['nama']}!")
            print("="*60)
        else:
            print("Pilihan tidak valid!")
        
        input("\nTekan Enter untuk kembali...")
    except:
        print("Input tidak valid!")
        input("\nTekan Enter untuk kembali...")

def lihat_semua_jadwal():
    clear_screen()
    print("\n" + "="*60)
    print(" "*20 + "SEMUA JADWAL IRIGASI")
    print("="*60)
    
    query_check = "SELECT COUNT(*) as jumlah FROM jadwal_irigasi"
    result = execute_query_one(query_check)
    if result['jumlah'] == 0:
        print("\nBelum ada jadwal!")
        input("\nTekan Enter untuk kembali...")
        return
    
    print("\nUrutkan berdasarkan:")
    print("1. Tanggal")
    print("2. Status")
    print("3. Lahan")
    print("4. Petugas")
    urutan = input("Pilih (1-4, Enter untuk default): ")
    
    order_by = "j.tanggal"
    if urutan == '2':
        order_by = "j.status"
    elif urutan == '3':
        order_by = "j.lahan_id"
    elif urutan == '4':
        order_by = "j.petugas_username"
    
    query = f"""
        SELECT j.jadwal_id, j.nama_fase, j.tanggal, j.status
        FROM jadwal_irigasi j
        ORDER BY {order_by}
    """
    jadwal_list = execute_query(query, fetch=True)
    
    clear_screen()
    print("\n" + "="*60)
    print(" "*20 + "DAFTAR JADWAL")
    print("="*60)
    
    print(f"\n{'ID':<8} {'Kegiatan':<20} {'Tanggal':<12} {'Status':<15}")
    print("="*55)
    for jadwal in jadwal_list:
        kegiatan = jadwal['nama_fase'][:20]
        tanggal = jadwal['tanggal'].strftime('%d-%m-%Y')
        status = jadwal['status'][:15]
        print(f"{jadwal['jadwal_id']:<8} {kegiatan:<20} {tanggal:<12} {status:<15}")
    
    print("\n" + "="*55)
    lihat_detail = input("\nLihat detail jadwal? Masukkan ID (Enter untuk kembali): ")
    
    if lihat_detail:
        query_detail = """
            SELECT j.*, l.alamat as alamat_lahan, l.luas, l.kondisi,
                   p.nama as nama_petani, pt.nama as nama_petugas
            FROM jadwal_irigasi j
            JOIN lahan l ON j.lahan_id = l.lahan_id
            JOIN petani p ON l.pemilik_username = p.username
            LEFT JOIN petugas_irigasi pt ON j.petugas_username = pt.username
            WHERE j.jadwal_id = %s
        """
        jadwal = execute_query_one(query_detail, (lihat_detail,))
        
        if jadwal:
            clear_screen()
            print(f"\n{'='*60}")
            print(f" DETAIL JADWAL {lihat_detail}")
            print(f"{'='*60}")
            
            print(f"Petani         : {jadwal['nama_petani']}")
            print(f"Lahan          : {jadwal['lahan_id']} - {jadwal['alamat_lahan']}")
            print(f"Luas Lahan     : {jadwal['luas']} m2")
            print(f"Kondisi Lahan  : {jadwal['kondisi'].capitalize()}")
            
            if jadwal['fase'] <= 8:
                print(f"Kegiatan       : Fase {jadwal['fase']} - {jadwal['nama_fase']}")
            else:
                print(f"Kegiatan       : Fase {jadwal['fase']} - {jadwal['nama_fase']} (Fase Tambahan)")
            
            print(f"Tanggal        : {jadwal['tanggal'].strftime('%d-%m-%Y')}")
            print(f"Waktu Mulai    : {jadwal['waktu_mulai']} WIB")
            
            if jadwal['waktu_selesai']:
                print(f"Waktu Selesai  : {jadwal['waktu_selesai']} WIB")
            
            print(f"Durasi Target  : {jadwal['durasi']:.1f} jam")
            
            if jadwal['durasi_aktual']:
                print(f"Durasi Aktual  : {jadwal['durasi_aktual']:.1f} jam")
            
            if jadwal['nama_petugas']:
                print(f"Petugas        : {jadwal['nama_petugas']}")
            
            print(f"Status         : {jadwal['status'].upper()}")
            
            if jadwal['laporan']:
                print(f"\n--- LAPORAN ---")
                print(jadwal['laporan'])
            
            input("\nTekan Enter untuk kembali...")

def lihat_laporan_irigasi_admin():
    clear_screen()
    print("\n" + "="*60)
    print(" "*22 + "LAPORAN IRIGASI")
    print("="*60)
    
    query_check = "SELECT COUNT(*) as jumlah FROM jadwal_irigasi WHERE status IN ('selesai', 'dibatalkan') OR laporan IS NOT NULL"
    result = execute_query_one(query_check)
    
    if result['jumlah'] == 0:
        print("\nBelum ada laporan!")
        input("\nTekan Enter untuk kembali...")
        return
    
    print("\nFilter berdasarkan:")
    print("1. Semua Laporan")
    print("2. Berdasarkan Petani")
    print("3. Berdasarkan Petugas")
    print("4. Berdasarkan Status")
    filter_pilihan = input("Pilih filter (1-4): ")
    
    base_query = """
        SELECT j.jadwal_id, j.nama_fase, j.tanggal, j.status
        FROM jadwal_irigasi j
        WHERE (j.status IN ('selesai', 'dibatalkan') OR j.laporan IS NOT NULL)
    """
    params = []
    
    if filter_pilihan == '2':
        query_petani = "SELECT username, nama FROM petani ORDER BY nama"
        petani_list = execute_query(query_petani, fetch=True)
        
        if not petani_list:
            print("Belum ada petani!")
            input("\nTekan Enter untuk kembali...")
            return
        
        print("\nDaftar Petani:")
        for i, petani in enumerate(petani_list, 1):
            print(f"{i}. {petani['nama']}")
        
        try:
            pilih = int(input("Pilih nomor petani: ")) - 1
            if 0 <= pilih < len(petani_list):
                username_petani = petani_list[pilih]['username']
                base_query += " AND j.lahan_id IN (SELECT lahan_id FROM lahan WHERE pemilik_username = %s)"
                params.append(username_petani)
        except:
            print("Pilihan tidak valid!")
            input("\nTekan Enter untuk kembali...")
            return
    
    elif filter_pilihan == '3':
        query_petugas = "SELECT username, nama FROM petugas_irigasi ORDER BY nama"
        petugas_list = execute_query(query_petugas, fetch=True)
        
        if not petugas_list:
            print("Belum ada petugas!")
            input("\nTekan Enter untuk kembali...")
            return
        
        print("\nDaftar Petugas:")
        for i, petugas in enumerate(petugas_list, 1):
            print(f"{i}. {petugas['nama']}")
        
        try:
            pilih = int(input("Pilih nomor petugas: ")) - 1
            if 0 <= pilih < len(petugas_list):
                username_petugas = petugas_list[pilih]['username']
                base_query += " AND j.petugas_username = %s"
                params.append(username_petugas)
        except:
            print("Pilihan tidak valid!")
            input("\nTekan Enter untuk kembali...")
            return
    
    elif filter_pilihan == '4':
        print("\n1. Selesai")
        print("2. Dibatalkan")
        status_pilihan = input("Pilih status: ")
        status_map = {'1': 'selesai', '2': 'dibatalkan'}
        if status_pilihan in status_map:
            status = status_map[status_pilihan]
            base_query += " AND j.status = %s"
            params.append(status)
    
    base_query += " ORDER BY j.tanggal DESC"
    jadwal_filtered = execute_query(base_query, tuple(params), fetch=True) if params else execute_query(base_query, fetch=True)
    
    if not jadwal_filtered:
        print("\nTidak ada laporan yang sesuai filter!")
        input("\nTekan Enter untuk kembali...")
        return
    
    clear_screen()
    print(f"\n{'='*60}")
    print(" "*22 + "DAFTAR LAPORAN")
    print(f"{'='*60}")
    
    print(f"\n{'ID':<8} {'Kegiatan':<20} {'Tanggal':<12} {'Status':<15}")
    print("="*55)
    for jadwal in jadwal_filtered:
        kegiatan = jadwal['nama_fase'][:20]
        tanggal = jadwal['tanggal'].strftime('%d-%m-%Y')
        status = jadwal['status'][:15]
        print(f"{jadwal['jadwal_id']:<8} {kegiatan:<20} {tanggal:<12} {status:<15}")
    
    print("\n" + "="*55)
    lihat_detail = input("\nLihat detail laporan? Masukkan ID (Enter untuk kembali): ")
    
    if lihat_detail:
        query_detail = """
            SELECT j.*, l.alamat as alamat_lahan, l.luas, l.kondisi,
                   p.nama as nama_petani, pt.nama as nama_petugas
            FROM jadwal_irigasi j
            JOIN lahan l ON j.lahan_id = l.lahan_id
            JOIN petani p ON l.pemilik_username = p.username
            LEFT JOIN petugas_irigasi pt ON j.petugas_username = pt.username
            WHERE j.jadwal_id = %s
        """
        jadwal = execute_query_one(query_detail, (lihat_detail,))
        
        if jadwal:
            clear_screen()
            print(f"\n{'='*60}")
            print(f" LAPORAN IRIGASI - {lihat_detail}")
            print(f"{'='*60}")
            
            print(f"Petani         : {jadwal['nama_petani']}")
            print(f"Lahan          : {jadwal['lahan_id']} - {jadwal['alamat_lahan']}")
            print(f"Luas           : {jadwal['luas']} m2")
            print(f"Kegiatan       : {jadwal['nama_fase']}")
            print(f"Tanggal        : {jadwal['tanggal'].strftime('%d-%m-%Y')}")
            
            if jadwal['nama_petugas']:
                print(f"Petugas        : {jadwal['nama_petugas']}")
            
            print(f"Status         : {jadwal['status'].upper()}")
            print(f"Durasi Target  : {jadwal['durasi']:.1f} jam")
            
            if jadwal['waktu_mulai']:
                print(f"Waktu Mulai    : {jadwal['waktu_mulai']} WIB")
            if jadwal['waktu_selesai']:
                print(f"Waktu Selesai  : {jadwal['waktu_selesai']} WIB")
            
            if jadwal['durasi_aktual']:
                print(f"Durasi Aktual  : {jadwal['durasi_aktual']:.1f} jam")
                selisih = jadwal['durasi_aktual'] - jadwal['durasi']
                if selisih > 0:
                    print(f"Selisih        : +{selisih:.1f} jam (lebih lama)")
                elif selisih < 0:
                    print(f"Selisih        : {selisih:.1f} jam (lebih cepat)")
                else:
                    print(f"Selisih        : Tepat waktu")
            
            print(f"\n{'='*60}")
            print("LAPORAN LENGKAP:")
            print(f"{'='*60}")
            if jadwal['laporan']:
                print(jadwal['laporan'])
            else:
                print("Belum ada laporan untuk kegiatan ini")
            print(f"{'='*60}")
            
            input("\nTekan Enter untuk kembali...")

# Program Utama
def main():
    while True:
        clear_screen()
        tampilkan_header()
        pilihan = menu_utama()
        
        if pilihan == '1':
            while True:
                clear_screen()
                tampilkan_header()
                pilihan_auth = menu_auth_petani()
                
                if pilihan_auth == '1':
                    username = login_petani()
                    if username:
                        menu_petani(username)
                    break
                elif pilihan_auth == '2':
                    username = registrasi_petani()
                    if username:
                        menu_petani(username)
                    break
                elif pilihan_auth == '3':
                    break
        
        elif pilihan == '2':
            username = login_petugas()
            if username:
                menu_petugas(username)
        
        elif pilihan == '3':
            username = login_admin()
            if username:
                menu_admin(username)

if __name__ == "__main__":
    main()