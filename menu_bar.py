from PySide6.QtWidgets import QMenuBar, QFileDialog, QMessageBox
from PySide6.QtGui import QAction
from pathlib import Path

class MenuBar(QMenuBar):
    def __init__(self):
        super().__init__()
        
        # File Menu
        self.file_menu = self.addMenu("File")
        
        # Actions
        new_action = QAction("New", self)
        open_action = QAction("Open", self)
        
        # Connect Signals to actions
        new_action.triggered.connect(self.new_file)
        
        # Add actions to file menu
        self.file_menu.addAction(new_action)
        self.file_menu.addAction(open_action)
        
    def new_file(self):
        filename = QFileDialog.getOpenFileName(
            parent=self,
            caption="Create a file",
        )
        if not Path(filename).exists():
            msgBox = QMessageBox()
            msgBox.setText("You need to create a new file")
            msgBox.exec()
        
        