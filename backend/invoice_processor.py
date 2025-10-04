




import cv2
import pytesseract
import google.generativeai as genai
import fitz  # PyMuPDF
import numpy as np
import os
import json
import re

# --- Configuration ---
pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"
genai.configure(api_key="AIzaSyCzkw5ewpq3i3AdiM1eSl_R8gHDg-84lpE")  # Replace with your key

# --- OCR Functions ---
def preprocess_image(img):
    """Convert image to grayscale, threshold, and denoise for better OCR."""
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    gray = cv2.adaptiveThreshold(
        gray, 255, cv2.ADAPTIVE_THRESH_GAUSSIAN_C, cv2.THRESH_BINARY, 11, 2
    )
    gray = cv2.medianBlur(gray, 3)
    return gray

def extract_text_from_image(image_path):
    img = cv2.imread(image_path)
    if img is None:
        raise FileNotFoundError(f"Image not found: {image_path}")
    img = preprocess_image(img)
    text = pytesseract.image_to_string(img)
    text = re.sub(r'\n\s*\n', '\n', text)
    return text.strip()

def extract_text_from_pdf(pdf_path):
    """Extract text from scanned PDFs using PyMuPDF + pytesseract."""
    text = ""
    doc = fitz.open(pdf_path)
    for page in doc:
        pix = page.get_pixmap()
        img = cv2.imdecode(np.frombuffer(pix.samples, np.uint8), cv2.IMREAD_COLOR)
        if pix.n == 4:  # RGBA -> RGB
            img = cv2.cvtColor(img, cv2.COLOR_RGBA2RGB)
        text += pytesseract.image_to_string(preprocess_image(img)) + "\n"
    return text.strip()

# --- Text Cleaning ---
def clean_text(text):
    # Remove non-ASCII chars and multiple spaces
    text = text.encode("ascii", errors="ignore").decode()
    text = re.sub(r'\s+', ' ', text)
    return text.strip()

# --- AI Extraction ---
def get_invoice_data(raw_text):
    prompt = f"""
    You are an AI invoice assistant.
    Extract key invoice details from the text below.
    Return valid JSON with fields:
    invoice_number, date, vendor, total_amount, tax, due_date.
    If a field is missing, use null.

    Text:
    {raw_text}
    """
    model = genai.GenerativeModel("gemini-2.5-flash-lite")
    response = model.generate_content(prompt)
    try:
        data = json.loads(response.text)
    except:
        data = {"raw_response": response.text}

    # --- Regex fallback ---
    if not data.get("invoice_number"):
        match = re.search(r"INV[-\s]?\d+", raw_text, re.IGNORECASE)
        data["invoice_number"] = match.group(0) if match else None

    if not data.get("date"):
        match = re.search(r"\b\d{1,2}[-/]\w{3,9}[-/]\d{2,4}\b", raw_text)
        data["date"] = match.group(0) if match else None

    if not data.get("total_amount"):
        match = re.search(r"Total[:\s]*\$?(\d+[.,]?\d*)", raw_text, re.IGNORECASE)
        data["total_amount"] = match.group(1) if match else None

    if not data.get("tax"):
        match = re.search(r"Tax[:\s]*\$?(\d+[.,]?\d*)", raw_text, re.IGNORECASE)
        data["tax"] = match.group(1) if match else None

    if not data.get("vendor"):
        # Take first line as vendor fallback
        lines = raw_text.split("\n")
        data["vendor"] = lines[0].strip() if lines else None

    if not data.get("due_date"):
        match = re.search(r"Due[:\s]*\d{1,2}[-/]\w{3,9}[-/]\d{2,4}", raw_text)
        data["due_date"] = match.group(0).replace("Due:", "").strip() if match else None

    return data

# --- Main Processing ---
def process_invoice(file_path):
    """Process an invoice and return OCR text + structured data."""
    if file_path.lower().endswith(".pdf"):
        ocr_text = extract_text_from_pdf(file_path)
    else:
        ocr_text = extract_text_from_image(file_path)

    ocr_text = clean_text(ocr_text)
    invoice_data = get_invoice_data(ocr_text)

    return {
        "ocr_text": ocr_text,
        "invoice_data": invoice_data
    }

