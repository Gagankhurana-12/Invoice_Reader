# 📄 Automated Invoice Reader

An AI-powered tool to extract structured data from invoices in PDF or image format.  
This project combines **OCR (OpenCV + Tesseract)** with **Generative AI (Google Gemini)** to read invoices and generate structured JSON data.

---

## Features

- ✅ Process invoices in **PDF and image formats**  
- ✅ Image preprocessing for better OCR accuracy (grayscale, thresholding, denoising)  
- ✅ AI-based extraction of key invoice details:
  - `invoice_number`
  - `date`
  - `vendor`
  - `total_amount`
  - `tax`
  - `due_date`  
- ✅ Regex fallback for missing fields  
- ✅ Clean and readable output in the terminal  

---

## Tech Stack

- **Python 3.10+**  
- **OpenCV** – Image preprocessing  
- **Pytesseract** – OCR engine  
- **PyMuPDF (fitz)** – PDF rendering  
- **Google Gemini API** – Generative AI for structured extraction  
- **Regex** – Fallback extraction  

---

## Installation

1. Clone the repository:

```bash
git clone https://github.com/yourusername/automated-invoice-reader.git
cd automated-invoice-reader/backend



Install dependencies:


pip install -r requirements.txt
Install Tesseract OCR:
Download from https://github.com/tesseract-ocr/tesseract and note the installation path.

Set your Google Gemini API key in invoice_processor.py:

genai.configure(api_key="YOUR_GOOGLE_GEMINI_API_KEY")


Example Output

📝 OCR Extracted Text:
--------------------------------------------------
Super co pvt Ltd
Invoice # INV-001
Date: 14-Jul-2024
Total: $1200
Tax: $120
--------------------------------------------------

✅ Structured Invoice Data:
--------------------------------------------------
Invoice Number : INV-001
Date           : 14-Jul-2024
Vendor         : Super co pvt Ltd
Total Amount   : 1200
Tax            : 120
Due Date       : 28-Jul-2024
--------------------------------------------------

Notes

This is a Generative AI project — AI interprets text and generates structured data.

Best for scanned invoices with clear text.

Regex fallback ensures robust extraction even when AI misses some fields.

Future Improvements

GUI interface for easier uploads

Batch processing of multiple invoices

Multi-language and currency support

Export structured data to CSV/Excel

Improved AI prompts for higher accuracy