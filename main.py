# Import library tkinter untuk membuat GUI
import tkinter as tk
from tkinter import messagebox

# Import controller untuk menghubungkan GUI dengan logika
from controller import CVController

# Kelas utama untuk tampilan GUI
class CVView:
    def __init__(self, root):
        # Simpan referensi ke jendela utama
        self.root = root
        # Atur judul jendela
        self.root.title("CV Maker - Tugas PBO")
        # Atur ukuran jendela
        self.root.geometry("500x600")

        # Label dan input untuk Nama
        tk.Label(root, text="Nama:").pack(pady=5)
        self.entry_nama = tk.Entry(root, width=40)
        self.entry_nama.pack(pady=5)

        # Label dan input untuk Email
        tk.Label(root, text="Email:").pack(pady=5)
        self.entry_email = tk.Entry(root, width=40)
        self.entry_email.pack(pady=5)

        # Label dan input untuk Alamat
        tk.Label(root, text="Alamat:").pack(pady=5)
        self.entry_alamat = tk.Text(root, width=40, height=3)
        self.entry_alamat.pack(pady=5)

        # Label dan input untuk Pendidikan
        tk.Label(root, text="Pendidikan:").pack(pady=5)
        self.entry_pendidikan = tk.Text(root, width=40, height=3)
        self.entry_pendidikan.pack(pady=5)

        # Label dan input untuk Pengalaman
        tk.Label(root, text="Pengalaman Kerja:").pack(pady=5)
        self.entry_pengalaman = tk.Text(root, width=40, height=5)
        self.entry_pengalaman.pack(pady=5)

        # Tombol Simpan
        tk.Button(root, text="Simpan CV", command=self.simpan_cv).pack(pady=10)

        # Tombol Lihat Semua CV
        tk.Button(root, text="Lihat Semua CV", command=self.lihat_cv).pack(pady=5)

        # Tombol Edit CV
        tk.Button(root, text="Edit CV", command=self.edit_cv).pack(pady=5)

        # Tombol Hapus CV
        tk.Button(root, text="Hapus CV", command=self.hapus_cv).pack(pady=5)

        # Area untuk menampilkan hasil (Read)
        self.result_area = tk.Text(root, width=50, height=10)
        self.result_area.pack(pady=10)

        # Inisialisasi controller
        self.controller = CVController(self)

    # Fungsi untuk tombol Simpan
    def simpan_cv(self):
        self.controller.simpan_cv()

    # Fungsi untuk tombol Lihat Semua CV
    def lihat_cv(self):
        self.controller.lihat_cv()

    # Fungsi untuk tombol Edit CV
    def edit_cv(self):
        self.controller.edit_cv()

    # Fungsi untuk tombol Hapus CV
    def hapus_cv(self):
        self.controller.hapus_cv()

    # Fungsi untuk menampilkan pesan sukses
    def show_success(self, msg):
        messagebox.showinfo("Sukses", msg)

    # Fungsi untuk menampilkan peringatan
    def show_warning(self, msg):
        messagebox.showwarning("Peringatan", msg)

    # Fungsi untuk menampilkan error
    def show_error(self, msg):
        messagebox.showerror("Error", msg)

    # Fungsi untuk menampilkan data di area result
    def tampilkan_data(self, data_list):
        self.result_area.delete(1.0, tk.END)  # Bersihkan area sebelumnya
        for row in data_list:
            # Format: ID | Nama | Email | Alamat | Pendidikan | Pengalaman
            self.result_area.insert(tk.END, f"ID: {row[0]} | Nama: {row[1]} | Email: {row[2]}\n")
            self.result_area.insert(tk.END, f"Alamat: {row[3]}\n")
            self.result_area.insert(tk.END, f"Pendidikan: {row[4]}\n")
            self.result_area.insert(tk.END, f"Pengalaman: {row[5]}\n")
            self.result_area.insert(tk.END, "-"*50 + "\n")

# Jalankan aplikasi jika file ini dijalankan langsung
if __name__ == "__main__":
    # Buat jendela utama
    root = tk.Tk()
    # Buat instance dari CVView
    app = CVView(root)
    # Jalankan loop GUI
    root.mainloop()