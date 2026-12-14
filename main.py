from PySide6.QtCore import (QCoreApplication, QDate, QDateTime, QLocale, QSettings,
    QMetaObject, QObject, QPoint, QRect, QStandardPaths, QFile, QIODevice,
    QSize, QTime, QUrl, Qt)
from PySide6.QtGui import (QAction, QBrush, QColor, QConicalGradient,
    QCursor, QFont, QFontDatabase, QGradient, QDesktopServices,
    QIcon, QImage, QKeySequence, QLinearGradient, QPageSize, QPdfWriter, QTextDocument,
    QPainter, QPalette, QPixmap, QRadialGradient,
    QTransform)
from PySide6.QtWidgets import (QApplication, QFrame, QGridLayout, QLabel, QPlainTextEdit,
    QHBoxLayout, QLineEdit, QMainWindow, QMenu, QMenuBar, QScrollArea, QFileDialog, QColorDialog,
    QSizePolicy, QSpacerItem, QStatusBar, QWidget, QPushButton, QDialog,
    QDialogButtonBox, QVBoxLayout, QListWidget, QListWidgetItem)

import json
import html
import copy
import zipfile
import tempfile
import sys
from pathlib import Path
from PySide6.QtWidgets import (
    QApplication, QMainWindow, QGridLayout, QSpacerItem, QSizePolicy
)

with (Path(__file__).resolve().parent / "file_paths.json").open(
    "r", encoding="utf-8"
) as f:
    CARD_TYPES = json.load(f)

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        if not MainWindow.objectName():
            MainWindow.setObjectName(u"MainWindow")
        MainWindow.resize(800, 600)
        palette = QPalette() #30466e
        brush = QBrush(QColor(0, 0, 0, 255))
        brush.setStyle(Qt.BrushStyle.SolidPattern)
        palette.setBrush(QPalette.ColorGroup.Active, QPalette.ColorRole.WindowText, brush)
        brush1 = QBrush(QColor(158, 168, 173, 255))
        brush1.setStyle(Qt.BrushStyle.SolidPattern)
        palette.setBrush(QPalette.ColorGroup.Active, QPalette.ColorRole.Button, brush1)
        brush2 = QBrush(QColor(237, 249, 255, 255))
        brush2.setStyle(Qt.BrushStyle.SolidPattern)
        palette.setBrush(QPalette.ColorGroup.Active, QPalette.ColorRole.Light, brush2)
        brush3 = QBrush(QColor(197, 208, 214, 255))
        brush3.setStyle(Qt.BrushStyle.SolidPattern)
        palette.setBrush(QPalette.ColorGroup.Active, QPalette.ColorRole.Midlight, brush3)
        brush4 = QBrush(QColor(79, 84, 86, 255))
        brush4.setStyle(Qt.BrushStyle.SolidPattern)
        palette.setBrush(QPalette.ColorGroup.Active, QPalette.ColorRole.Dark, brush4)
        brush5 = QBrush(QColor(105, 112, 115, 255))
        brush5.setStyle(Qt.BrushStyle.SolidPattern)
        palette.setBrush(QPalette.ColorGroup.Active, QPalette.ColorRole.Mid, brush5)
        palette.setBrush(QPalette.ColorGroup.Active, QPalette.ColorRole.Text, brush)
        brush6 = QBrush(QColor(255, 255, 255, 255))
        brush6.setStyle(Qt.BrushStyle.SolidPattern)
        palette.setBrush(QPalette.ColorGroup.Active, QPalette.ColorRole.BrightText, brush6)
        palette.setBrush(QPalette.ColorGroup.Active, QPalette.ColorRole.ButtonText, brush)
        palette.setBrush(QPalette.ColorGroup.Active, QPalette.ColorRole.Base, brush6)
        palette.setBrush(QPalette.ColorGroup.Active, QPalette.ColorRole.Window, brush1)
        palette.setBrush(QPalette.ColorGroup.Active, QPalette.ColorRole.Shadow, brush)
        brush7 = QBrush(QColor(206, 211, 214, 255))
        brush7.setStyle(Qt.BrushStyle.SolidPattern)
        palette.setBrush(QPalette.ColorGroup.Active, QPalette.ColorRole.AlternateBase, brush7)
        brush8 = QBrush(QColor(255, 255, 220, 255))
        brush8.setStyle(Qt.BrushStyle.SolidPattern)
        palette.setBrush(QPalette.ColorGroup.Active, QPalette.ColorRole.ToolTipBase, brush8)
        palette.setBrush(QPalette.ColorGroup.Active, QPalette.ColorRole.ToolTipText, brush)
        brush9 = QBrush(QColor(0, 0, 0, 127))
        brush9.setStyle(Qt.BrushStyle.SolidPattern)
#if QT_VERSION >= QT_VERSION_CHECK(5, 12, 0)
        palette.setBrush(QPalette.ColorGroup.Active, QPalette.ColorRole.PlaceholderText, brush9)
#endif
#if QT_VERSION >= QT_VERSION_CHECK(6, 6, 0)
        palette.setBrush(QPalette.ColorGroup.Active, QPalette.ColorRole.Accent, brush6)
#endif
        palette.setBrush(QPalette.ColorGroup.Inactive, QPalette.ColorRole.WindowText, brush)
        palette.setBrush(QPalette.ColorGroup.Inactive, QPalette.ColorRole.Button, brush1)
        palette.setBrush(QPalette.ColorGroup.Inactive, QPalette.ColorRole.Light, brush2)
        palette.setBrush(QPalette.ColorGroup.Inactive, QPalette.ColorRole.Midlight, brush3)
        palette.setBrush(QPalette.ColorGroup.Inactive, QPalette.ColorRole.Dark, brush4)
        palette.setBrush(QPalette.ColorGroup.Inactive, QPalette.ColorRole.Mid, brush5)
        palette.setBrush(QPalette.ColorGroup.Inactive, QPalette.ColorRole.Text, brush)
        palette.setBrush(QPalette.ColorGroup.Inactive, QPalette.ColorRole.BrightText, brush6)
        palette.setBrush(QPalette.ColorGroup.Inactive, QPalette.ColorRole.ButtonText, brush)
        palette.setBrush(QPalette.ColorGroup.Inactive, QPalette.ColorRole.Base, brush6)
        palette.setBrush(QPalette.ColorGroup.Inactive, QPalette.ColorRole.Window, brush1)
        palette.setBrush(QPalette.ColorGroup.Inactive, QPalette.ColorRole.Shadow, brush)
        palette.setBrush(QPalette.ColorGroup.Inactive, QPalette.ColorRole.AlternateBase, brush7)
        palette.setBrush(QPalette.ColorGroup.Inactive, QPalette.ColorRole.ToolTipBase, brush8)
        palette.setBrush(QPalette.ColorGroup.Inactive, QPalette.ColorRole.ToolTipText, brush)
#if QT_VERSION >= QT_VERSION_CHECK(5, 12, 0)
        palette.setBrush(QPalette.ColorGroup.Inactive, QPalette.ColorRole.PlaceholderText, brush9)
#endif
#if QT_VERSION >= QT_VERSION_CHECK(6, 6, 0)
        palette.setBrush(QPalette.ColorGroup.Inactive, QPalette.ColorRole.Accent, brush6)
