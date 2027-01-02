
import qrcode
import os


def generate_qr_code():
    print("\n===== QR CODE GENERATOR =====")

    data = input("Enter text or URL: ").strip()

    if not data:
        print("Error: Input cannot be empty.")
        return

    filename = input("Enter output filename (without extension): ").strip()

    if not filename:
        filename = "my_qrcode"

    # Remove invalid filename characters
    invalid_chars = '<>:"/\\|?*'
    for char in invalid_chars:
        filename = filename.replace(char, "_")

    filename = filename[:100] or "my_qrcode"
    filename += ".png"

    try:
        qr = qrcode.QRCode(
            version=1,
            error_correction=qrcode.constants.ERROR_CORRECT_H,
            box_size=10,
            border=4
        )

        qr.add_data(data)
        qr.make(fit=True)

        image = qr.make_image(
            fill_color="black",
            back_color="white"
        )

        os.makedirs("output", exist_ok=True)
        filepath = os.path.join("output", filename)

        image.save(filepath)

        print("\nQR code generated successfully!")
        print(f"Saved at: {filepath}")

    except Exception as error:
        print(f"Error generating QR code: {error}")


def main():
    while True:
        print("\n===== QR CODE GENERATOR MENU =====")
        print("1. Generate QR Code")
        print("2. Exit")

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            generate_qr_code()
        elif choice == "2":
            print("Thank you for using QR Code Generator!")
            break
        else:
            print("Invalid choice. Please select 1 or 2.")


if __name__ == "__main__":
    main()
