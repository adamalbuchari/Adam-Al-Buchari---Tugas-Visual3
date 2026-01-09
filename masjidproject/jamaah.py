# jamaah.py
from PySide6.QtWidgets import QWidget, QMessageBox, QTableWidgetItem
from PySide6.QtCore import QFile
from PySide6.QtUiTools import QUiLoader
from database import connect_db


class Jamaah(QWidget):
    def __init__(self):
        super().__init__()

        # Muat file UI
        ui_file = QFile("jamaah.ui")
        ui_file.open(QFile.ReadOnly)
        loader = QUiLoader()
        form = loader.load(ui_file)
        ui_file.close()

        # Set layout dan judul window
        self.setLayout(form.layout())
        self.setWindowTitle("Form Data Jamaah")

        # Ukuran form
        self.resize(form.size())
        self.setMinimumSize(800, 500)

        # Ambil semua widget dari UI
        self.btnSimpan = form.btnSimpan
        self.btnEdit = form.btnEdit
        self.btnHapus = form.btnHapus
        self.btnBersih = form.btnBersih
        self.editNama = form.editNama
        self.editAlamat = form.editAlamat
        self.editNoHP = form.editNoHP
        self.editPekerjaan = form.editPekerjaan
        self.tableJamaah = form.tableJamaah   # sesuai objectName di Qt Designer

        # Hubungkan tombol ke fungsi
        self.btnSimpan.clicked.connect(self.simpan_data)
        self.btnEdit.clicked.connect(self.edit_data)
        self.btnHapus.clicked.connect(self.hapus_data)
        self.btnBersih.clicked.connect(self.bersih_form)

        # Klik tabel untuk pilih data
        self.tableJamaah.cellClicked.connect(self.pilih_data)

        # Tampilkan data saat pertama kali form dibuka
        self.tampil_data()

    # =======================================================
    # CREATE
    # =======================================================
    def simpan_data(self):
        try:
            nama = self.editNama.text()
            alamat = self.editAlamat.text()
            no_hp = self.editNoHP.text()
            pekerjaan = self.editPekerjaan.text()

            if not nama or not alamat:
                QMessageBox.warning(self, "Peringatan", "Nama dan alamat harus diisi!")
                return

            conn = connect_db()
            cursor = conn.cursor()
            sql = "INSERT INTO jamaah (nama, alamat, no_hp, pekerjaan) VALUES (%s, %s, %s, %s)"
            val = (nama, alamat, no_hp, pekerjaan)
            cursor.execute(sql, val)
            conn.commit()
            cursor.close()
            conn.close()

            QMessageBox.information(self, "Berhasil", "Data jamaah berhasil disimpan!")
            self.bersih_form()
            self.tampil_data()

        except Exception as e:
            QMessageBox.critical(self, "Error", f"Gagal menyimpan data:\n{e}")

    # =======================================================
    # READ
    # =======================================================
    def tampil_data(self):
        try:
            conn = connect_db()
            cursor = conn.cursor()
            cursor.execute("SELECT id, nama, alamat, no_hp, pekerjaan FROM jamaah")
            result = cursor.fetchall()

            self.tableJamaah.setRowCount(0)
            self.tableJamaah.setColumnCount(5)
            self.tableJamaah.setHorizontalHeaderLabels(["ID", "Nama", "Alamat", "No HP", "Pekerjaan"])

            for row_num, row_data in enumerate(result):
                self.tableJamaah.insertRow(row_num)
                for col_num, data in enumerate(row_data):
                    self.tableJamaah.setItem(row_num, col_num, QTableWidgetItem(str(data)))

            cursor.close()
            conn.close()

        except Exception as e:
            QMessageBox.critical(self, "Error", f"Gagal menampilkan data:\n{e}")

    # =======================================================
    # UPDATE
    # =======================================================
    def edit_data(self):
        try:
            baris = self.tableJamaah.currentRow()
            if baris < 0:
                QMessageBox.warning(self, "Peringatan", "Pilih data yang akan diedit dulu!")
                return

            id_item = self.tableJamaah.item(baris, 0)
            if not id_item:
                QMessageBox.warning(self, "Peringatan", "Data tidak valid!")
                return

            id_data = id_item.text()
            nama = self.editNama.text()
            alamat = self.editAlamat.text()
            no_hp = self.editNoHP.text()
            pekerjaan = self.editPekerjaan.text()

            conn = connect_db()
            cursor = conn.cursor()
            sql = "UPDATE jamaah SET nama=%s, alamat=%s, no_hp=%s, pekerjaan=%s WHERE id=%s"
            val = (nama, alamat, no_hp, pekerjaan, id_data)
            cursor.execute(sql, val)
            conn.commit()
            cursor.close()
            conn.close()

            QMessageBox.information(self, "Berhasil", "Data jamaah berhasil diperbarui!")
            self.bersih_form()
            self.tampil_data()

        except Exception as e:
            QMessageBox.critical(self, "Error", f"Gagal mengedit data:\n{e}")

    # =======================================================
    # DELETE
    # =======================================================
    def hapus_data(self):
        try:
            baris = self.tableJamaah.currentRow()
            if baris < 0:
                QMessageBox.warning(self, "Peringatan", "Pilih data yang akan dihapus dulu!")
                return

            id_item = self.tableJamaah.item(baris, 0)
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
                cursor.execute("DELETE FROM jamaah WHERE id = %s", (id_data,))
                conn.commit()
                cursor.close()
                conn.close()

                QMessageBox.information(self, "Berhasil", "Data berhasil dihapus!")
                self.tampil_data()

        except Exception as e:
            QMessageBox.critical(self, "Error", f"Gagal menghapus data:\n{e}")

    # =======================================================
    # PILIH DATA DARI TABEL
    # =======================================================
    def pilih_data(self, row, column):
        try:
            self.editNama.setText(self.tableJamaah.item(row, 1).text())
            self.editAlamat.setText(self.tableJamaah.item(row, 2).text())
            self.editNoHP.setText(self.tableJamaah.item(row, 3).text())
            self.editPekerjaan.setText(self.tableJamaah.item(row, 4).text())
        except Exception:
            pass

    # =======================================================
    # CLEAR FORM
    # =======================================================
    def bersih_form(self):
        self.editNama.clear()
        self.editAlamat.clear()
        self.editNoHP.clear()
        self.editPekerjaan.clear()
        self.tableJamaah.clearSelection()
