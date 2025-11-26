# Import library untuk koneksi ke MySQL
import mysql.connector

# Kelas untuk mengelola koneksi dan operasi database
class CVModel:
    def __init__(self):
        # Membuat koneksi ke database MySQL (XAMPP)
        # host: localhost (server lokal)
        # user: root (default XAMPP)
        # password: kosong (jika belum diatur)
        # database: cv_db (nama database yang sudah dibuat)
        self.conn = mysql.connector.connect(
            host="localhost",
            user="root",
            password="",        # ganti jika sudah diatur password
            database="cv_db"
        )
        # Cursor digunakan untuk menjalankan query SQL
        self.cursor = self.conn.cursor()

    # Fungsi untuk menyimpan data CV (Create)
    def save_cv(self, nama, email, alamat, pendidikan, pengalaman):
        # Query SQL untuk insert data ke tabel cv
        query = "INSERT INTO cv (nama, email, alamat, pendidikan, pengalaman) VALUES (%s, %s, %s, %s, %s)"
        # Eksekusi query dengan data yang diberikan
        self.cursor.execute(query, (nama, email, alamat, pendidikan, pengalaman))
        # Commit perubahan ke database
        self.conn.commit()

    # Fungsi untuk membaca semua data CV (Read)
    def get_all_cv(self):
        # Query SQL untuk select semua data dari tabel cv
        query = "SELECT * FROM cv"
        # Eksekusi query
        self.cursor.execute(query)
        # Ambil semua hasil
        return self.cursor.fetchall()

    # Fungsi untuk mengupdate data CV (Update)
    def update_cv(self, cv_id, nama, email, alamat, pendidikan, pengalaman):
        # Query SQL untuk update data berdasarkan ID
        query = "UPDATE cv SET nama=%s, email=%s, alamat=%s, pendidikan=%s, pengalaman=%s WHERE id=%s"
        # Eksekusi query dengan data yang diberikan
        self.cursor.execute(query, (nama, email, alamat, pendidikan, pengalaman, cv_id))
        # Commit perubahan
        self.conn.commit()

    # Fungsi untuk menghapus data CV (Delete)
    def delete_cv(self, cv_id):
        # Query SQL untuk delete data berdasarkan ID
        query = "DELETE FROM cv WHERE id=%s"
        # Eksekusi query
        self.cursor.execute(query, (cv_id,))
        # Commit perubahan
        self.conn.commit()

    # Fungsi untuk menutup koneksi database
    def close(self):
        self.conn.close()