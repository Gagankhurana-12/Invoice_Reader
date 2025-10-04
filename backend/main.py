from invoice_processor import process_invoice
import os
import json

def main():
    print("📄 Automated Invoice Reader (Python Version)\n")
    folder = "sample_invoices"

    # List all invoice files
    files = os.listdir(folder)
    if not files:
        print("No invoice files found in the folder.")
        return

    print("Available invoice files:")
    for i, f in enumerate(files):
        print(f"{i + 1}. {f}")

    # User selects a file
    try:
        choice = int(input(f"\nEnter file number to process (1-{len(files)}): "))
        if choice < 1 or choice > len(files):
            raise ValueError
    except ValueError:
        print("Invalid selection. Please enter a valid number.")
        return

    file_path = os.path.join(folder, files[choice - 1])
    print(f"\nProcessing {files[choice - 1]}...\n")

    # Process the invoice
    try:
        result = process_invoice(file_path)
    except Exception as e:
        print(f"❌ Error processing invoice: {e}")
        return

    # Display OCR extracted text
    print("📝 OCR Extracted Text:")
    print("-" * 60)
    print(result["ocr_text"])
    print("-" * 60, "\n")

    # Display structured invoice data
    print("✅ Structured Invoice Data:")
    print("-" * 60)
    invoice_data = result["invoice_data"]

    # Pretty-print each field
    for key in ["invoice_number", "date", "vendor", "total_amount", "tax", "due_date"]:
        value = invoice_data.get(key, None)
        print(f"{key.replace('_', ' ').title():<15}: {value}")
    print("-" * 60)

if __name__ == "__main__":
    main()
