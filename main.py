from server_type import WebServer, DatabaseServer

class VaultManager:
    def __init__(self, admin_name): # Ditambah parameter nama admin
        self.admin = admin_name
        self.__list_server = [] # Enkapsulasi list aset

    def tambah_server(self, server):
        self.__list_server.append(server)
        print(f"Aset {server.nama} berhasil didaftarkan oleh Admin: {self.admin}.")

    # --- FITUR TAMBAHAN: HAPUS ---
    def hapus_server(self, nama_target):
        for s in self.__list_server:
            if s.nama == nama_target:
                self.__list_server.remove(s)
                print(f"PEMBERITAHUAN: Aset {nama_target} telah dihapus!")
                return
        print(f"Aset {nama_target} tidak ditemukan.")

    def lihat_semua_aset(self):
        print(f"\n=== DAFTAR INVENTARIS - ADMIN: {self.admin} ===")
        if not self.__list_server:
            print("Vault kosong.")
        else:
            for s in self.__list_server:
                s.tampilkan_info()
                s.cek_keamanan()
                print("-" * 40)

if __name__ == "__main__":
    # 1. Instansiasi Objek 
    manager = VaultManager("kelompok2")
    srv_web = WebServer("Web-Core-UIN", "192.168.10.1", "uinsuska.ac.id", 5000)
    srv_db = DatabaseServer("DB-Student-Data", "10.0.0.5", "PostgreSQL", 1024)

    # 2. Menjalankan Fitur
    manager.tambah_server(srv_web)
    manager.tambah_server(srv_db)
    
    srv_web.update_status("Running")
    manager.lihat_semua_aset()

    # --- DEMO FITUR HAPUS ---
    print("\n[MENGUJI FITUR PENGHAPUSAN]")
    manager.hapus_server("DB-Student-Data")
    manager.lihat_semua_aset()

    # 3. DEMO ENKAPSULASI (Tetap seperti awal)
    print("\n[UJI ENKAPSULASI]")
    try:
        print(f"Mencoba akses IP langsung: {srv_web.__ip_address}")
    except AttributeError:
        print("HASIL: Akses Ditolak!! Atribut bersifat PRIVATE dan terlindungi.")