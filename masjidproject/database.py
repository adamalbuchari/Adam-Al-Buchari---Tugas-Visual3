import mysql.connector
from mysql.connector import Error

def connect_db():
    try:
        connection = mysql.connector.connect(
            host="localhost",
            user="root",
            password="",      # isi password MySQL kamu (kalau ada)
            database="masjid"
        )
        if connection.is_connected():
            return connection
    except Error as e:
        print("Gagal konek ke database:", e)
        return None
