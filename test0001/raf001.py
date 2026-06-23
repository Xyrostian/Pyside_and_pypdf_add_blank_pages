import sys
from PySide6.QtWidgets import QApplication, QLabel, QVBoxLayout, QWidget
from pypdf import PdfReader

def main():
    # 1. Test pypdf (Replace with a real path if you want to read actual pages)
    try:
        reader = PdfReader("example.pdf")
        pdf_status = f"Successfully loaded PDF. Total pages: {len(reader.pages)}"
    except Exception:
        pdf_status = "pypdf is working! (No 'example.pdf' file found to read yet)"

    # 2. Test PySide6
    app = QApplication(sys.argv)
    
    window = QWidget()
    window.setWindowTitle("My uv Project")
    window.resize(400, 200)
    
    layout = QVBoxLayout()
    label = QLabel(f"PySide6 is working!\n\nPDF Status: {pdf_status}")
    layout.addWidget(label)
    
    window.setLayout(layout)
    window.show()
    
    sys.exit(app.exec())

if __name__ == "__main__":
    main()
    