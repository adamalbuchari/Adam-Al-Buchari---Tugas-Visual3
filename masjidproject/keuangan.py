from PySide6.QtWidgets import QWidget, QMessageBox, QTableWidgetItem
from PySide6.QtCore import QFile, QDate
from PySide6.QtUiTools import QUiLoader
from database import connect_db


class Keuangan(QWidget):
    def __init__(self):
        super().__init__()

        # Muat file UI
        ui_file = QFile("keuangan.ui")
        ui_file.open(QFile.ReadOnly)
        loader = QUiLoader()
        form = loader.load(ui_file)
        ui_file.close()

        # Set layout dan judul
        self.setLayout(form.layout())
        self.setWindowTitle("Form Data Keuangan")
        self.resize(form.size())
        self.setMinimumSize(800, 500)

        # Ambil semua widget
        self.btnSimpan = form.btnSimpan
        self.btnEdit = form.btnEdit
        self.btnHapus = form.btnHapus
        self.btnReset = form.btnReset
        self.editTanggal = form.editTanggal
        self.comboJenis = form.comboJenis
        self.editKeterangan = form.editKeterangan
        self.editJumlah = form.editJumlah

        # Set format QDoubleSpinBox untuk menampilkan format Rupiah
        self.editJumlah.setPrefix("Rp")
        self.editJumlah.setMaximum(999999999.99)
        self.editJumlah.setGroupSeparatorShown(True)  # Tampilkan pemisah ribuan

        self.tableKeuangan = form.tableKeuangan

        # Hubungkan tombol ke fungsi
        self.btnSimpan.clicked.connect(self.simpan_data)
        self.btnEdit.clicked.connect(self.edit_data)
        self.btnHapus.clicked.connect(self.hapus_data)
        self.btnReset.clicked.connect(self.reset_form)

        # Klik tabel untuk pilih data
        self.tableKeuangan.cellClicked.connect(self.pilih_data)

        # Tampilkan data keuangan
        self.tampil_data()

    # =======================================================
    # FUNGSI FORMAT RUPIAH
    # =======================================================
    def format_rupiah(self, angka):
        """Format angka menjadi format Rupiah dengan pemisah ribuan"""
        try:
            angka = float(angka)
            # Format dengan pemisah ribuan (titik) dan 2 desimal (koma)
            formatted = f"{angka:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")
            return f"Rp{formatted}"
        except:
            return "Rp0,00"

    # =======================================================
    # CREATE (SIMPAN)
    # =======================================================
    def simpan_data(self):
        try:
            tanggal = self.editTanggal.date().toString("yyyy-MM-dd")
            jenis = self.comboJenis.currentText()
            keterangan = self.editKeterangan.text()
            jumlah = self.editJumlah.value()  # Ambil nilai dari QDoubleSpinBox

            if not keterangan:
                QMessageBox.warning(self, "Peringatan", "Keterangan harus diisi!")
                return

            if jumlah <= 0:
                QMessageBox.warning(self, "Peringatan", "Jumlah harus lebih dari 0!")
                return

            conn = connect_db()
            cursor = conn.cursor()
            sql = "INSERT INTO keuangan (tanggal, jenis, keterangan, jumlah) VALUES (%s, %s, %s, %s)"
            val = (tanggal, jenis, keterangan, jumlah)
            cursor.execute(sql, val)
            conn.commit()
            cursor.close()
            conn.close()

            QMessageBox.information(self, "Berhasil", "Data keuangan berhasil disimpan!")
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
            cursor.execute("SELECT id_keuangan, tanggal, jenis, keterangan, jumlah FROM keuangan ORDER BY tanggal DESC")
            result = cursor.fetchall()

            self.tableKeuangan.setRowCount(0)
            self.tableKeuangan.setColumnCount(5)
            self.tableKeuangan.setHorizontalHeaderLabels(["ID", "Tanggal", "Jenis", "Keterangan", "Jumlah"])

            for row_num, row_data in enumerate(result):
                self.tableKeuangan.insertRow(row_num)
                for col_num, data in enumerate(row_data):
                    # Format kolom jumlah (kolom ke-4)
                    if col_num == 4:
                        item = QTableWidgetItem(self.format_rupiah(data))
                    else:
                        item = QTableWidgetItem(str(data))
                    self.tableKeuangan.setItem(row_num, col_num, item)

            cursor.close()
            conn.close()

        except Exception as e:
            QMessageBox.critical(self, "Error", f"Gagal menampilkan data:\n{e}")

    # =======================================================
    # UPDATE (EDIT DATA)
    # =======================================================
    def edit_data(self):
        try:
            baris = self.tableKeuangan.currentRow()
            if baris < 0:
                QMessageBox.warning(self, "Peringatan", "Pilih data yang akan diedit dulu!")
                return

            id_item = self.tableKeuangan.item(baris, 0)
            if not id_item:
                QMessageBox.warning(self, "Peringatan", "Data tidak valid!")
                return

            id_data = id_item.text()
            tanggal = self.editTanggal.date().toString("yyyy-MM-dd")
            jenis = self.comboJenis.currentText()
            keterangan = self.editKeterangan.text()
            jumlah = self.editJumlah.value()  # Ambil nilai dari QDoubleSpinBox

            if jumlah <= 0:
                QMessageBox.warning(self, "Peringatan", "Jumlah harus lebih dari 0!")
                return

            conn = connect_db()
            cursor = conn.cursor()
            sql = "UPDATE keuangan SET tanggal=%s, jenis=%s, keterangan=%s, jumlah=%s WHERE id_keuangan=%s"
            val = (tanggal, jenis, keterangan, jumlah, id_data)
            cursor.execute(sql, val)
            conn.commit()
            cursor.close()
            conn.close()

            QMessageBox.information(self, "Berhasil", "Data keuangan berhasil diperbarui!")
            self.reset_form()
            self.tampil_data()

        except Exception as e:
            QMessageBox.critical(self, "Error", f"Gagal mengedit data:\n{e}")

    # =======================================================
    # DELETE (HAPUS DATA)
    # =======================================================
    def hapus_data(self):
        try:
            baris = self.tableKeuangan.currentRow()
            if baris < 0:
                QMessageBox.warning(self, "Peringatan", "Pilih data yang akan dihapus dulu!")
                return

            id_item = self.tableKeuangan.item(baris, 0)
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
                cursor.execute("DELETE FROM keuangan WHERE id_keuangan = %s", (id_data,))
                conn.commit()
                cursor.close()
                conn.close()

                QMessageBox.information(self, "Berhasil", "Data keuangan berhasil dihapus!")
                self.tampil_data()

        except Exception as e:
            QMessageBox.critical(self, "Error", f"Gagal menghapus data:\n{e}")

    # =======================================================
    # PILIH DATA DARI TABEL
    # =======================================================
    def pilih_data(self, row, column):
        try:
            tanggal_str = self.tableKeuangan.item(row, 1).text()
            tanggal = QDate.fromString(tanggal_str, "yyyy-MM-dd")
            self.editTanggal.setDate(tanggal)

            jenis = self.tableKeuangan.item(row, 2).text()
            index = self.comboJenis.findText(jenis)
            if index >= 0:
                self.comboJenis.setCurrentIndex(index)

            self.editKeterangan.setText(self.tableKeuangan.item(row, 3).text())

            # Ambil nilai jumlah dan set ke QDoubleSpinBox
            jumlah_text = self.tableKeuangan.item(row, 4).text()
            # Hapus "Rp" dan format, lalu konversi ke float
            jumlah_clean = jumlah_text.replace("Rp", "").replace(".", "").replace(",", ".")
            jumlah = float(jumlah_clean)
            self.editJumlah.setValue(jumlah)  # Gunakan setValue untuk QDoubleSpinBox

        except Exception as e:
            QMessageBox.warning(self, "Error", str(e))

    # =======================================================
    # RESET FORM
    # =======================================================
    def reset_form(self):
        self.editTanggal.setDate(QDate.currentDate())
        self.comboJenis.setCurrentIndex(0)
        self.editKeterangan.clear()
        self.editJumlah.setValue(0.0)  # Gunakan setValue untuk QDoubleSpinBox
        self.tableKeuangan.clearSelection()
