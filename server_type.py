from base_asset import ServerAsset
from security_mixin import SecurityMixin, LoggingMixin

# INHERITANCE: WebServer mewarisi dari ServerAsset, SecurityMixin, dan LoggingMixin
class WebServer(ServerAsset, SecurityMixin, LoggingMixin):
    def __init__(self, nama, ip, domain, kapasitas_user):
        super().__init__(nama, ip)
        self.domain = domain
        self.kapasitas = kapasitas_user

# POLIMORFISME: implementasi cek_keamanan khusus untuk webserver
    def cek_keamanan(self):
        print(f"Menganalisa lalu lintas domain: {self.domain} (max: {self.kapasitas} user)")
        self.jalankan_firewall()
        self.catat_log(f"Web Server {self.nama} dalam kondisi AMAN.")

class DatabaseServer(ServerAsset, SecurityMixin, LoggingMixin):
    def __init__(self, nama, ip, db_engine, storage_gb):
        super().__init__(nama, ip)
        self.db_engine = db_engine
        self.storage = storage_gb

# POLIMORFISME: implementasi cek_keamanan khusus untuk database server
    def cek_keamanan(self):
        print(f"Scanning database {self.db_engine} - kapasitas: {self.storage} GB")
        self.enkripsi_koneksi()
        self.catat_log(f"Database {self.nama} berhasil di-audit.")