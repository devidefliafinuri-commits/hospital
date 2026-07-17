import mysql.connector

class Dokter:
    def __init__(self):
        self.db = mysql.connector.connect(
            host="localhost",
            user="root",
            password="",          # ganti sesuai MySQL kamu
            database="rumahsakit" # ganti sesuai database
        )
        self.cursor = self.db.cursor()

    def tambah_dokter(self):
        id_dokter = input("ID Dokter   : ")
        nama = input("Nama Dokter : ")
        spesialis = input("Spesialis  : ")
        no_telp = input("No Telp    : ")
        alamat = input("Alamat     : ")

        sql = """
        INSERT INTO dokter (id_dokter, nama_dokter, spesialis, no_telp, alamat)
        VALUES (%s, %s, %s, %s, %s)
        """
        val = (id_dokter, nama, spesialis, no_telp, alamat)
        self.cursor.execute(sql, val)
        self.db.commit()
        print("✅ Data dokter berhasil ditambahkan\n")

    def tampilkan_dokter(self):
        self.cursor.execute("SELECT * FROM dokter")
        data = self.cursor.fetchall()

        print("\n=== DATA DOKTER ===")
        for row in data:
            print(f"""
ID Dokter   : {row[0]}
Nama Dokter : {row[1]}
Spesialis   : {row[2]}
No Telp    : {row[3]}
Alamat     : {row[4]}
---------------------------
""")

def menu():
    dokter = Dokter()
    while True:
        print("""
=== MENU DOKTER ===
1. Tambah Dokter
2. Tampilkan Dokter
3. Keluar
""")
        pilihan = input("Pilih menu (1-3): ")

        if pilihan == "1":
            dokter.tambah_dokter()
        elif pilihan == "2":
            dokter.tampilkan_dokter()
        elif pilihan == "3":
            print("Terima kasih 👋")
            break
        else:
            print("❌ Pilihan tidak valid")

if __name__ == "__main__":
    menu()
