# Import model untuk akses database
from model import CVModel

# Import tkinter agar bisa menggunakan tk.END
import tkinter as tk
from tkinter import messagebox

# Kelas untuk mengelola logika aplikasi
class CVController:
    def __init__(self, view):
        # Simpan referensi ke view (GUI)
        self.view = view
        # Buat instance dari model (database)
        self.model = CVModel()

    # Fungsi untuk menyimpan CV (Create)
    def simpan_cv(self):
        # Ambil data dari input GUI
        nama = self.view.entry_nama.get().strip()
        email = self.view.entry_email.get().strip()
        alamat = self.view.entry_alamat.get("1.0", tk.END).strip()
        pendidikan = self.view.entry_pendidikan.get("1.0", tk.END).strip()
        pengalaman = self.view.entry_pengalaman.get("1.0", tk.END).strip()

        # Validasi: pastikan semua field diisi
        if not nama or not email or not alamat or not pendidikan or not pengalaman:
            self.view.show_warning("Semua field harus diisi!")
            return

        # Coba simpan ke database
        try:
            self.model.save_cv(nama, email, alamat, pendidikan, pengalaman)
            self.view.show_success(f"CV untuk {nama} berhasil disimpan!")
            # Kosongkan input setelah simpan
            self.view.entry_nama.delete(0, tk.END)
            self.view.entry_email.delete(0, tk.END)
            self.view.entry_alamat.delete("1.0", tk.END)
            self.view.entry_pendidikan.delete("1.0", tk.END)
            self.view.entry_pengalaman.delete("1.0", tk.END)
        except Exception as e:
            self.view.show_error(f"Gagal menyimpan: {e}")

    # Fungsi untuk melihat semua CV (Read)
    def lihat_cv(self):
        try:
            # Ambil semua data dari database
            data = self.model.get_all_cv()
            # Jika tidak ada data
            if not data:
                self.view.show_warning("Belum ada data CV.")
                return
            # Tampilkan data di area result
            self.view.tampilkan_data(data)
        except Exception as e:
            self.view.show_error(f"Gagal memuat data: {e}")

    # Fungsi untuk edit CV (Update)
    def edit_cv(self):
        # Ambil ID dari input (misal: user harus masukkan ID di entry_nama)
        try:
            cv_id = int(self.view.entry_nama.get())
        except ValueError:
            self.view.show_warning("Masukkan ID CV yang ingin diedit (angka) di kolom Nama!")
            return

        # Ambil data baru
        nama = self.view.entry_email.get().strip()  # Contoh: nama baru di kolom email
        email = self.view.entry_alamat.get("1.0", tk.END).strip()
        alamat = self.view.entry_pendidikan.get("1.0", tk.END).strip()
        pendidikan = self.view.entry_pengalaman.get("1.0", tk.END).strip()
        pengalaman = "Contoh pengalaman baru"  # Ganti sesuai kebutuhan

        # Validasi
        if not nama or not email or not alamat or not pendidikan:
            self.view.show_warning("Isi data baru untuk diupdate!")
            return

        # Update ke database
        try:
            self.model.update_cv(cv_id, nama, email, alamat, pendidikan, pengalaman)
            self.view.show_success(f"CV dengan ID {cv_id} berhasil diupdate!")
            self.view.lihat_cv()  # Refresh tampilan
        except Exception as e:
            self.view.show_error(f"Gagal mengupdate: {e}")

    # Fungsi untuk hapus CV (Delete)
    def hapus_cv(self):
        # Ambil ID dari input
        try:
            cv_id = int(self.view.entry_nama.get())
        except ValueError:
            self.view.show_warning("Masukkan ID CV yang ingin dihapus (angka) di kolom Nama!")
            return

        # Konfirmasi
        if not messagebox.askyesno("Konfirmasi", f"Yakin ingin menghapus CV dengan ID {cv_id}?"):
            return

        # Hapus dari database
        try:
            self.model.delete_cv(cv_id)
            self.view.show_success(f"CV dengan ID {cv_id} berhasil dihapus!")
            self.view.lihat_cv()  # Refresh tampilan
        except Exception as e:
            self.view.show_error(f"Gagal menghapus: {e}")