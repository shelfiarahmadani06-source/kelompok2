import datetime

class SecurityMixin:
    def jalankan_firewall(self):
        print(f"[SECURITY] {datetime.datetime.now()} - Firewall aktif. Memblokir akses ilegal.")

    def enkripsi_koneksi(self):
        print(f"[SECURITY] jalur datadienkripsi menggunakan protokol SSL/TLS")

class LoggingMixin:
    def catat_log(self, pesan):
        waktu = datetime.datetime.now().strftime("%Y-%M-%D %H:%M:%S")
        print(f"[AUDIT LOG] [{waktu}] : {pesan}")