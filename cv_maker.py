import tkinter as tk
from tkinter import messagebox
import mysql.connector

# Fungsi koneksi ke database XAMPP
def connect_db():
    return mysql.connector.connect(
        host="localhost",
        user="root",        # default XAMPP
        password="",        # kosongkan jika belum diatur
        database="cv_db"
    )

# Fungsi simpan ke database
def simpan_cv():
    nama = entry_nama.get()
    email = entry_email.get()
    alamat = entry_alamat.get("1.0", tk.END).strip()

    if not nama or not email or not alamat:
        messagebox.showwarning("Peringatan", "Semua field harus diisi!")
        return

    try:
        conn = connect_db()
        cursor = conn.cursor()
        query = "INSERT INTO cv (nama, email, alamat) VALUES (%s, %s, %s)"
        cursor.execute(query, (nama, email, alamat))
        conn.commit()
        messagebox.showinfo("Berhasil", f"CV untuk {nama} tersimpan ke database!")
        conn.close()
    except Exception as e:
        messagebox.showerror("Error", f"Gagal menyimpan: {e}")

# GUI
root = tk.Tk()
root.title("CV Maker - XAMPP")
root.geometry("400x400")

tk.Label(root, text="Nama:").pack(pady=5)
entry_nama = tk.Entry(root, width=30)
entry_nama.pack(pady=5)

tk.Label(root, text="Email:").pack(pady=5)
entry_email = tk.Entry(root, width=30)
entry_email.pack(pady=5)

tk.Label(root, text="Alamat:").pack(pady=5)
entry_alamat = tk.Text(root, width=30, height=5)
entry_alamat.pack(pady=5)

tk.Button(root, text="Simpan ke Database", command=simpan_cv).pack(pady=20)

root.mainloop()