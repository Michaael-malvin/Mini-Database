database = []
id_counter = 1

def create_data():
    global id_counter
    nama = input("Nama siswa   : ")
    kelas = input("Kelas        : ")
    umur = input("Umur         : ")

    data = {
        "id": id_counter,
        "nama": nama,
        "kelas": kelas,
        "umur": umur
    }

    database.append(data)
    id_counter += 1
    print("✅ Data berhasil ditambahkan\n")

def read_data():
    if not database:
        print("📭 Database kosong\n")
        return

    print("\n📋 Daftar Siswa")
    for data in database:
        print(f"ID: {data['id']} | Nama: {data['nama']} | Kelas: {data['kelas']} | Umur: {data['umur']}")
    print()

def update_data():
    id_edit = int(input("Masukkan ID yang ingin diubah: "))
    for data in database:
        if data["id"] == id_edit:
            data["nama"] = input("Nama baru  : ")
            data["kelas"] = input("Kelas baru : ")
            data["umur"] = input("Umur baru  : ")
            print("✏️ Data berhasil diupdate\n")
            return
    print("❌ ID tidak ditemukan\n")

def delete_data():
    id_hapus = int(input("Masukkan ID yang ingin dihapus: "))
    for data in database:
        if data["id"] == id_hapus:
            database.remove(data)
            print("🗑️ Data berhasil dihapus\n")
            return
    print("❌ ID tidak ditemukan\n")

def menu():
    while True:
        print("=== MINI DATABASE SISWA ===")
        print("1. Tambah Data")
        print("2. Lihat Data")
        print("3. Update Data")
        print("4. Hapus Data")
        print("5. Keluar")

        pilihan = input("Pilih menu (1-5): ")

        if pilihan == "1":
            create_data()
        elif pilihan == "2":
            read_data()
        elif pilihan == "3":
            update_data()
        elif pilihan == "4":
            delete_data()
        elif pilihan == "5":
            print("👋 Keluar dari program")
            break
        else:
            print("⚠️ Pilihan tidak valid\n")

menu()
