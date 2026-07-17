import mysql.connector

class Obat:
    def __init__(self):
        self.db = mysql.connector.connect(
            host="localhost",
            user="root",
            password="",           # sesuaikan
            database="rumahsakit"  # sesuaikan
        )
        self.cursor = self.db.cursor()

    def tambah_obat(self):
        id_obat = input("ID Obat   : ")
        nama = input("Nama Obat : ")
        stok = int(input("Stok      : "))
        harga = int(input("Harga     : "))

        sql = """
        INSERT INTO obat (id_obat, nama_obat, stok, harga)
        VALUES (%s, %s, %s, %s)
        """
        val = (id_obat, nama, stok, harga)
        self.cursor.execute(sql, val)
        self.db.commit()
        print("✅ Data obat berhasil ditambahkan\n")

    def tampilkan_obat(self):
        self.cursor.execute("SELECT * FROM obat")
        data = self.cursor.fetchall()

        print("\n=== DATA OBAT ===")
        for row in data:
            print(f"""
ID Obat   : {row[0]}
Nama Obat : {row[1]}
Stok      : {row[2]}
Harga     : Rp {row[3]}
---------------------------
""")

def menu():
    obat = Obat()
    while True:
        print("""
=== MENU OBAT ===
1. Tambah Obat
2. Tampilkan Obat
3. Keluar
""")
        pilihan = input("Pilih menu (1-3): ")

        if pilihan == "1":
            obat.tambah_obat()
        elif pilihan == "2":
            obat.tampilkan_obat()
        elif pilihan == "3":
            print("Terima kasih 👋")
            break
        else:
            print("❌ Pilihan tidak valid")

if __name__ == "__main__":
    menu()
