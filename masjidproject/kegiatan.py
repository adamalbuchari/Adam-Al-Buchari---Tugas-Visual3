# kegiatan.py
from PySide6.QtWidgets import QWidget, QMessageBox, QTableWidgetItem
from PySide6.QtCore import QFile
from PySide6.QtUiTools import QUiLoader
from database import connect_db
from PySide6.QtCore import QDate


class Kegiatan(QWidget):
    def __init__(self):
        super().__init__()

        # Muat file UI
        ui_file = QFile("kegiatan.ui")
        ui_file.open(QFile.ReadOnly)
        loader = QUiLoader()
        form = loader.load(ui_file)
        ui_file.close()

        # Set layout dan judul
        self.setLayout(form.layout())
        self.setWindowTitle("Form Data Kegiatan")
        self.resize(form.size())
        self.setMinimumSize(800, 500)

        # Ambil semua widget
        self.btnSimpan = form.btnSimpan
        self.btnEdit = form.btnEdit
        self.btnHapus = form.btnHapus
        self.btnReset = form.btnReset
        self.editNamaKegiatan = form.editNamaKegiatan
        self.editTanggal = form.editTanggal
        self.editLokasi = form.editLokasi
        self.comboMubaligh = form.comboMubaligh
        self.tableKegiatan = form.tableKegiatan

        # Hubungkan tombol ke fungsi
        self.btnSimpan.clicked.connect(self.simpan_data)
        self.btnEdit.clicked.connect(self.edit_data)
        self.btnHapus.clicked.connect(self.hapus_data)
        self.btnReset.clicked.connect(self.reset_form)

        # Klik tabel untuk pilih data
        self.tableKegiatan.cellClicked.connect(self.pilih_data)

        # Muat daftar mubaligh ke combo box
        self.load_mubaligh()

        # Tampilkan data kegiatan
        self.tampil_data()

    # =======================================================
    # MUAT DAFTAR MUBALIGH
    # =======================================================
    def load_mubaligh(self):
        try:
            conn = connect_db()
            cursor = conn.cursor()
            cursor.execute("SELECT id_mubaligh, nama FROM mubaligh")
            result = cursor.fetchall()
            self.comboMubaligh.clear()
            for row in result:
                self.comboMubaligh.addItem(row[1], row[0])  # tampilkan nama, simpan ID
            cursor.close()
            conn.close()
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Gagal memuat data mubaligh:\n{e}")

    # =======================================================
    # CREATE (SIMPAN)
    # =======================================================
    def simpan_data(self):
        try:
            nama = self.editNamaKegiatan.text()
            tanggal = self.editTanggal.date().toString("yyyy-MM-dd")
            lokasi = self.editLokasi.text()
            id_mubaligh = self.comboMubaligh.currentData()

            if not nama:
                QMessageBox.warning(self, "Peringatan", "Nama kegiatan harus diisi!")
                return

            conn = connect_db()
            cursor = conn.cursor()
            sql = "INSERT INTO kegiatan (nama_kegiatan, tanggal, lokasi, id_mubaligh) VALUES (%s, %s, %s, %s)"
            val = (nama, tanggal, lokasi, id_mubaligh)
            cursor.execute(sql, val)
            conn.commit()
            cursor.close()
            conn.close()

            QMessageBox.information(self, "Berhasil", "Data kegiatan berhasil disimpan!")
            self.reset_form()
            self.tampil_data()

        except Exception as e:
            QMessageBox.critical(self, "Error", f"Gagal menyimpan data:\n{e}")

    # =======================================================
    # READ (TAMPIL DATA)
    # =======================================================
    def tampil_data(self):
        try:
            conn = connect_db()
            cursor = conn.cursor()
            cursor.execute("""
                SELECT k.id_kegiatan, k.nama_kegiatan, k.tanggal, k.lokasi, m.nama
                FROM kegiatan k
                JOIN mubaligh m ON k.id_mubaligh = m.id_mubaligh
            """)
            result = cursor.fetchall()

            self.tableKegiatan.setRowCount(0)
            self.tableKegiatan.setColumnCount(5)
            self.tableKegiatan.setHorizontalHeaderLabels(["ID", "Nama Kegiatan", "Tanggal", "Lokasi", "Mubaligh"])

            for row_num, row_data in enumerate(result):
                self.tableKegiatan.insertRow(row_num)
                for col_num, data in enumerate(row_data):
                    self.tableKegiatan.setItem(row_num, col_num, QTableWidgetItem(str(data)))

            cursor.close()
            conn.close()

        except Exception as e:
            QMessageBox.critical(self, "Error", f"Gagal menampilkan data:\n{e}")

    # =======================================================
    # UPDATE (EDIT DATA)
    # =======================================================
    def edit_data(self):
        try:
            baris = self.tableKegiatan.currentRow()
            if baris < 0:
                QMessageBox.warning(self, "Peringatan", "Pilih data yang akan diedit dulu!")
                return

            id_item = self.tableKegiatan.item(baris, 0)
            if not id_item:
                QMessageBox.warning(self, "Peringatan", "Data tidak valid!")
                return

            id_data = id_item.text()
            nama = self.editNamaKegiatan.text()
            tanggal = self.editTanggal.date().toString("yyyy-MM-dd")
            lokasi = self.editLokasi.text()
            id_mubaligh = self.comboMubaligh.currentData()

            conn = connect_db()
            cursor = conn.cursor()
            sql = "UPDATE kegiatan SET nama_kegiatan=%s, tanggal=%s, lokasi=%s, id_mubaligh=%s WHERE id_kegiatan=%s"
            val = (nama, tanggal, lokasi, id_mubaligh, id_data)
            cursor.execute(sql, val)
            conn.commit()
            cursor.close()
            conn.close()

            QMessageBox.information(self, "Berhasil", "Data kegiatan berhasil diperbarui!")
            self.reset_form()
            self.tampil_data()

        except Exception as e:
            QMessageBox.critical(self, "Error", f"Gagal mengedit data:\n{e}")

    # =======================================================
    # DELETE (HAPUS DATA)
    # =======================================================
    def hapus_data(self):
        try:
            baris = self.tableKegiatan.currentRow()
            if baris < 0:
                QMessageBox.warning(self, "Peringatan", "Pilih data yang akan dihapus dulu!")
                return

            id_item = self.tableKegiatan.item(baris, 0)
            if not id_item:
                QMessageBox.warning(self, "Peringatan", "Data tidak valid!")
                return

            id_data = id_item.text()
            konfirmasi = QMessageBox.question(
                self, "Konfirmasi",
                f"Yakin ingin menghapus data dengan ID {id_data}?",
                QMessageBox.Yes | QMessageBox.No
            )

            if konfirmasi == QMessageBox.Yes:
                conn = connect_db()
                cursor = conn.cursor()
                cursor.execute("DELETE FROM kegiatan WHERE id_kegiatan = %s", (id_data,))
                conn.commit()
                cursor.close()
                conn.close()

                QMessageBox.information(self, "Berhasil", "Data kegiatan berhasil dihapus!")
                self.tampil_data()

        except Exception as e:
            QMessageBox.critical(self, "Error", f"Gagal menghapus data:\n{e}")

    # =======================================================
    # PILIH DATA DARI TABEL
    # =======================================================
    def pilih_data(self, row, column):
        try:
            self.editNamaKegiatan.setText(self.tableKegiatan.item(row, 1).text())

            tanggal_str = self.tableKegiatan.item(row, 2).text()
            tanggal = QDate.fromString(tanggal_str, "yyyy-MM-dd")
            self.editTanggal.setDate(tanggal)

            self.editLokasi.setText(self.tableKegiatan.item(row, 3).text())

            nama_mubaligh = self.tableKegiatan.item(row, 4).text()
            index = self.comboMubaligh.findText(nama_mubaligh)
            if index >= 0:
                self.comboMubaligh.setCurrentIndex(index)

        except Exception as e:
            QMessageBox.warning(self, "Error", str(e))


    # =======================================================
    # RESET FORM
    # =======================================================
    def reset_form(self):
        self.editNamaKegiatan.clear()
        self.editLokasi.clear()
        self.editTanggal.setDate(QDate.currentDate())
        self.comboMubaligh.setCurrentIndex(0)
        self.tableKegiatan.clearSelection()

# This Python file uses the following encoding: utf-8

# if __name__ == "__main__":
#     pass
