import sys
import converter
from PyQt6.QtCore import Qt
from PyQt6.QtGui import QPixmap, QPalette, QColor, QBrush
from PyQt6.QtWidgets import QApplication, QMainWindow, QPushButton, QDialog, QDialogButtonBox, QFileDialog, QGridLayout, QVBoxLayout, QWidget, QLabel, QProgressBar

# Sets the background. Ignore this


class MainMenu(QMainWindow):
	nameofPath = "NULL"
	def __init__(self):
		super().__init__()
		self.setWindowTitle("PSP MOVIE TOOL")
		
		self.setGeometry(950, 500, 500, 400)
		self.setMaximumSize(500, 400)
		self.setMinimumSize(500, 400)
		
		# Let's define all our widgets here!
		self.titleLabel = QLabel("PSP\nMOVIE\nTOOL", self)
		self.titleLabel.setStyleSheet("""font:'MINIMALHARD Regular';font-size:30pt;color:black;""")
		self.titleLabel.setWordWrap(True)
		self.titleLabel.setAlignment(Qt.AlignmentFlag.AlignRight)
		
		self.fileTitle = QLabel("NO FILE SELECTED", self)
		self.fileTitle.setWordWrap(True)
		
		self.fileButton = QPushButton("OPEN FILE", self)
		self.fileButton.clicked.connect(self.openFileDialog)
		
		self.convertButton = QPushButton("CONVERT FILE", self)
		self.convertButton.clicked.connect(self.goToConverter)
		
		self.setUpGrid()
		
	
	def setUpGrid(self):
		grid = QGridLayout()
		
		grid.addWidget(self.titleLabel, 0, 4, 2, 1)
		grid.addWidget(self.fileTitle, 2, 1, 1, 1)
		grid.addWidget(self.fileButton, 2,0, 1, 1)
		grid.addWidget(self.convertButton, 3, 0, 1, 1)
		
		widget = QWidget()
		
		widget.setLayout(grid)
		self.setCentralWidget(widget)
		
	def openFileDialog(self):
		fileMenu = QFileDialog(self)
		fileMenu.setWindowTitle("OPEN FILE")
		fileMenu.setFileMode(QFileDialog.FileMode.ExistingFile)
		fileMenu.setNameFilter("*.mp4 *.avi *.mov *.mkv *.ogv")
		fileMenu.setViewMode(QFileDialog.ViewMode.Detail)

		if fileMenu.exec():
			fileSelect = fileMenu.selectedFiles()
			self.nameofPath = fileSelect[0]
			print("name of Path", self.nameofPath)
			self.fileTitle.setText(self.nameofPath)
			

	def goToConverter(self):
		if self.nameofPath == "NULL":
			print("you dont have a file!")
			error = DialogBox()
			error.setWindowTitle("ERROR")
			error.message.setText("YOU DON'T HAVE A FILE!")
			error.exec()
		else:
			converter.convertVideo(self.nameofPath)
			try:
				isTrue = converter.returnValue()
				print ("converter.py:", isTrue)
				if isTrue == True:
					notice = DialogBox()
					notice.setWindowTitle("CONVERSION COMPLETE")
					notice.message.setText("Converted video has been automatically\nplaced in your console's VIDEO folder.")
					notice.exec()
				else:
					print("TRY BLOCK")
					notice = DialogBox()
					notice.setWindowTitle("CONVERSION COMPLETE")
					notice.message.setText("Failed to find PSP filesystem.\nConverted video is in program folder.")
					notice.exec()
			except Exception as e:
				print("EXCEPT BLOCK")
				notice = DialogBox()
				notice.setWindowTitle("CONVERSION COMPLETE")
				notice.message.setText(e, "\n", "Converted video is in program folder.")
				notice.exec()

class DialogBox(QDialog):
	def __init__(self):
		super().__init__()
		self.setWindowTitle("MESSAGE")
		self.setGeometry(1070, 620, 280, 150)
		
		buttonBox = (QDialogButtonBox.StandardButton.Ok)
		
		self.buttons = QDialogButtonBox(buttonBox)
		self.buttons.clicked.connect(self.accept)
		
		self.layout = QVBoxLayout()
		self.message = QLabel("PUT ANYTHING HERE")
		self.message.setAlignment(Qt.AlignmentFlag.AlignCenter)
		self.layout.addWidget(self.message)
		self.layout.addWidget(self.buttons)
		self.setLayout(self.layout)

def main():
	app = QApplication(sys.argv)
	
	winPal = app.palette()
	#winColor = Null
	#winHex = winColor.name()
	bg = QPixmap("bg.jpg")
	bg = bg.scaled(500, 400)

	bgBrush = QBrush(bg)

	pal = QPalette()
	pal.setBrush(QPalette.ColorRole.Window, bgBrush)

	app.setPalette(pal)
	app.setStyleSheet("""
		QDialog {
			background-color: white;
		}
		QFileDialog {
			background-color: white;
		}
	""")
	window = MainMenu()
	window.show()
	sys.exit(app.exec())

if __name__ == '__main__':
	main()