#endif
        palette.setBrush(QPalette.ColorGroup.Disabled, QPalette.ColorRole.WindowText, brush4)
        palette.setBrush(QPalette.ColorGroup.Disabled, QPalette.ColorRole.Button, brush1)
        palette.setBrush(QPalette.ColorGroup.Disabled, QPalette.ColorRole.Light, brush2)
        palette.setBrush(QPalette.ColorGroup.Disabled, QPalette.ColorRole.Midlight, brush3)
        palette.setBrush(QPalette.ColorGroup.Disabled, QPalette.ColorRole.Dark, brush4)
        palette.setBrush(QPalette.ColorGroup.Disabled, QPalette.ColorRole.Mid, brush5)
        palette.setBrush(QPalette.ColorGroup.Disabled, QPalette.ColorRole.Text, brush4)
        palette.setBrush(QPalette.ColorGroup.Disabled, QPalette.ColorRole.BrightText, brush6)
        palette.setBrush(QPalette.ColorGroup.Disabled, QPalette.ColorRole.ButtonText, brush4)
        palette.setBrush(QPalette.ColorGroup.Disabled, QPalette.ColorRole.Base, brush1)
        palette.setBrush(QPalette.ColorGroup.Disabled, QPalette.ColorRole.Window, brush1)
        palette.setBrush(QPalette.ColorGroup.Disabled, QPalette.ColorRole.Shadow, brush)
        palette.setBrush(QPalette.ColorGroup.Disabled, QPalette.ColorRole.AlternateBase, brush1)
        palette.setBrush(QPalette.ColorGroup.Disabled, QPalette.ColorRole.ToolTipBase, brush8)
        palette.setBrush(QPalette.ColorGroup.Disabled, QPalette.ColorRole.ToolTipText, brush)
        brush10 = QBrush(QColor(79, 84, 86, 127))
        brush10.setStyle(Qt.BrushStyle.SolidPattern)
#if QT_VERSION >= QT_VERSION_CHECK(5, 12, 0)
        palette.setBrush(QPalette.ColorGroup.Disabled, QPalette.ColorRole.PlaceholderText, brush10)
#endif
        brush11 = QBrush(QColor(205, 218, 225, 255))
        brush11.setStyle(Qt.BrushStyle.SolidPattern)
#if QT_VERSION >= QT_VERSION_CHECK(6, 6, 0)
        palette.setBrush(QPalette.ColorGroup.Disabled, QPalette.ColorRole.Accent, brush11)
#endif
        MainWindow.setPalette(palette)
        self.actionLoad = QAction(MainWindow)
        self.actionLoad.setObjectName(u"actionLoad")
        self.actionNew = QAction(MainWindow)
        self.actionNew.setObjectName(u"actionNew")
        self.actionSave = QAction(MainWindow)
        self.actionSave.setObjectName(u"actionSave")
        self.actionExport = QAction(MainWindow)
        self.actionExport.setObjectName(u"actionExport")
        self.actionPDF = QAction(MainWindow)
        self.actionPDF.setObjectName(u"actionPDF")
        self.actionImport = QAction(MainWindow)
        self.actionImport.setObjectName(u"actionImport")
        self.actionExit = QAction(MainWindow)
        self.actionExit.setObjectName(u"actionExit")
        self.actionProject_Name = QAction(MainWindow)
        self.actionProject_Name.setObjectName(u"actionProject_Name")
        self.actionNew_Field = QAction(MainWindow)
        self.actionNew_Field.setObjectName(u"actionNew_Field")
        self.actionTo_PDF = QAction(MainWindow)
        self.actionTo_PDF.setObjectName(u"actionTo_PDF")
        self.actionCustom_Field = QAction(MainWindow)
        self.actionCustom_Field.setObjectName(u"actionCustom_Field")
        self.actionUndo = QAction(MainWindow)
        self.actionUndo.setObjectName(u"actionUndo")
        self.actionRedo = QAction(MainWindow)
        self.actionRedo.setObjectName(u"actionRedo")
        self.actionSaveAs = QAction(MainWindow)
        self.actionSaveAs.setObjectName(u"actionSaveAs")
        self.centralwidget = QWidget(MainWindow)
        self.centralwidget.setObjectName(u"centralwidget")
        self.gridLayout = QGridLayout(self.centralwidget)
        self.gridLayout.setObjectName(u"gridLayout")
        self.scrollArea = QScrollArea(self.centralwidget)
        self.scrollArea.setObjectName(u"scrollArea")
        self.scrollArea.setAutoFillBackground(False)
        self.scrollArea.setFrameShape(QFrame.Shape.NoFrame)
        self.scrollArea.setWidgetResizable(True)
        self.scrollAreaWidgetContents = QWidget()
        self.scrollAreaWidgetContents.setObjectName(u"scrollAreaWidgetContents")
        self.gridLayout_2 = QGridLayout(self.scrollAreaWidgetContents)
        self.gridLayout_2.setObjectName(u"gridLayout_2")

        self.verticalSpacer = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)
        self.gridLayout_2.addItem(self.verticalSpacer, 999, 0, 1, 1)

        font = QFont()
        font.setPointSize(12)
        font.setBold(True)

        self.frame_hello = QFrame(self.scrollAreaWidgetContents)
        self.frame_hello.setObjectName(u"frame_hello")
        self.frame_hello.setMinimumHeight(100)
        self.frame_hello.setSizePolicy(
            QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Preferred
        )
        self.frame_hello.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_hello.setAutoFillBackground(True)
        self.frame_hello.setStyleSheet("background: #bfc4c7; border-radius: 8px")
        self.frame_hello.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout = QVBoxLayout(self.frame_hello)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.verticalLayout.setContentsMargins(15, 0, 15, 0)
        self.label_hello = QLabel(self.frame_hello)
        self.label_hello.setObjectName(u"label_hello")
        self.label_hello.setFont(font)
        self.label_hello.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.verticalLayout.addWidget(self.label_hello)

        self.horizontalLayout = QHBoxLayout()
        self.horizontalLayout.setObjectName("horizontalLayout")
        self.horizontalLayout.setContentsMargins(0, 0, 0, 0)
        self.horizontalLayout.setSpacing(8)  # gap between the two buttons

        self.pushButton_load = QPushButton(self.frame_hello)
        self.pushButton_load.setObjectName("pushButton_load")
        self.pushButton_load.setFont(font)
        self.pushButton_load.setSizePolicy(
        QSizePolicy.Policy.Ignored, QSizePolicy.Policy.Fixed
        )
        self.pushButton_load.setStyleSheet("""
                QPushButton {
                        text-align: c
                        enter;
                        color: white;
                        background-color: #9ea8ad;
                        border-radius: 8px;
                }
                QPushButton:hover { background-color: #b7c2c7; }
        """)

        self.pushButton_new = QPushButton(self.frame_hello)
        self.pushButton_new.setObjectName("pushButton_new")
        self.pushButton_new.setFont(font)
        self.pushButton_new.setSizePolicy(
        QSizePolicy.Policy.Ignored, QSizePolicy.Policy.Fixed
        )
        self.pushButton_new.setStyleSheet("""
                QPushButton {
                        text-align: center;
                        color: white;
                        background-color: #9ea8ad;
                        border-radius: 8px;
                }
                QPushButton:hover { background-color: #b7c2c7; }
        """)

        self.horizontalLayout.addWidget(self.pushButton_load, 1)
        self.horizontalLayout.addWidget(self.pushButton_new, 1)
        self.horizontalLayout.addStretch()


        self.verticalLayout.addLayout(self.horizontalLayout)

        self.helloDes_label = QLabel(self.frame_hello)
        self.helloDes_label.setObjectName(u"helloDes_label")
        self.helloDes_label.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.verticalLayout.addWidget(self.helloDes_label)


        self.gridLayout_2.addWidget(self.frame_hello, 0, 0, 1, 1)

        self.scrollArea.setWidget(self.scrollAreaWidgetContents)

        self.gridLayout.addWidget(self.scrollArea, 0, 0, 1, 1)

        MainWindow.setCentralWidget(self.centralwidget)

        menuFont = QFont()
        menuFont.setPointSize(9)
        menuFont.setBold(True)

        self.menubar = QMenuBar(MainWindow)
        self.menubar.setObjectName(u"menubar")
        self.menubar.setGeometry(QRect(0, 0, 800, 33))
        self.menubar.setStyleSheet("background: #99a3a8")
        self.menubar.setFont(menuFont)
        self.menuFile = QMenu(self.menubar)
        self.menuFile.setObjectName(u"menuFile")
        self.menuFile.setToolTipsVisible(True)
        self.menuEdit = QMenu(self.menubar)
        self.menuEdit.setObjectName(u"menuEdit")
        MainWindow.setMenuBar(self.menubar)
        self.statusbar = QStatusBar(MainWindow)
        self.statusbar.setObjectName(u"statusbar")
        MainWindow.setStatusBar(self.statusbar)

        self.menubar.addAction(self.menuFile.menuAction())
        self.menubar.addAction(self.menuEdit.menuAction())
        self.menubar.addAction(self.actionNew_Field)
        self.menubar.addAction(self.actionTo_PDF)
        self.menuFile.addAction(self.actionLoad)
        self.menuFile.addAction(self.actionImport)
        self.menuFile.addAction(self.actionNew)
        self.menuFile.addSeparator()
        self.menuFile.addAction(self.actionSave)
        self.menuFile.addAction(self.actionSaveAs)
        self.menuFile.addAction(self.actionExport)
        self.menuFile.addAction(self.actionPDF)
        self.menuFile.addSeparator()
        self.menuFile.addAction(self.actionExit)
        self.menuEdit.addAction(self.actionProject_Name)
        self.menuEdit.addSeparator()
        self.menuEdit.addAction(self.actionNew_Field)
        self.menuEdit.addAction(self.actionCustom_Field)
        self.menuEdit.addSeparator()
        self.menuEdit.addAction(self.actionUndo)
        self.menuEdit.addAction(self.actionRedo)

        self.retranslateUi(MainWindow)

        QMetaObject.connectSlotsByName(MainWindow)
    # setupUi

    def retranslateUi(self, MainWindow):
        MainWindow.setWindowTitle(QCoreApplication.translate("MainWindow", u"Style Sheet", None))
        self.actionLoad.setText(QCoreApplication.translate("MainWindow", u"Load", None))
