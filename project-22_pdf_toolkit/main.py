import os
from pypdf import PdfReader, PdfWriter


def merge_pdfs():
    files = input("Enter PDF filenames separated by commas: ").split(",")

    writer = PdfWriter()

    try:
        for file in files:
            filename = file.strip()

            if not os.path.isfile(filename):
                print(f"File not found: {filename}")
                return

            writer.append(filename)

        os.makedirs("output", exist_ok=True)

        with open("output/merged.pdf", "wb") as output:
            writer.write(output)

        print("\nPDF files merged successfully!")

    except Exception as error:
        print(f"Merge error: {error}")


def split_pdf():
    filename = input("Enter PDF filename: ").strip()

    try:
        reader = PdfReader(filename)

        os.makedirs("output/split_pages", exist_ok=True)

        for index, page in enumerate(reader.pages, start=1):
            writer = PdfWriter()
            writer.add_page(page)

            output_path = f"output/split_pages/page_{index}.pdf"

            with open(output_path, "wb") as output:
                writer.write(output)

        print(f"\nPDF split successfully into {len(reader.pages)} pages!")

    except Exception as error:
        print(f"Split error: {error}")


def extract_text():
    filename = input("Enter PDF filename: ").strip()

    try:
        reader = PdfReader(filename)

        text = ""

        for page_number, page in enumerate(reader.pages, start=1):
            text += f"\n--- Page {page_number} ---\n"
            text += page.extract_text() or "No readable text found."

        os.makedirs("output", exist_ok=True)

        with open("output/extracted_text.txt", "w", encoding="utf-8") as file:
            file.write(text)

        print("\nText extracted successfully!")
        print("Saved to output/extracted_text.txt")

    except Exception as error:
        print(f"Text extraction error: {error}")


def count_pages():
    filename = input("Enter PDF filename: ").strip()

    try:
        reader = PdfReader(filename)
        print(f"\nTotal PDF pages: {len(reader.pages)}")

    except Exception as error:
        print(f"Page count error: {error}")


def main():
    while True:
        print("\n" + "=" * 40)
        print("           PDF TOOLKIT")
        print("=" * 40)
        print("1. Merge PDF files")
        print("2. Split PDF into pages")
        print("3. Extract text from PDF")
        print("4. Count PDF pages")
        print("5. Exit")

        choice = input("\nEnter your choice: ")

        if choice == "1":
            merge_pdfs()
        elif choice == "2":
            split_pdf()
        elif choice == "3":
            extract_text()
        elif choice == "4":
            count_pages()
        elif choice == "5":
            print("Thank you for using PDF Toolkit!")
            break
        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()