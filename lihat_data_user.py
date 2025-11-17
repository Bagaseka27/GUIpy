# -*- coding: utf-8 -*-

from User import User
from PyQt5 import QtCore, QtGui, QtWidgets


class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        MainWindow.setObjectName("MainWindow")
        MainWindow.resize(640, 480)
        self.centralwidget = QtWidgets.QWidget(MainWindow)
        self.centralwidget.setObjectName("centralwidget")
        
        # Label Title
        self.label = QtWidgets.QLabel(self.centralwidget)
        self.label.setGeometry(QtCore.QRect(190, 10, 261, 31))
        font = QtGui.QFont()
        font.setFamily("Times New Roman")
        font.setPointSize(14)
        font.setBold(True)
        font.setWeight(75)
        self.label.setFont(font)
        self.label.setAlignment(QtCore.Qt.AlignCenter)
        self.label.setObjectName("label")
        
        # Table Widget
        self.tableWidget = QtWidgets.QTableWidget(self.centralwidget)
        self.tableWidget.setGeometry(QtCore.QRect(80, 91, 480, 250))
        self.tableWidget.setObjectName("tableWidget")
        self.tableWidget.setColumnCount(3)  # Fixed: Set column count
        self.tableWidget.setHorizontalHeaderLabels(["Nama", "Username", "Level"])
        self.tableWidget.horizontalHeader().setStretchLastSection(True)
        
        # Search Line Edit
        self.lineEdit = QtWidgets.QLineEdit(self.centralwidget)
        self.lineEdit.setGeometry(QtCore.QRect(300, 50, 131, 21))
        self.lineEdit.setObjectName("lineEdit")
        self.lineEdit.setPlaceholderText("Cari nama atau username...")
        
        # Search Button
        self.pushButton = QtWidgets.QPushButton(self.centralwidget)
        self.pushButton.setGeometry(QtCore.QRect(440, 51, 75, 21))
        self.pushButton.setObjectName("pushButton")
        
        # Refresh Button
        self.pushButton_3 = QtWidgets.QPushButton(self.centralwidget)
        self.pushButton_3.setGeometry(QtCore.QRect(525, 51, 75, 21))
        self.pushButton_3.setObjectName("pushButton_3")
        
        # Back Button
        self.pushButton_2 = QtWidgets.QPushButton(self.centralwidget)
        self.pushButton_2.setGeometry(QtCore.QRect(80, 360, 480, 31))
        self.pushButton_2.setObjectName("pushButton_2")
        
        MainWindow.setCentralWidget(self.centralwidget)
        self.menubar = QtWidgets.QMenuBar(MainWindow)
        self.menubar.setGeometry(QtCore.QRect(0, 0, 640, 22))
        self.menubar.setObjectName("menubar")
        MainWindow.setMenuBar(self.menubar)
        self.statusbar = QtWidgets.QStatusBar(MainWindow)
        self.statusbar.setObjectName("statusbar")
        MainWindow.setStatusBar(self.statusbar)
        
        # Fixed: Connected buttons to methods
        self.pushButton.clicked.connect(self.cariData)
        self.pushButton_3.clicked.connect(self.refreshData)
        self.pushButton_2.clicked.connect(MainWindow.close)
        
        # Load initial data
        self.refreshData()

        self.retranslateUi(MainWindow)
        QtCore.QMetaObject.connectSlotsByName(MainWindow)
    
    def refreshData(self):
        """Load all user data into table"""
        try:
            data = User.get_all_data()
            self.populateTable(data)
        except Exception as e:
            QtWidgets.QMessageBox.critical(
                None, "Error", f"Gagal memuat data: {str(e)}")
    
    def cariData(self):
        """Search user data by keyword"""
        keyword = self.lineEdit.text()
        if keyword:
            try:
                data = User.search_data(keyword)
                self.populateTable(data)
                if not data:
                    QtWidgets.QMessageBox.information(
                        None, "Info", "Data tidak ditemukan.")
            except Exception as e:
                QtWidgets.QMessageBox.critical(
                    None, "Error", f"Gagal mencari data: {str(e)}")
        else:
            self.refreshData()
    
    def populateTable(self, data):
        """Populate table with data"""
        self.tableWidget.setRowCount(0)  # Clear existing rows
        for row_number, row_data in enumerate(data):
            self.tableWidget.insertRow(row_number)
            for column_number, cell_data in enumerate(row_data):
                item = QtWidgets.QTableWidgetItem(str(cell_data))
                self.tableWidget.setItem(row_number, column_number, item)

    def retranslateUi(self, MainWindow):
        _translate = QtCore.QCoreApplication.translate
        MainWindow.setWindowTitle(_translate("MainWindow", "Lihat Data User"))
        self.label.setText(_translate("MainWindow", "DATA USER"))
        self.pushButton.setText(_translate("MainWindow", "CARI"))
        self.pushButton_3.setText(_translate("MainWindow", "REFRESH"))
        self.pushButton_2.setText(_translate("MainWindow", "BACK"))


if __name__ == "__main__":
    import sys
    app = QtWidgets.QApplication(sys.argv)
    MainWindow = QtWidgets.QMainWindow()
    ui = Ui_MainWindow()
    ui.setupUi(MainWindow)
    MainWindow.show()
    sys.exit(app.exec_())