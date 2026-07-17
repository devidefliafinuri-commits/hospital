import mysql.connector

class Pasien:
    def __init__(self):
        self.db = mysql.connector.connect(
            host="localhost",
            user="root",
            password="",
            database="rumahsakit"
        )
        self.cursor = self.db.cursor()

    def tambah_pasien(self):
        id_pasien = input("ID Pasien     : ")
        nama = input("Nama Pasien   : ")
        jk = input("Jenis Kelamin : ")
        id_dokter = input("ID Dokter     : ")
        id_obat = input("ID Obat       : ")

        sql = """
        INSERT INTO pasien
        (id_pasien, nama_pasien, jenis_kelamin, id_dokter, id_obat)
        VALUES (%s, %s, %s, %s, %s)
        """
        val = (id_pasien, nama, jk, id_dokter, id_obat)
        self.cursor.execute(sql, val)
        self.db.commit()
        print("✅ Data pasien berhasil ditambahkan\n")

    def tampilkan_pasien(self):
        sql = """
        SELECT p.id_pasien, p.nama_pasien, p.jenis_kelamin,
               d.nama_dokter, o.nama_obat
        FROM pasien p
        JOIN dokter d ON p.id_dokter = d.id_dokter
        JOIN obat o ON p.id_obat = o.id_obat
        """
        self.cursor.execute(sql)
        data = self.cursor.fetchall()

        print("\n=== DATA PASIEN ===")
        for row in data:
            print(f"""
ID Pasien     : {row[0]}
Nama Pasien   : {row[1]}
Jenis Kelamin : {row[2]}
Dokter        : {row[3]}
Obat          : {row[4]}
---------------------------
""")

def menu():
    pasien = Pasien()
    while True:
        print("""
=== MENU PASIEN ===
1. Tambah Pasien
2. Tampilkan Pasien
3. Keluar
""")
