from PyQt5.QtWidgets import QApplication, QMainWindow, QWidget, QVBoxLayout, QLineEdit, QPushButton, QHBoxLayout
from PyQt5.QtWebEngineWidgets import QWebEngineView
from PyQt5.QtCore import QUrl
import sys

class Browser(QMainWindow):
    def __init__(self):
        super().__init__()
        
        # Address bar + Go button
        self.url_bar = QLineEdit()
        self.go_Button = QPushButton("Go")
        
        # Connect Enter and button to same function
        self.url_bar.returnPressed.connect(self.loud_url)
        self.go_Button.clicked.connect(self.loud_url)
        
        # Layout for top bar
        self.all_Buttons = QHBoxLayout()
        
        # Web view (browser)
        self.browser = QWebEngineView()
        
        # Main layout
        container = QWidget()
        layout = QVBoxLayout()
        
        # Add widgets to layouts
        self.all_Buttons.addWidget(self.url_bar)
        self.all_Buttons.addWidget(self.go_Button)
        layout.addLayout(self.all_Buttons)
        layout.addWidget(self.browser)
        
        container.setLayout(layout)
        self.setCentralWidget(container)

    def loud_url(self):
        # Get text from address bar
        text = self.url_bar.text()
        
        # Add https if missing
        if not text.startswith(("https://", "http://")):
            text = "https://" + text
        
        # Load URL in browser
        self.browser.load(QUrl(text))

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = Browser()
    window.show()
    app.exec_()