#if QT_CONFIG(statustip)
#endif // QT_CONFIG(statustip)
        self.actionNew.setText(QCoreApplication.translate("MainWindow", u"New", None))
#if QT_CONFIG(statustip)
#endif // QT_CONFIG(statustip)
#if QT_CONFIG(shortcut)
        self.actionNew.setShortcut(QCoreApplication.translate("MainWindow", u"Ctrl+N", None))
#endif // QT_CONFIG(shortcut)
        self.actionSave.setText(QCoreApplication.translate("MainWindow", u"Save", None))
#if QT_CONFIG(statustip)
#endif // QT_CONFIG(statustip)
#if QT_CONFIG(shortcut)
        self.actionSave.setShortcut(QCoreApplication.translate("MainWindow", u"Ctrl+S", None))
#endif // QT_CONFIG(shortcut)
        self.actionExport.setText(QCoreApplication.translate("MainWindow", u"Export", None))
        self.actionPDF.setText(QCoreApplication.translate("MainWindow", u"To PDF", None))
        self.actionPDF.setToolTip(QCoreApplication.translate("MainWindow", "Create PDF style guide.", None))
        self.actionImport.setText(QCoreApplication.translate("MainWindow", u"Import", None))
        self.actionExit.setText(QCoreApplication.translate("MainWindow", u"Exit", None))
#if QT_CONFIG(statustip)
        
#endif // QT_CONFIG(statustip)
#if QT_CONFIG(shortcut)
        self.actionExit.setShortcut(QCoreApplication.translate("MainWindow", u"Alt+F4", None))
#endif // QT_CONFIG(shortcut)
        self.actionProject_Name.setText(QCoreApplication.translate("MainWindow", u"Project Name", None))
#if QT_CONFIG(statustip)
#endif // QT_CONFIG(statustip)
        self.actionNew_Field.setText(QCoreApplication.translate("MainWindow", u"New Field", None))
        self.actionTo_PDF.setText(QCoreApplication.translate("MainWindow", u"Generate Style Guide", None))
#if QT_CONFIG(statustip)
        self.actionNew_Field.setShortcut(QCoreApplication.translate("MainWindow", u"Ctrl+T", None))
        self.actionCustom_Field.setShortcut(QCoreApplication.translate("MainWindow", u"Ctrl+Shift+T", None))
#endif // QT_CONFIG(statustip)
#if QT_CONFIG(shortcut)
       
#endif // QT_CONFIG(shortcut)
        self.actionCustom_Field.setText(QCoreApplication.translate("MainWindow", u"Custom Field", None))
        self.actionUndo.setText(QCoreApplication.translate("MainWindow", u"Undo", None))
#if QT_CONFIG(statustip)
       
#endif // QT_CONFIG(statustip)
#if QT_CONFIG(shortcut)
        self.actionUndo.setShortcut(QCoreApplication.translate("MainWindow", u"Ctrl+Z", None))
#endif // QT_CONFIG(shortcut)
        self.actionRedo.setText(QCoreApplication.translate("MainWindow", u"Redo", None))
#if QT_CONFIG(statustip)
        
#endif // QT_CONFIG(statustip)
#if QT_CONFIG(shortcut)
        self.actionRedo.setShortcut(QCoreApplication.translate("MainWindow", u"Ctrl+Y", None))
#endif // QT_CONFIG(shortcut)
        self.actionSaveAs.setText(QCoreApplication.translate("MainWindow", u"Save As", None))

      
#endif // QT_CONFIG(statustip)
#if QT_CONFIG(shortcut)
        self.actionSaveAs.setShortcut(QCoreApplication.translate("MainWindow", u"Ctrl+Shift+S", None))
#endif // QT_CONFIG(shortcut)
        self.label_hello.setText(QCoreApplication.translate("MainWindow", u"Hello!", None))
        self.pushButton_load.setText(QCoreApplication.translate("MainWindow", u"Load", None))
        self.pushButton_new.setText(QCoreApplication.translate("MainWindow", u"New Field", None))
        self.helloDes_label.setText(QCoreApplication.translate("MainWindow", u"To create another new field: Ctrl+T or Edit > NewField", None))
        self.menuFile.setTitle(QCoreApplication.translate("MainWindow", u"File", None))
        self.menuEdit.setTitle(QCoreApplication.translate("MainWindow", u"Edit", None))
    # retranslateUi

class CustomChoiceDialog(QDialog):
    def __init__(self, title: str, prompt: str, items: list[str], parent=None):
        super().__init__(parent)
        self.setWindowTitle(title)

        layout = QVBoxLayout(self)
        layout.addWidget(QLabel(prompt))

        self.text_input = QLineEdit(self)
        layout.addWidget(self.text_input)

        self.list_widget = QListWidget(self)
        for text in items:
            item = QListWidgetItem(text)
            item.setFlags(item.flags() | Qt.ItemFlag.ItemIsUserCheckable)
            item.setCheckState(Qt.CheckState.Unchecked)
            self.list_widget.addItem(item)
        layout.addWidget(self.list_widget)

        button_box = QDialogButtonBox(
            QDialogButtonBox.StandardButton.Ok
            | QDialogButtonBox.StandardButton.Cancel
        )
        button_box.accepted.connect(self.accept)
        button_box.rejected.connect(self.reject)
        layout.addWidget(button_box)

        self.ok_button = button_box.button(QDialogButtonBox.StandardButton.Ok)
        self.text_input.textChanged.connect(self._update_ok_state)
        self.list_widget.itemChanged.connect(self._update_ok_state)
        self._update_ok_state()

    def _update_ok_state(self, *_) -> None:
        has_text = bool(self.text_input.text().strip())
        has_checked = bool(self.selected_items())
        self.ok_button.setEnabled(has_text and has_checked)

    def selected_items(self) -> list[str]:
        return [
            self.list_widget.item(i).text()
            for i in range(self.list_widget.count())
            if self.list_widget.item(i).checkState() == Qt.CheckState.Checked
        ]

    def text_value(self) -> str:
        return self.text_input.text().strip()

