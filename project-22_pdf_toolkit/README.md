# Project 22 – PDF Toolkit 📄

A Python-based PDF Toolkit that allows users to manage PDF documents through a simple command-line interface. It supports merging PDF files, splitting pages, extracting text, and counting pages.

## 🚀 Features

- Merge multiple PDF files into one document.
- Split a PDF into individual page files.
- Extract text from PDF documents.
- Count the total number of pages.
- Save generated files in an output folder.
- Handle missing files and PDF processing errors.
- Simple interactive menu.

## 🛠️ Technologies Used

- Python
- PyPDF
- OS module

## 📂 Project Structure

```text
project-22_pdf_toolkit/
│
├── main.py
├── requirements.txt
├── .gitignore
├── README.md
├── sample.pdf
├── sample2.pdf
├── output/
│   ├── merged.pdf
│   ├── extracted_text.txt
│   └── split_pages/
│       └── page_1.pdf
├── screenshots/
│   └── output.png
└── venv/
```

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/trevanth120-collab/Python-Projects.git
```

### 2. Navigate to the project folder

```bash
cd Python-Projects/project-22_pdf_toolkit
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the virtual environment

Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Run the application

```bash
python main.py
```

## 💻 Sample Output

```text
========================================
           PDF TOOLKIT
========================================
1. Merge PDF files
2. Split PDF into pages
3. Extract text from PDF
4. Count PDF pages
5. Exit

Enter your choice: 4
Enter PDF filename: sample.pdf

Total PDF pages: 1
```

## 🔄 How It Works

1. Displays a menu with four PDF operations and an exit option.
2. Accepts the user's operation choice.
3. Uses PyPDF to read PDF documents.
4. Performs the selected operation:
   - Merge: Combines multiple PDF documents.
   - Split: Saves each page as a separate PDF.
   - Extract: Extracts readable text and saves it in a text file.
   - Count: Displays the total number of pages.
5. Saves generated files inside the `output` directory.
6. Handles errors during PDF processing.

## 📚 Python Concepts Practiced

- Functions
- Loops and conditional statements
- User input
- File handling
- Exception handling
- Working with external libraries
- Directory and file management
- PDF processing

## 🔐 Notes

- Place the PDF files you want to process in the project folder, or provide a valid file path.
- The `output` directory is created automatically when required.
- Text extraction works best with PDFs containing selectable text. Scanned documents may require OCR.

## 👨‍💻 Author

**T Revanth**

GitHub: [@trevanth120-collab](https://github.com/trevanth120-collab)

LinkedIn: [Thokala Revanth](https://linkedin.com/in/thokalarevanth)

---

