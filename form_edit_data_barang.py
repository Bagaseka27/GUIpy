# -*- coding: utf-8 -*-

from Barang import Barang
from Kategori import Kategori
from PyQt5 import QtCore, QtGui, QtWidgets


class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        MainWindow.setObjectName("MainWindow")
        MainWindow.resize(640, 480)
        self.centralwidget = QtWidgets.QWidget(MainWindow)
        self.centralwidget.setObjectName("centralwidget")
        self.lineEdit_3 = QtWidgets.QLineEdit(self.centralwidget)
        self.lineEdit_3.setGeometry(QtCore.QRect(260, 210, 281, 21))
        self.lineEdit_3.setObjectName("lineEdit_3")
        self.label_3 = QtWidgets.QLabel(self.centralwidget)
        self.label_3.setGeometry(QtCore.QRect(180, 170, 47, 21))
        self.label_3.setObjectName("label_3")
        self.lineEdit_2 = QtWidgets.QLineEdit(self.centralwidget)
        self.lineEdit_2.setGeometry(QtCore.QRect(260, 169, 281, 21))
        self.lineEdit_2.setObjectName("lineEdit_2")
        self.lineEdit_4 = QtWidgets.QLineEdit(self.centralwidget)
        self.lineEdit_4.setGeometry(QtCore.QRect(260, 250, 281, 21))
        self.lineEdit_4.setObjectName("lineEdit_4")
        self.pushButton = QtWidgets.QPushButton(self.centralwidget)
        self.pushButton.setGeometry(QtCore.QRect(180, 330, 171, 31))
        self.pushButton.setObjectName("pushButton")
        self.label = QtWidgets.QLabel(self.centralwidget)
        self.label.setGeometry(QtCore.QRect(250, 30, 261, 61))
        font = QtGui.QFont()
        font.setFamily("Times New Roman")
        font.setPointSize(14)
        font.setBold(True)
        font.setWeight(75)
        self.label.setFont(font)
        self.label.setScaledContents(False)
        self.label.setWordWrap(True)
        self.label.setObjectName("label")
        self.label_2 = QtWidgets.QLabel(self.centralwidget)
        self.label_2.setGeometry(QtCore.QRect(180, 130, 47, 16))
        self.label_2.setObjectName("label_2")
        self.label_4 = QtWidgets.QLabel(self.centralwidget)
        self.label_4.setGeometry(QtCore.QRect(180, 210, 47, 21))
        self.label_4.setObjectName("label_4")
        self.label_5 = QtWidgets.QLabel(self.centralwidget)
        self.label_5.setGeometry(QtCore.QRect(180, 250, 47, 21))
        self.label_5.setObjectName("label_5")
        self.lineEdit = QtWidgets.QLineEdit(self.centralwidget)
        self.lineEdit.setGeometry(QtCore.QRect(260, 130, 171, 21))
        self.lineEdit.setObjectName("lineEdit")
        self.label_6 = QtWidgets.QLabel(self.centralwidget)
        self.label_6.setGeometry(QtCore.QRect(180, 290, 61, 21))
        self.label_6.setObjectName("label_6")
        self.comboBox = QtWidgets.QComboBox(self.centralwidget)
        self.comboBox.setGeometry(QtCore.QRect(260, 290, 281, 21))
        self.comboBox.setObjectName("comboBox")
        self.pushButton_2 = QtWidgets.QPushButton(self.centralwidget)
        self.pushButton_2.setGeometry(QtCore.QRect(450, 130, 91, 21))
        self.pushButton_2.setObjectName("pushButton_2")
        self.pushButton_3 = QtWidgets.QPushButton(self.centralwidget)
        self.pushButton_3.setGeometry(QtCore.QRect(370, 330, 171, 31))
        self.pushButton_3.setObjectName("pushButton_3")
        MainWindow.setCentralWidget(self.centralwidget)
        self.menubar = QtWidgets.QMenuBar(MainWindow)
        self.menubar.setGeometry(QtCore.QRect(0, 0, 640, 22))
        self.menubar.setObjectName("menubar")
        MainWindow.setMenuBar(self.menubar)
        self.statusbar = QtWidgets.QStatusBar(MainWindow)
        self.statusbar.setObjectName("statusbar")
        MainWindow.setStatusBar(self.statusbar)
        self.pushButton_2.clicked.connect(self.CariData)
        self.pushButton.clicked.connect(self.UpdateData)
        self.pushButton_3.clicked.connect(MainWindow.close)
        self.getDataKategori()

        self.retranslateUi(MainWindow)
        QtCore.QMetaObject.connectSlotsByName(MainWindow)

    def getDataKategori(self):
        # Fixed: Proper static method call
        data = Kategori.select_data()
        print(data)
        self.comboBox.addItems(data)

    def CariData(self):
        id = self.lineEdit.text()
        # Fixed: Proper static method call with correct parameter
        data = Barang.select_data_by_id(id)
        if data:
            nama = data[1]
            stok = data[2]
            harga = data[3]
            kategori = data[4]
            self.lineEdit_2.setText(nama)
            self.lineEdit_3.setText(str(stok))
            self.lineEdit_4.setText(str(harga))
            self.comboBox.setCurrentText(str(kategori))
        else:
            QtWidgets.QMessageBox.warning(
                None, "Peringatan", "Barang dengan ID tersebut tidak ditemukan.")

    def UpdateData(self):
        id_baru = self.lineEdit.text()
        nama_baru = self.lineEdit_2.text()
        stok_baru = self.lineEdit_3.text()
        harga_baru = self.lineEdit_4.text()
        kategori_baru = self.comboBox.currentText()
        barang_baru = Barang(nama_baru, stok_baru, harga_baru, kategori_baru, id_baru) 
        barang_baru.update_data()
        QtWidgets.QMessageBox.information(
            None, "Sukses", "Data barang berhasil diupdate.")

    def retranslateUi(self, MainWindow):
        _translate = QtCore.QCoreApplication.translate
        MainWindow.setWindowTitle(_translate("MainWindow", "MainWindow"))
        self.label_3.setText(_translate("MainWindow", "Nama"))
        self.pushButton.setText(_translate("MainWindow", "EDIT"))
        self.label.setText(_translate("MainWindow", "Edit Data Barang"))
        self.label_2.setText(_translate("MainWindow", "ID"))
        self.label_4.setText(_translate("MainWindow", "Stok"))
        self.label_5.setText(_translate("MainWindow", "Harga"))
        self.label_6.setText(_translate("MainWindow", "Kategori"))
        self.pushButton_2.setText(_translate("MainWindow", "CARI"))
        self.pushButton_3.setText(_translate("MainWindow", "BACK"))


if __name__ == "__main__":
    import sys
    app = QtWidgets.QApplication(sys.argv)
    MainWindow = QtWidgets.QMainWindow()
    ui = Ui_MainWindow()
    ui.setupUi(MainWindow)
    MainWindow.show()
    sys.exit(app.exec_())