class TextChoiceDialog(QDialog):
    def __init__(self, title: str, prompt1: str, prompt2: str, parent=None):
        super().__init__(parent)
        self.setWindowTitle(title)

        layout = QVBoxLayout(self)
        layout.addWidget(QLabel(prompt1))

        self.title_input = QLineEdit(self)
        layout.addWidget(self.title_input)

        layout.addWidget(QLabel(prompt2))

        self.text_input = QLineEdit(self)
        layout.addWidget(self.text_input)

        button_box = QDialogButtonBox(
            QDialogButtonBox.StandardButton.Ok
            | QDialogButtonBox.StandardButton.Cancel
        )
        button_box.accepted.connect(self.accept)
        button_box.rejected.connect(self.reject)
        layout.addWidget(button_box)

        self.ok_button = button_box.button(QDialogButtonBox.StandardButton.Ok)
        self.title_input.textChanged.connect(self._update_ok_state)
        self.text_input.textChanged.connect(self._update_ok_state)
        
        self._update_ok_state()

    def _update_ok_state(self, *_) -> None:
        has_title = bool(self.title_input.text().strip())
        has_text = bool(self.text_input.text().strip())
        self.ok_button.setEnabled(has_text and has_title)

    def text_value(self) -> dict[str, str]:
        title = self.title_input.text().strip()
        text = self.text_input.text().strip()
        return {
            "title": title,
            "text": text,
        }

class MultiChoiceDialog(QDialog):

    def __init__(self, title, prompt, items, parent=None):
        super().__init__(parent)
        self.setWindowTitle(title)
        

        layout = QVBoxLayout(self)
        layout.addWidget(QLabel(prompt))

        self.list_widget = QListWidget()
        for text in items:
            item = QListWidgetItem(text)
            item.setFlags(item.flags() | Qt.ItemFlag.ItemIsUserCheckable)
            item.setCheckState(Qt.CheckState.Unchecked)
            self.list_widget.addItem(item)
        layout.addWidget(self.list_widget)

        button_box = QDialogButtonBox(
            QDialogButtonBox.StandardButton.Ok
            | QDialogButtonBox.StandardButton.Cancel
        )
        button_box.accepted.connect(self.accept)
        button_box.rejected.connect(self.reject)
        layout.addWidget(button_box)

        self.ok_button = button_box.button(QDialogButtonBox.StandardButton.Ok)
        self.list_widget.itemChanged.connect(self._update_ok_state)
        self._update_ok_state()

    def _update_ok_state(self, *_) -> None:
        has_checked = bool(self.selected_items())
        self.ok_button.setEnabled(has_checked)

    def selected_items(self):
        return [
                self.list_widget.item(i).text()
                for i in range(self.list_widget.count())
                if self.list_widget.item(i).checkState() == Qt.CheckState.Checked
        ]

