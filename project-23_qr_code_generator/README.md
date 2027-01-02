# Project 23 – QR Code Generator

A Python-based QR Code Generator that converts text and URLs into QR code images and saves them as PNG files.

## Features

- Generate QR codes from text or URLs.
- Save QR codes as PNG images.
- Custom output filenames.
- Automatic output folder creation.
- Empty input validation.
- Simple menu-driven interface.

## Technologies Used

- Python
- qrcode
- Pillow

## Project Structure

```text
project-23_qr_code_generator/
│
├── main.py
├── requirements.txt
├── README.md
├── .gitignore
└── output/
    └── github_profile.png
```

## Installation

1. Clone the repository.
2. Navigate to the project folder.
3. Install dependencies:

```bash
pip install -r requirements.txt
```

## Run the Project

```bash
python main.py
```

## Sample Input

```text
Enter your choice: 1
Enter text or URL: https://github.com/trevanth120-collab
Enter output filename: github_profile
```

## Sample Output

```text
QR code generated successfully!
Saved at: output\github_profile.png
```

## How It Works

1. The user enters text or a URL.
2. The program validates the input.
3. The qrcode library generates a QR code.
4. Pillow creates and saves the QR image.
5. The PNG file is stored inside the output folder.

## Python Concepts Practiced

- Functions
- Conditional statements
- Loops
- Exception handling
- File handling
- External library integration
- Directory management

## Author

T Revanth