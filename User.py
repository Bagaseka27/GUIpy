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
    
    # Fixed: Added missing methods that were called in form_hapus_data_user.py
    @staticmethod
    def cari_user(username):
        """Method untuk mencari user berdasarkan username"""
        sql = "SELECT nama, username, password, level FROM user WHERE username = %s"
        mycursor = mydb.cursor()
        mycursor.execute(sql, (username,))
        row = mycursor.fetchone()
        if row:
            return {
                'nama': row[0],
                'username': row[1],
                'password': row[2],
                'level': row[3]
            }
        return None
    
    @staticmethod
    def hapus_user(username):
        """Method untuk menghapus user berdasarkan username"""
        try:
            sql = "DELETE FROM user WHERE username = %s"
            mycursor = mydb.cursor()
            mycursor.execute(sql, (username,))
            mydb.commit()
            return mycursor.rowcount > 0
        except Exception as e:
            print(f"Error menghapus user: {e}")
            return False
    
    @staticmethod
    def get_all_data():
        """Method untuk mengambil semua data user"""
        sql = "SELECT nama, username, level FROM user"
        mycursor = mydb.cursor()
        mycursor.execute(sql)
        return mycursor.fetchall()
    
    @staticmethod
    def search_data(keyword):
        """Method untuk mencari user berdasarkan keyword"""
        sql = "SELECT nama, username, level FROM user WHERE nama LIKE %s OR username LIKE %s"
        val = (f"%{keyword}%", f"%{keyword}%")
        mycursor = mydb.cursor()
        mycursor.execute(sql, val)
        return mycursor.fetchall()