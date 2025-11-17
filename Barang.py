import mysql.connector

mydb = mysql.connector.connect(
    host="localhost",
    user="root",
    password="",
    database="my_oop_database"
)

class Barang:
    def __init__(self, nama, stok, harga, kategori, id_=None):
        self.id = id_
        self.nama = nama
        self.stok = stok
        self.harga = harga
        self.kategori = kategori
        self.db = mydb
        self.cursor = self.db.cursor(buffered=True)

    def insert_data(self):
        sql = "INSERT INTO barang2 (id, nama, stok, harga, kategori) VALUES (%s, %s, %s, %s, %s)"
        vals = (self.id, self.nama, self.stok, self.harga, self.kategori)
        self.cursor.execute(sql, vals)
        self.db.commit()
        self.id = self.cursor.lastrowid
        print(f"Barang '{self.nama}' berhasil ditambahkan.")

    def update_data(self):
        sql = "UPDATE barang2 SET nama=%s, stok=%s, harga=%s, kategori=%s WHERE id=%s"
        vals = (self.nama, self.stok, self.harga, self.kategori, self.id)
        self.cursor.execute(sql, vals)
        self.db.commit()
        print(f"Barang '{self.nama}' berhasil diperbarui.")

    @staticmethod
    def delete_data(id):  # Fixed: Added @staticmethod decorator
        sql = "DELETE FROM barang2 WHERE id=%s"
        mycursor = mydb.cursor()
        mycursor.execute(sql, (id,))
        mydb.commit()
        print(f"Barang dengan id {id} berhasil dihapus.")
        
    def select_data(self):
        sql = "SELECT id, nama, stok, harga, kategori FROM barang2"
        self.cursor.execute(sql)
        print("\nData Barang:")
        for row in self.cursor.fetchall():
            print(f"ID: {row[0]}, Nama: {row[1]}, Stok: {row[2]}, Harga: {row[3]}, Kategori: {row[4]}")
        
    @staticmethod
    def select_data_by_id(id):  # Fixed: Added @staticmethod decorator
        sql = "SELECT id, nama, stok, harga, kategori FROM barang2 WHERE id=%s"
        val = (id,)  # Fixed: Added comma to make it a tuple
        mycursor = mydb.cursor()
        mycursor.execute(sql, val)
        myresult = mycursor.fetchone()
        return myresult
    
    @staticmethod
    def get_all_data():  # New method for displaying all data
        sql = "SELECT id, nama, stok, harga, kategori FROM barang2"
        mycursor = mydb.cursor()
        mycursor.execute(sql)
        return mycursor.fetchall()
    
    @staticmethod
    def search_data(keyword):  # New method for search functionality
        sql = "SELECT id, nama, stok, harga, kategori FROM barang2 WHERE nama LIKE %s OR id LIKE %s"
        val = (f"%{keyword}%", f"%{keyword}%")
        mycursor = mydb.cursor()
        mycursor.execute(sql, val)
        return mycursor.fetchall()