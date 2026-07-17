import mysql.connector
from datetime import datetime

class User:
    def __init__(self):
        self.db = mysql.connector.connect(
            host="localhost",
            user="root",
            password="",
            database="rumahsakit"
        )
        self.cursor = self.db.cursor()

    def tambah_user(self):
        username = input("Username : ")
        password = input("Password : ")
        role = input("Role (admin/kasir/dokter): ")

        created_at = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        sql = """
        INSERT INTO user (username, password, role, created_at)
        VALUES (%s, %s, %s, %s)
        """
        val = (username, password, role, created_at)
        self.cursor.execute(sql, val)
        self.db.commit()
        print("✅ User berhasil ditambahkan\n")

    def tampilkan_user(self):
        self.cursor.execute("SELECT * FROM user")
        data = self.cursor.fetchall()

        print("\n=== DATA USER ===")
        for row in data:
            print(f"""
ID         : {row[0]}
Username   : {row[1]}
Password   : {row[2]}
Role       : {row[3]}
Created At : {row[4]}
---------------------------
""")

def menu():
    user = User()
    while True:
        print("""
=== MENU USER ===
1. Tambah User
2. Tampilkan User
3. Keluar
""")
        pilihan = input("Pilih menu (1-3): ")

        if pilihan == "1":
            user.tambah_user()
        elif pilihan == "2":
            user.tampilkan_user()
        elif pilihan == "3":
            print("Terima kasih 👋")
            break
        else:
            print("❌ Pilihan tidak valid")

if __name__ == "__main__":
    menu()