class ColorChoiceDialog(QDialog):
    def __init__(self, title: str, prompt: str, parent=None):
        super().__init__(parent)
        self.setWindowTitle(title)
        self.selected_color = QColor()

        layout = QVBoxLayout(self)
        layout.addWidget(QLabel(prompt))

        self.text_input = QLineEdit(self)
        layout.addWidget(self.text_input)

        self.color_button = QPushButton("Choose Color", self)
        self.color_button.clicked.connect(self.choose_color)
        layout.addWidget(self.color_button)

        button_box = QDialogButtonBox(
            QDialogButtonBox.StandardButton.Ok
            | QDialogButtonBox.StandardButton.Cancel
        )
        self.ok_button = button_box.button(QDialogButtonBox.StandardButton.Ok)
        button_box.accepted.connect(self.accept)
        button_box.rejected.connect(self.reject)
        layout.addWidget(button_box)

        self.text_input.textChanged.connect(self.update_ok_button)
        self.update_ok_button()

    def choose_color(self) -> None:
        initial = (
            self.selected_color
            if self.selected_color.isValid()
            else QColor("white")
        )
        color = QColorDialog.getColor(initial, self, "Choose Color")
        if color.isValid():
            self.selected_color = color
            fg = "#000000" if color.lightness() > 128 else "#ffffff"
            hex_color = color.name()
            self.color_button.setText(hex_color)
            self.color_button.setStyleSheet(
                f"background-color: {hex_color}; color: {fg};"
            )
            self.update_ok_button()

    def update_ok_button(self, *_) -> None:
        self.ok_button.setEnabled(
            bool(self.text_input.text().strip())
            and self.selected_color.isValid()
        )

    def text_value(self) -> str:
        return self.text_input.text().strip()

    def color_value(self) -> str | None:
        return (
            self.selected_color.name()
            if self.selected_color.isValid()
            else None
        )

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)
        self.selected_colors = []
        self.selected_texts = []
        self.field_cards = []
        self.update_empty_state()

        self.settings = QSettings("StyleSheet", "StyleSheet")
        self.recent_menu = QMenu("Open Recent", self)
        self.recent_menu.setToolTipsVisible(True)
        self.recent_menu.aboutToShow.connect(self.update_recent_menu)
        self.ui.menuFile.insertMenu(self.ui.actionImport, self.recent_menu)

        self.current_path = None
        self.is_modified = False
        self._loading = False
        self.update_window_title()

        self.ui.actionPDF.triggered.connect(self.exportPdf)
        self.ui.actionTo_PDF.triggered.connect(self.exportPdf)

        self.ui.actionSave.triggered.connect(self.saveFile)
        self.ui.actionSaveAs.triggered.connect(self.saveFileAs)
        self.ui.actionLoad.triggered.connect(self.loadSave)
        self.ui.pushButton_load.clicked.connect(self.loadSave)
        self.ui.actionExport.triggered.connect(self.exportSave)
        self.ui.actionImport.triggered.connect(self.importSave)

        self.ui.actionNew.triggered.connect(self.newProject)
        self.ui.pushButton_new.clicked.connect(self.newFrame)
        self.ui.actionNew_Field.triggered.connect(self.newFrame)
        self.ui.actionCustom_Field.triggered.connect(self.newCustomFrame)
        self.ui.actionExit.triggered.connect(self.close)

    def update_empty_state(self):
        self.ui.frame_hello.setVisible(not self.field_cards)


    def update_window_title(self):
         project_name = f"- {Path(self.current_path).stem}" if self.current_path else "Open project"
         marker = "*" if self.is_modified else ""
         self.setWindowTitle(f"StyleSheet {project_name}{marker}")

    def mark_modified(self):
         if not self._loading:
              self.is_modified = True
              self.update_window_title()

    def newProject(self):
         self.clearCards()
         self.current_path = None
         self.is_modified = True
         self.update_window_title()

    def add_recent(self, path):
         path = str(Path(path).resolve())
         files = self.settings.value("recent_files", [], type=list)
         files = [path] + [p for p in files if p != path]
         self.settings.setValue("recent_files", files[:5])

    def update_recent_menu(self):
         self.recent_menu.clear()
         files = self.settings.value("recent_files", [], type=list)
         files = [p for p in files if p != Path(p).is_file()]

         if not files:
              self.recent_menu.addAction("No recent projects").setEnabled(False)
              return
        
         for path in files:
                action = self.recent_menu.addAction(Path(path).name.replace("&", "&&"))
                action.setToolTip(path)
                action.triggered.connect(lambda _checked=False, p=path: self.loadSave(p))


    def createSave(self) -> dict:
        return {
             "version": 1,
             "fields": [card.data for card in self.field_cards],
        }

    def saveFile(self):
         if not self.current_path:
              self.saveFileAs()
              return

         try:
              with open(self.current_path, "w", encoding="utf-8") as f:
                   json.dump(self.createSave(), f, indent=4)
         except OSError as e:
              self.statusBar().showMessage(f"Save failed: {e}", 5000)
              return

         self.is_modified = False
         self.add_recent(self.current_path)
         self.update_window_title()
         self.statusBar().showMessage(f"Saved {self.current_path}", 3000)


    def saveFileAs(self):
         path, _ = QFileDialog.getSaveFileName(
              self, "Save Project", "", "StyleSheet Project Files (*.stylPro);;All Files (*)"
         )

         if path:
              if not path.lower().endswith(".stylpro"):
                   path += ".stylPro"
              self.current_path = path
              self.is_modified = False
              self.update_window_title()
              self.saveFile()

    def loadSave(self, path=None):
         if not path:
                path, _ = QFileDialog.getOpenFileName(
                        self, "Load Project", "", "StyleSheet Project Files (*.stylPro);;All Files (*)"
                )

                if not path:
                        return

         try:
              with open(path, "r", encoding="utf-8") as f:
                   data = json.load(f)

                   fields = [
                        (
                                field["title"],
                                field["type"],
                                [(item["title"], item["value"]) for item in field["items"]],
                        )
                        for field in data["fields"]
                   ]
         except (OSError, ValueError, KeyError, TypeError) as e:
              self.statusBar().showMessage(f"Load failed: {e}", 5000)
              return

         self.clearCards()
         for title, card_type, items in fields:
              card = self.createCard(title, card_type)
              for item_title, value in items:
                   self.newFieldItem(card, card_type, item_title, value)

         self.current_path = path
         self.add_recent(self.current_path)
         self.is_modified = False
         self.update_window_title()
         self.statusBar().showMessage(f"Loaded {path}", 3000)
         

    def importSave(self): 
        zip_path, _ = QFileDialog.getOpenFileName(
            self, "Import Project", "", "Compressed StylPro Export (*.zip)"
        )
        if not zip_path:
            return

        dest = Path(QStandardPaths.writableLocation(
             QStandardPaths.StandardLocation.AppDataLocation
        )) / "imports"

        try:
             dest.mkdir(parents=True, exist_ok=True)

             name = Path(zip_path).stem

             folder = Path(tempfile.mkdtemp(prefix=f"{name}_", dir=dest))
             with zipfile.ZipFile(zip_path) as zf:
                  zf.extractall(folder)

             manifest = folder / "manifest.json"
             data = json.loads(manifest.read_text(encoding="utf-8"))

             for field in data["fields"]:
                  if field["type"] not in ("Text", "Colors"):
                       for item in field["items"]:
                            if item["value"].startswith("assets/"):
                                 item["value"] = str(folder / "assets" / Path(item["value"]).name)

             project = folder / f"{name}.stylPro"
             project.write_text(json.dumps(data, indent=4), encoding="utf-8")
             manifest.unlink()
        except (OSError, ValueError, KeyError, TypeError, AttributeError,
                RuntimeError, zipfile.BadZipFile) as e:
             self.statusBar().showMessage(f"Import Failed {e}", 5000)
             return
        self.loadSave(str(project))



    def exportSave(self):
      path, _ = QFileDialog.getSaveFileName(
          self,
          "Export Project",
          "",
          "Compressed StylPro Export (*.zip);;All Files (*)",
      )
      if not path:
        return

      if not path.lower().endswith(".zip"):
        path += ".zip"

      manifest = copy.deepcopy(self.createSave())

      FILE_TYPES = {
          "File",
          "Fonts",
          "Image",
          "Images",
          "Logos",
          "Icons",
          "Graphic",
      }

      try:
        with zipfile.ZipFile(path, "w", compression=zipfile.ZIP_DEFLATED) as zf:
          used_names = set()

          for field in manifest.get("fields", []):
            if field.get("type") in FILE_TYPES:
             
              for item in field.get("items", []):
             
                raw_path = item.get("value", "")
                if not raw_path:
                  continue

              
                src_file = Path(raw_path)

                if src_file.is_file():
                  arc_filename = src_file.name
                  counter = 1
                  while arc_filename.lower() in used_names:
                    arc_filename = f"{src_file.stem}_{counter}{src_file.suffix}"
                    counter += 1
                  used_names.add(arc_filename.lower())

                  arc_path = f"assets/{arc_filename}"

                  zf.write(src_file, arcname=arc_path)

                  item["value"] = arc_path
                else:
                  print(f"Warning: Missing asset skipped -> {src_file}")

         
          zf.writestr("manifest.json", json.dumps(manifest, indent=4))

        self.statusBar().showMessage(f"Exported project to {path}", 4000)

      except OSError as e:
        self.statusBar().showMessage(f"Export failed: {e}", 5000)


    def exportPdf(self):
         if not self.current_path:
              self.statusBar().showMessage(f"No Project to Export", 5000)
              return
         
         path, _ = QFileDialog.getSaveFileName(
              self, "Export Style Guide", "", "PDF File (*.pdf)"
         )

         if not path:
              return
         if not path.lower().endswith(".pdf"):
                path += ".pdf"

         doc = QTextDocument()
         name = Path(self.current_path).stem if self.current_path else "Untitled"
         parts = [f"<h1>{html.escape(name)} Style Guide</h1>"]

         cards = []
         for i, field in enumerate(self.createSave()["fields"]):
              start = len(parts)
              parts.append(f"<h2>{html.escape(field['title'])}</h2>")
              for j, item in enumerate(field["items"]):
                   value = item["value"]
                   parts.append(f"<h4>{html.escape(item['title'])}</h4>")

                   type = field["type"]

                   if type == "Colors":
                        c = QColor(value)
                        k = c.toCmyk()
                        channels = (k.cyan(), k.magenta(), k.yellow(), k.black())
                        cmyk = "/".join(str(round(channel * 100 / 255)) for channel in channels)

                        swatch = QImage(260, 60, QImage.Format.Format_RGB32)
                        swatch.fill(c)
                        key = f"swatch_{i}_{j}"
                        doc.addResource(
                                QTextDocument.ResourceType.ImageResource, QUrl(key), swatch
                        )
                        parts.append(
                                f"<p><img src='{key}' width='260' height='60'><br>"
                                f"HEX {c.name().upper()}<br>"
                                f"RGB {c.red()}, {c.green()}, {c.blue()}<br>"
                                f"CMYK {cmyk} (approx.)</p>"
                        )

                   elif type == "Text":
                        parts.append(f"<p>{html.escape(value)}</p>")

                   elif type == "Fonts":
                        font_id = QFontDatabase.addApplicationFont(value)
                        families = QFontDatabase.applicationFontFamilies(font_id)
                        if families:
                             family = html.escape(families[0])
                             parts.append(
                                  f"<p style=\"font-family:'{family}'; font-size:18px;\">"
                                  f"Aa<br>"
                                  f"Bb</p>"
                             )
                        else:
                             parts.append("<p>Font file not found</p>")

                   elif type == "File":
                        parts.append(f"<p>{html.escape(Path(value).name)}</p>")

                   else:
                        image = QImage(value)
                        if image.isNull():
                             parts.append("<p>Image Unavailable</p>")
                             continue
                        key = f"img_{i}_{j}"
                        doc.addResource(
                             QTextDocument.ResourceType.ImageResource, QUrl(key), image
                        )
                        scale = min(1, 260 / image.width(), 200 / image.height())
                        parts.append(
                             f"<p><img src='{key}' width='{int(image.width() * scale)}' "
                             f"height='{int(image.height() * scale)}'></p>"
                        )

              cards.append("".join(parts[start:]))
              del parts[start:]

         parts.append("<table width='100%' cellspacing='0' cellpadding='20'>")
         for n in range(0, len(cards), 2):
                right = cards[n + 1] if n + 1 < len(cards) else ""
                parts.append(
                        f"<tr><td width='50%'>{cards[n]}</td>"
                        f"<td width='50%'>{right}</td></tr>"
                )
         parts.append("</table>")

         file = QFile(path)
         if not file.open(QIODevice.OpenModeFlag.WriteOnly):
              self.statusBar().showMessage(f"PDF failed: {file.errorString()}", 5000)
              return

         writer = QPdfWriter(file)
         writer.setPageSize(QPageSize(QPageSize.PageSizeId.Letter))
         writer.setResolution(96)
         doc.setHtml("".join(parts))
         doc.print_(writer)
         del writer
         file.close()

         self.statusBar().showMessage(f"Saved {path}", 4000)

    def addFile(self, card, card_type):
        if card_type == "Colors":
            dialog = ColorChoiceDialog("Add Color", "Color Title:", self)
            if dialog.exec() == QDialog.DialogCode.Accepted:
                color_entry = {
                    "title": dialog.text_value().strip(),
                    "color": dialog.selected_color,
                }
                self.selected_colors.append(color_entry)
                self.newFieldItem(
                        card, card_type, color_entry["title"], color_entry["color"].name()
                )
                print(
                    f"Added color: {color_entry['title']} "
                    f"({color_entry['color'].name()})"
                )
            return
        elif card_type == "Text":
            dialog = TextChoiceDialog("Add Text Item", "Title:", "Content:", self)
            if dialog.exec() == QDialog.DialogCode.Accepted:
                choice = dialog.text_value()
                entry = {
                        "title": choice["title"],
                        "text": choice["text"],
                }
                self.selected_texts.append(entry)
                self.newFieldItem(
                        card,
                        card_type,
                        entry["title"],
                        entry["text"],
                )
                print(f"Added text: {entry['title']} ({entry['text']})")
            return

        card_type_config = CARD_TYPES[card_type]
        file_paths, _ = QFileDialog.getOpenFileNames(
                card,
                card_type_config["title"],
                "",
                f'{card_type_config["ext"]}All Files (*)',
        )

        if file_paths:
                self.selected_files = file_paths
                
                for path in file_paths:
                    print(f"• {path}")

                    if card_type == "Fonts":
                         title = Path(path).name
                         self.newFieldItem(card, card_type, title, path)

                    elif card_type in ("Logos", "Icons", "Graphic", "Image", "File"):
                         title = Path(path).stem
                         self.newFieldItem(card, card_type, title, path)
                         
        else:
                print("Selection canceled.")

    def clearCards(self):
         for card in self.field_cards:
            self.ui.gridLayout_2.removeWidget(card)
            card.hide()
            card.deleteLater()
         self.field_cards.clear()
         self.update_empty_state()

    def deleteCard(self, card):
         if card not in self.field_cards:
                return

         self.ui.gridLayout_2.removeWidget(card)
         self.field_cards.remove(card)
         card.deleteLater()

         for index, remaining_card in enumerate(self.field_cards):
              self.ui.gridLayout_2.addWidget(
                   remaining_card, index // 2, index % 2
              )
         self.update_empty_state()
         self.mark_modified()

    def deleteItem(self, card, item_data, item_layout):
         item_index = next(
              (i for i, existing in enumerate(card.data["items"]) if existing is item_data),
              None,
         )
         if item_index is None:
              return

         card.data["items"].pop(item_index)

         for i in range(card.values_layout.count()):
              if card.values_layout.itemAt(i).layout() is item_layout:
                   card.values_layout.takeAt(i)
                   break

         self._deleteLayoutContents(item_layout)
         item_layout.deleteLater()
         self.mark_modified()

    def _deleteLayoutContents(self, layout):
         while layout.count():
              item = layout.takeAt(0)
              if item.widget() is not None:
                   item.widget().deleteLater()
              elif item.layout() is not None:
                   self._deleteLayoutContents(item.layout())
                   item.layout().deleteLater()

    def createCard(self, title, card_type):
        parent = self.ui.scrollAreaWidgetContents
        layout = self.ui.gridLayout_2

        card = QFrame(parent)
        card.setMinimumHeight(100)
        card.setSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Preferred)
        card.setFrameShape(QFrame.Shape.StyledPanel)
        card.setFrameShadow(QFrame.Shadow.Raised)
        card.setStyleSheet("background: #bfc4c7; border-radius: 8px;")

        row = QHBoxLayout()
        row.setObjectName("colorRow")
        row.setContentsMargins(0, 0, 0, 0)
        row.setSpacing(0)

        title = QLabel(str(title), card)
        title.setMinimumWidth(0)
        title_font = QFont()
        title_font.setPointSize(12)
        title_font.setBold(True)
        title.setFont(title_font)

        row.addWidget(title, 1)

        edit = QPushButton("", card)
        edit.setIcon(QIcon.fromTheme(QIcon.ThemeIcon.EditDelete))
        edit.setIconSize(QSize(16, 16))
        edit.setSizePolicy(
                QSizePolicy.Policy.Fixed, QSizePolicy.Policy.Expanding
        )
        edit.setCursor(Qt.CursorShape.PointingHandCursor)
        edit.setStyleSheet("""
        QPushButton {
                color: #1f2933;
                border: none;
                padding: 8px;
        }
        QPushButton:hover {
                background-color: #b7c2c7;
        }
        QPushButton:pressed {
                background-color: #9aa7ad;
        }
        """)
        edit.clicked.connect(lambda _checked=False: self.deleteCard(card))

        row.addWidget(edit)

        add = QPushButton("Add", card)
        add.setFixedHeight(26)
        add.setSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Fixed)
        add.setFont(title_font)
        add.setStyleSheet("""
        QPushButton {
                text-align: center;
                color: white;
                background-color: #9ea8ad;
                border-top-left-radius: 0px;
                border-top-right-radius: 0px;
                border-bottom-left-radius: 8px;
                border-bottom-right-radius: 8px;
        }
        QPushButton:hover { background-color: #b7c2c7; }
        """)
        add.clicked.connect(lambda _checked=False: self.addFile(card, card_type))

        button_row = QHBoxLayout()
        button_row.setContentsMargins(0, 0, 0, 0)
        button_row.addWidget(add)

        card_layout = QVBoxLayout(card)
        card_layout.setContentsMargins(10, 10, 10, 10)
        card_layout.addLayout(row)
        card_layout.setSpacing(0)
        card.items_widget = QFrame(card)
        card.items_widget.setStyleSheet(
            "background-color: #9ea8ad; border-top-left-radius: 8px; "
            "border-top-right-radius: 8px; border-bottom-left-radius: 0px; "
            "border-bottom-right-radius: 0px;"
        )
        card.values_layout = QVBoxLayout(card.items_widget)
        card.values_layout.setContentsMargins(10, 4, 10, 4)
        card.values_layout.setSpacing(8)
        card_layout.addWidget(card.items_widget)
        card_layout.addLayout(button_row)
        card.data = {"title": title.text(), "type": card_type, "items": []}


        # next free slot in a 2-column grid
        n = len(self.field_cards)
        layout.addWidget(card, n // 2, n % 2)
        self.field_cards.append(card)
        self.update_empty_state()
        self.mark_modified()
        return card

    def newFrame(self):

        options = ["Fonts", "Colors", "Logos", "Icons", "Graphic"]

        dialog = MultiChoiceDialog(
            "Select Field Type", "Choose Field Type:", options, self
        )

        if dialog.exec() == QDialog.DialogCode.Accepted:
            chosen = dialog.selected_items()
           
            if not chosen:
                return
        else:
            return


        for card_type in chosen:
             self.createCard(card_type, card_type)

    def newCustomFrame(self):
        

        options = ["Image", "Text", "File"]

        dialog = CustomChoiceDialog(
                "Create Custom Field", "Choose Field Title:", options, self
        )

        if dialog.exec() == QDialog.DialogCode.Accepted:
                title = dialog.text_value()
                chosen = dialog.selected_items()

                if not chosen or not title:
                        return
        else:
                return


        self.createCard(title, chosen[0])

    def newFieldItem(self, card, type, title, value):
        item_data = {"title": str(title), "value": str(value)}
        card.data["items"].append(item_data)

        column = QVBoxLayout()
        column.setObjectName("verticalLayout")
        column.setContentsMargins(0, 0, 0, 0)
        column.setSpacing(0)

        font = QFont()
        font.setPointSize(10)
        font.setItalic(True)

        row = QHBoxLayout()
        row.setObjectName("colorRow")
        row.setContentsMargins(0, 0, 0, 0)
        row.setSpacing(0)

        title_label = QLabel(str(title), card.items_widget)
        title_label.setMinimumWidth(0)
        title_label.setToolTip(str(value))
        title_label.setFont(font)
        title_label.setStyleSheet("padding-left: 4px;")
       
        row.addWidget(title_label, 1)
        
        edit = QPushButton("", card)
        edit.setIcon(QIcon.fromTheme(QIcon.ThemeIcon.EditDelete))
        edit.setIconSize(QSize(12, 12))
        edit.setSizePolicy(
                QSizePolicy.Policy.Fixed, QSizePolicy.Policy.Expanding
        )
        edit.setCursor(Qt.CursorShape.PointingHandCursor)
        edit.setStyleSheet("""
        QPushButton {
                color: #1f2933;
               
                border: none;
                padding: 8px;
        }
        QPushButton:hover {
                background-color: #b7c2c7;
        }
        QPushButton:pressed {
                background-color: #9aa7ad;
        }
        """)
        edit.clicked.connect(
        lambda _checked=False, c=card, data=item_data, item_layout=column:
                self.deleteItem(c, data, item_layout)
        )

        row.addWidget(edit)
        column.addLayout(row)
        

        if type == "Colors":
                color = QColor(str(value))
                if not color.isValid():
                        self.statusBar().showMessage("Invalid color selected", 5000)
                        return

                row = QHBoxLayout()
                row.setObjectName("colorRow")
                row.setContentsMargins(0, 0, 0, 0)
                row.setSpacing(0)
                
                text_color = "#000000" if color.lightness() > 128 else "#ffffff"
                color_label = QLabel(color.name(), card.items_widget)
                color_label.setStyleSheet(
                        f"background-color: {color.name()}; color: {text_color}; padding: 8px; border-top-left-radius: 8px; border-top-right-radius: 0; border-bottom-left-radius: 8px; border-bottom-right-radius: 0;"
                )
                row.addWidget(color_label, 1)

                copy = QPushButton("", card.items_widget)
                copy.setIcon(QIcon.fromTheme(QIcon.ThemeIcon.EditCopy))
                copy.setIconSize(QSize(16, 16))
                copy.setCursor(Qt.CursorShape.PointingHandCursor)
                copy.setStyleSheet("""
                QPushButton {
                        color: #1f2933;
                        background-color: #bfc4c7;
                        border: none;
                        border-top-left-radius: 0; border-top-right-radius: 8px; border-bottom-left-radius: 0; border-bottom-right-radius: 8px;
                        padding: 8px;
                }
                QPushButton:hover {
                        background-color: #b7c2c7;
                }
                QPushButton:pressed {
                        background-color: #9aa7ad;
                }
                """)
                copy.clicked.connect(
                     lambda _checked=False, hexCode = color.name(): (
                        QApplication.clipboard().setText(f"{hexCode}"),
                        self.statusBar().showMessage(f"Copied {hexCode}", 3000)
                     )
                )
                row.addWidget(copy)

                column.addLayout(row)

        elif type == "Fonts":
                font_id = QFontDatabase.addApplicationFont(str(value))

                if font_id == -1:
                     self.statusBar().showMessage(f"Could not load font: {value}", 5000)
                     return

                families = QFontDatabase.applicationFontFamilies(font_id)
                if not families:
                     return

                font_row = QWidget(card.items_widget)
                font_row.setSizePolicy(
                        QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Maximum
                )
                row = QHBoxLayout(font_row)
                row.setObjectName("colorRow")
                row.setContentsMargins(0, 0, 0, 0)
                row.setSpacing(0)

                previewFont = QFont(families[0])
                previewFont.setPointSize(12)

                font_label = QLabel(
                        "The quick brown fox jumps over the lazy dog", font_row
                )
                font_label.setFont(previewFont)
                font_label.setWordWrap(True)
                font_label.setAutoFillBackground(True)
                font_label.setSizePolicy(
                        QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Preferred
                )
                font_label.setObjectName("fontPreviewLabel")
                font_label.setStyleSheet("""
                QLabel#fontPreviewLabel {
                        background-color: #bfc4c7;
                        color: white;
                        padding: 8px;
                        border-top-left-radius: 8px;
                        border-top-right-radius: 0;
                        border-bottom-left-radius: 8px;
                        border-bottom-right-radius: 0;
                }
                """)
                row.addWidget(font_label, 1)

                copy = QPushButton("", font_row)
                copy.setIcon(QIcon.fromTheme(QIcon.ThemeIcon.FolderOpen))
                copy.setIconSize(QSize(16, 16))
                copy.setSizePolicy(
                        QSizePolicy.Policy.Fixed, QSizePolicy.Policy.Expanding
                )
                copy.setCursor(Qt.CursorShape.PointingHandCursor)
                copy.setStyleSheet("""
                QPushButton {
                        color: #1f2933;
                        background-color: #bfc4c7;
                        border: none;
                        border-top-left-radius: 0; border-top-right-radius: 8px; border-bottom-left-radius: 0; border-bottom-right-radius: 8px;
                        padding: 8px;
                }
                QPushButton:hover {
                        background-color: #b7c2c7;
                }
                QPushButton:pressed {
                        background-color: #9aa7ad;
                }
                """)
                def copy_clicked(
                        _checked: bool = False, raw_path: str = str(value)
                ) -> None:
                        if QApplication.keyboardModifiers() & Qt.KeyboardModifier.ShiftModifier:
                                path = Path(raw_path).expanduser().resolve()
                                folder = path if path.is_dir() else path.parent
                                QDesktopServices.openUrl(
                                        QUrl.fromLocalFile(str(folder))
                                )
                        else:
                                QDesktopServices.openUrl(
                                        QUrl.fromLocalFile(raw_path)
                                )

                copy.clicked.connect(copy_clicked)
                
                row.addWidget(copy)
                column.addWidget(font_row)

        elif type == "Text":

                font_row = QWidget(card.items_widget)
                font_row.setSizePolicy(
                        QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Maximum
                )
                row = QHBoxLayout(font_row)
                row.setObjectName("colorRow")
                row.setContentsMargins(0, 0, 0, 0)
                row.setSpacing(0)

                previewFont = QFont()
                previewFont.setPointSize(12)

                text_label = QLabel(
                        value, font_row
                )
                text_label.setFont(previewFont)
                text_label.setWordWrap(True)
                text_label.setAutoFillBackground(True)
                text_label.setSizePolicy(
                        QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Preferred
                )
                text_label.setObjectName("fontPreviewLabel")
                text_label.setStyleSheet("""
                QLabel#fontPreviewLabel {
                        background-color: #bfc4c7;
                        color: white;
                        padding: 8px;
                        border-top-left-radius: 8px;
                        border-top-right-radius: 0;
                        border-bottom-left-radius: 8px;
                        border-bottom-right-radius: 0;
                }
                """)
                row.addWidget(text_label, 1)

                copy = QPushButton("", font_row)
                copy.setIcon(QIcon.fromTheme(QIcon.ThemeIcon.EditCopy))
                copy.setIconSize(QSize(16, 16))
                copy.setSizePolicy(
                        QSizePolicy.Policy.Fixed, QSizePolicy.Policy.Expanding
                )
                copy.setCursor(Qt.CursorShape.PointingHandCursor)
                copy.setStyleSheet("""
                QPushButton {
                        color: #1f2933;
                        background-color: #bfc4c7;
                        border: none;
                        border-top-left-radius: 0; border-top-right-radius: 8px; border-bottom-left-radius: 0; border-bottom-right-radius: 8px;
                        padding: 8px;
                }
                QPushButton:hover {
                        background-color: #b7c2c7;
                }
                QPushButton:pressed {
                        background-color: #9aa7ad;
                }
                """)
                copy.clicked.connect(
                        lambda _checked=False: (
                        QApplication.clipboard().setText(f"{value}"),
                        self.statusBar().showMessage(f"Copied {value}", 3000)
                        )
                )
                
                row.addWidget(copy)
                column.addWidget(font_row)

        elif type == "File":
                     
                row = QHBoxLayout()
                row.setObjectName("colorRow")
                row.setContentsMargins(0, 0, 0, 0)
                row.setSpacing(0)

                font = QFont()
                font.setPointSize(12)

                preview = QLabel(str(value), card.items_widget)
                preview.setFont(font)
                preview.setSizePolicy(
                        QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Preferred
                )
                preview.setObjectName("imagePreviewLabel")
                preview.setStyleSheet("""
                QLabel#imagePreviewLabel {
                        background-color: #bfc4c7;
                        color: white;
                        padding: 8px;
                        border-top-left-radius: 8px;
                        border-top-right-radius: 0;
                        border-bottom-left-radius: 8px;
                        border-bottom-right-radius: 0;
                }
                """)      
                row.addWidget(preview)

                copy = QPushButton("", card.items_widget)
                copy.setIcon(QIcon.fromTheme(QIcon.ThemeIcon.FolderOpen))
                copy.setIconSize(QSize(16, 16))
                copy.setSizePolicy(QSizePolicy.Policy.Fixed, QSizePolicy.Policy.Expanding)
                copy.setCursor(Qt.CursorShape.PointingHandCursor)
                copy.setStyleSheet("""
                QPushButton {
                        color: #1f2933;
                        background-color: #bfc4c7;
                        border: none;
                        border-top-left-radius: 0; border-top-right-radius: 8px; border-bottom-left-radius: 0; border-bottom-right-radius: 8px;
                        padding: 8px;
                }
                QPushButton:hover {
                        background-color: #b7c2c7;
                }
                QPushButton:pressed {
                        background-color: #9aa7ad;
                }
                """)

                def open_folder(raw_path: str) -> None:
                        path = Path(raw_path).expanduser().resolve()
                        folder = path if path.is_dir() else path.parent
                        QDesktopServices.openUrl(QUrl.fromLocalFile(str(folder)))

                copy.clicked.connect(lambda _checked=False, p=str(value): open_folder(p))


                row.addWidget(copy)
                column.addLayout(row)
                
                
        elif type in ("Logos", "Icons", "Graphic", "Image"):
                row = QHBoxLayout()
                row.setObjectName("colorRow")
                row.setContentsMargins(0, 0, 0, 0)
                row.setSpacing(0)

                preview = QLabel(card.items_widget)
                preview.setAlignment(Qt.AlignmentFlag.AlignCenter)
                preview.setMinimumHeight(120)
                preview.setMinimumWidth(0)
                preview.setObjectName("imagePreviewLabel")
                preview.setStyleSheet("""
                QLabel#imagePreviewLabel {
                        background-color: #bfc4c7;
                        color: white;
                        padding: 8px;
                        border-top-left-radius: 8px;
                        border-top-right-radius: 0;
                        border-bottom-left-radius: 8px;
                        border-bottom-right-radius: 0;
                }
                """)

                pixmap = QPixmap(str(value))
                if pixmap.isNull():
                     preview.setText("Preview Unavailable")
                     preview.setToolTip(str(value))
                else:
                     preview.setPixmap(
                          pixmap.scaled(
                               preview.size(),
                               Qt.AspectRatioMode.KeepAspectRatio,
                               Qt.TransformationMode.SmoothTransformation,
                          )
                     )
                row.addWidget(preview)

                copy = QPushButton("", card.items_widget)
                copy.setIcon(QIcon.fromTheme(QIcon.ThemeIcon.FolderOpen))
                copy.setIconSize(QSize(16, 16))
                copy.setSizePolicy(QSizePolicy.Policy.Fixed, QSizePolicy.Policy.Expanding)
                copy.setCursor(Qt.CursorShape.PointingHandCursor)
                copy.setStyleSheet("""
                QPushButton {
                        color: #1f2933;
                        background-color: #bfc4c7;
                        border: none;
                        border-top-left-radius: 0; border-top-right-radius: 8px; border-bottom-left-radius: 0; border-bottom-right-radius: 8px;
                        padding: 8px;
                }
                QPushButton:hover {
                        background-color: #b7c2c7;
                }
                QPushButton:pressed {
                        background-color: #9aa7ad;
                }
                """)

                def copy_clicked(
                        _checked: bool = False, raw_path: str = str(value)
                ) -> None:
                        if QApplication.keyboardModifiers() & Qt.KeyboardModifier.ShiftModifier:
                                path = Path(raw_path).expanduser().resolve()
                                folder = path if path.is_dir() else path.parent
                                QDesktopServices.openUrl(
                                        QUrl.fromLocalFile(str(folder))
                                )
                        else:
                                QDesktopServices.openUrl(
                                        QUrl.fromLocalFile(raw_path)
                                )

                copy.clicked.connect(copy_clicked)


                row.addWidget(copy)
                column.addLayout(row)

        self.mark_modified()
        card.values_layout.addLayout(column)
        
if __name__ == "__main__":
    app = QApplication(sys.argv)
    app.setApplicationName("StyleSheet")
    window = MainWindow()
    icon_path = Path(__file__).resolve().parent / "Logo.ico"
    window.setWindowIcon(QIcon(str(icon_path)))
    window.setWindowTitle("StyleSheet")
    window.show()
    if len(sys.argv) > 1:
        window.loadSave(sys.argv[1])
    sys.exit(app.exec())

