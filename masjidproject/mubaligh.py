# mubaligh.py
from PySide6.QtWidgets import QWidget, QMessageBox, QTableWidgetItem
from PySide6.QtCore import QFile
from PySide6.QtUiTools import QUiLoader
from database import connect_db

class Mubaligh(QWidget):
    def __init__(self):
        super().__init__()

        # Muat file UI
        ui_file = QFile("mubaligh.ui")
        ui_file.open(QFile.ReadOnly)
        loader = QUiLoader()
        form = loader.load(ui_file)
        ui_file.close()

        # Set layout dan window title
        self.setLayout(form.layout())
        self.setWindowTitle("Form Data Mubaligh")
        self.resize(form.size())
        self.setMinimumSize(800, 500)

        # Ambil semua widget dari UI
        self.btnSimpan = form.btnSimpan
        self.btnEdit = form.btnEdit
        self.btnHapus = form.btnHapus
        self.btnReset = form.btnReset
        self.editNama = form.editNama
        self.editAlamat = form.editAlamat
        self.editNoHP = form.editNoHP
        self.editKeahlian = form.editKeahlian
        self.tableMubaligh = form.tableMubaligh

        # Hubungkan tombol ke fungsi
        self.btnSimpan.clicked.connect(self.simpan_data)
        self.btnEdit.clicked.connect(self.edit_data)
        self.btnHapus.clicked.connect(self.hapus_data)
        self.btnReset.clicked.connect(self.reset_form)

        # Klik tabel untuk pilih data
        self.tableMubaligh.cellClicked.connect(self.pilih_data)

        # Tampilkan data pertama kali
        # Tampilkan data pertama kali (AMAN)
        try:
            self.tampil_data()
        except Exception as e:
            QMessageBox.warning(
                self,
                "Database",
                "Form Mubaligh terbuka,\nnamun data gagal dimuat.\n\n" + str(e)
            )


    # =======================================================
    # CREATE
    # =======================================================
    def simpan_data(self):
        try:
            nama = self.editNama.text()
            alamat = self.editAlamat.text()
            no_hp = self.editNoHP.text()
            keahlian = self.editKeahlian.text()

            if not nama:
                QMessageBox.warning(self, "Peringatan", "Nama harus diisi!")
                return

            conn = connect_db()
            cursor = conn.cursor()
            sql = "INSERT INTO mubaligh (nama, alamat, no_hp, keahlian) VALUES (%s, %s, %s, %s)"
            val = (nama, alamat, no_hp, keahlian)
            cursor.execute(sql, val)
            conn.commit()
            cursor.close()
            conn.close()

            QMessageBox.information(self, "Berhasil", "Data mubaligh berhasil disimpan!")
            self.reset_form()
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
            cursor.execute("SELECT id_mubaligh, nama, alamat, no_hp, keahlian FROM mubaligh")
            result = cursor.fetchall()

            self.tableMubaligh.setRowCount(0)
            self.tableMubaligh.setColumnCount(5)
            self.tableMubaligh.setHorizontalHeaderLabels(["ID", "Nama", "Alamat", "No HP", "Keahlian"])

            for row_num, row_data in enumerate(result):
                self.tableMubaligh.insertRow(row_num)
                for col_num, data in enumerate(row_data):
                    self.tableMubaligh.setItem(row_num, col_num, QTableWidgetItem(str(data)))

            cursor.close()
            conn.close()

        except Exception as e:
            QMessageBox.critical(self, "Error", f"Gagal menampilkan data:\n{e}")

    # =======================================================
    # UPDATE
    # =======================================================
    def edit_data(self):
        try:
            baris = self.tableMubaligh.currentRow()
            if baris < 0:
                QMessageBox.warning(self, "Peringatan", "Pilih data yang akan diedit dulu!")
                return

            id_item = self.tableMubaligh.item(baris, 0)
            if not id_item:
                QMessageBox.warning(self, "Peringatan", "Data tidak valid!")
                return

            id_data = id_item.text()
            nama = self.editNama.text()
            alamat = self.editAlamat.text()
            no_hp = self.editNoHP.text()
            keahlian = self.editKeahlian.text()

            conn = connect_db()
            cursor = conn.cursor()
            sql = "UPDATE mubaligh SET nama=%s, alamat=%s, no_hp=%s, keahlian=%s WHERE id_mubaligh=%s"
            val = (nama, alamat, no_hp, keahlian, id_data)
            cursor.execute(sql, val)
            conn.commit()
            cursor.close()
            conn.close()

            QMessageBox.information(self, "Berhasil", "Data berhasil diperbarui!")
            self.reset_form()
            self.tampil_data()

        except Exception as e:
            QMessageBox.critical(self, "Error", f"Gagal mengedit data:\n{e}")

    # =======================================================
    # DELETE
    # =======================================================
    def hapus_data(self):
        try:
            baris = self.tableMubaligh.currentRow()
            if baris < 0:
                QMessageBox.warning(self, "Peringatan", "Pilih data yang akan dihapus dulu!")
                return

            id_item = self.tableMubaligh.item(baris, 0)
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
                cursor.execute("DELETE FROM mubaligh WHERE id_mubaligh = %s", (id_data,))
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
            self.editNama.setText(self.tableMubaligh.item(row, 1).text())
            self.editAlamat.setText(self.tableMubaligh.item(row, 2).text())
            self.editNoHP.setText(self.tableMubaligh.item(row, 3).text())
            self.editKeahlian.setText(self.tableMubaligh.item(row, 4).text())
        except Exception:
            pass

    # =======================================================
    # RESET FORM
    # =======================================================
    def reset_form(self):
        self.editNama.clear()
        self.editAlamat.clear()
        self.editNoHP.clear()
        self.editKeahlian.clear()
        self.tableMubaligh.clearSelection()
