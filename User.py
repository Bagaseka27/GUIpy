import mysql.connector

# --- Bagian Koneksi Database ---
try:
    mydb = mysql.connector.connect(
        host="localhost",
        user="root",
        password="",
        database="my_oop_database"
    )
except mysql.connector.Error as e:
    print("Koneksi DB gagal:", e)

    raise 

class User:
    def __init__(self):
        self.db = mydb
        self.cursor = self.db.cursor(buffered=True) 

    def login(self, username, password):
        sql = "SELECT level FROM user WHERE username = %s AND password = %s"
        self.cursor.execute(sql, (username, password))
        row = self.cursor.fetchone()
        return row[0] if row else None

    def get_data_by_username(self, username):

        sql = "SELECT id, nama, password, level FROM user WHERE username = %s"
        self.cursor.execute(sql, (username,))
        row = self.cursor.fetchone()
        return row 

    def select_data(self):
        sql = "SELECT nama, username, level FROM user"
        self.cursor.execute(sql)
        return self.cursor.fetchall() 

    def insert_data(self, nama, username, password, level):
        sql = "INSERT INTO user (nama, username, password, level) VALUES (%s, %s, %s, %s)"
        self.cursor.execute(sql, (nama, username, password, level))
        self.db.commit()
        print(self.cursor.rowcount, "User berhasil ditambah")

    def update_data(self, nama, password, level, username):
        sql = "UPDATE user SET nama = %s, password = %s, level = %s WHERE username = %s"
        self.cursor.execute(sql, (nama, password, level, username))
        self.db.commit()
        print(self.cursor.rowcount, "User berhasil diupdate")

    def delete_data(self, username):
        sql = "DELETE FROM user WHERE username = %s"
        self.cursor.execute(sql, (username,))
        self.db.commit()
        print(self.cursor.rowcount, "User berhasil dihapus")
    def tampilkan_data(self):
        sql = "SELECT * FROM user"
        self.cursor.execute(sql)
        return self.cursor.fetchall()

