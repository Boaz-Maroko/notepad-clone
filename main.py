import sys
from PySide6.QtWidgets import QApplication, QMainWindow
from text_editor import TextEditor
from menu_bar import MenuBar

class Notepad(QMainWindow):
    def __init__(self):
        super().__init__()
        # Setup up the main window
        self.setWindowTitle("Notepad Clone")
        self.resize(1280, 720)
        
        # Set GlobalS
        self.setCentralWidget(TextEditor())
        self.setMenuBar(MenuBar())



if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = Notepad()
    window.show()
    app.exec()