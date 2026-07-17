import mysql.connector

class RawatInap:
    def __init__(self):
        self.db = mysql.connector.connect(
            host="localhost",
            user="root",
            password="",
            database="rumahsakit"
        )
        self.cursor = self.db.cursor()

    def tambah_rawat_inap(self):
        id_rawat = input("ID Rawat Inap : ")
        id_pasien = input("ID Pasien    : ")
        id_dokter = input("ID Dokter    : ")
        id_kamar = input("ID Kamar     : ")

        sql = """
        INSERT INTO rawat_inap
        (id_rawat, id_pasien, id_dokter, id_kamar)
        VALUES (%s, %s, %s, %s)
        """
        val = (id_rawat, id_pasien, id_dokter, id_kamar)
        self.cursor.execute(sql, val)
        self.db.commit()
        print("✅ Data rawat inap berhasil ditambahkan\n")

    def tampilkan_rawat_inap(self):
        sql = """
        SELECT r.id_rawat,
               p.nama_pasien,
               d.nama_dokter,
               k.nama_kamar,
               k.tarif
        FROM rawat_inap r
        JOIN pasien p ON r.id_pasien = p.id_pasien
        JOIN dokter d ON r.id_dokter = d.id_dokter
        JOIN kamar k ON r.id_kamar = k.id_kamar
        """
        self.cursor.execute(sql)
        data = self.cursor.fetchall()

        print("\n=== DATA RAWAT INAP ===")
        for row in data:
            print(f"""
ID Rawat   : {row[0]}
Pasien     : {row[1]}
Dokter     : {row[2]}
Kamar      : {row[3]}
Tarif      : Rp {row[4]}
---------------------------
""")

def menu():
    rawat = RawatInap()
    while True:
        print("""
=== MENU RAWAT INAP ===
1. Tambah Rawat Inap
2. Tampilkan Rawat Inap
3. Keluar
""")
        pilihan = input("Pilih menu (1-3): ")

        if pilihan == "1":
            rawat.tambah_rawat_inap()
        elif pilihan == "2":
            rawat.tampilkan_rawat_inap()
        elif pilihan == "3":
            print("Terima kasih 👋")
            break
        else:
            print("❌ Pilihan tidak valid")

if __name__ == "__main__":
    menu()
