from abc import ABC, abstractmethod

class ServerAsset(ABC):
    def __init__(self, nama, ip):
        self.nama = nama
        self.__ip_address = ip
        self.__status = "siaga"
        self.__log_history = [] # menyimpan riwayat internal aset    

    def get_ip(self):
        return self.__ip_address
    
    def update_status(self, status_baru):
        self.__status = status_baru
        print(f"[SISTEM] Status {self.nama} Status diperbarui ke {status_baru}")

    def tampilkan_info(self):
        print(f"\n--- LAPORAN ASET: {self.nama} ---")
        print(f"ID lokasi: {id(self)}")
        print(f"Detail Aset: {self.nama}")
        print(f"IP Address: {self.__ip_address}")
        print(f"Status: {self.__status}")

    @abstractmethod
    def cek_keamanan(self):
        """Setiap anak kelas wajib mendefinisikan standar keamananya sendiri"""
        pass