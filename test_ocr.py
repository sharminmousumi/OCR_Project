import fitz  # PyMuPDF
from paddleocr import PaddleOCR
from pdf2image import convert_from_path
import os

# File setup 
pdf_file = "Course_info_Data Scientist Program_testOCR.pdf"  # Change to your PDF file
output_file = "output_text.md"

# check if PDF has real text 
def pdf_has_text(pdf_path):
    with fitz.open(pdf_path) as doc:
        for page in doc:
            text = page.get_text("text").strip()
            if text:
                return True
    return False

# Decide extraction method 
if pdf_has_text(pdf_file):
    print(" Detected selectable text in PDF — using direct text extraction ")
    doc = fitz.open(pdf_file)
    extracted_text = []
    for page_num, page in enumerate(doc, start=1):
        print(f"Extracting text from page {page_num}")
        text = page.get_text("text")
        extracted_text.append(f"--- Page {page_num} ---\n{text.strip()}")
else:
    print(" No selectable text detected — using OCR ")
    ocr = PaddleOCR(lang='en', use_angle_cls=True)
    pages = convert_from_path(pdf_file, dpi=300)
    extracted_text = []

    for page_num, page in enumerate(pages, start=1):
        print(f"OCR processing page {page_num}...")
        img_path = f"page_{page_num}.png"
        page.save(img_path, "PNG")

        # --- Updated block: use predict() instead of deprecated ocr() ---
        result = ocr.predict(img_path, cls=True)
        extracted_text.append(f"--- Page {page_num} ---")

        # Each item in result: [bbox, (text, confidence)]
        for line in result:
            text = line[1][0]
            extracted_text.append(text.strip())

        os.remove(img_path)  # Clean up temporary image files

# Save the extracted text 
with open(output_file, "w", encoding="utf-8") as f:
    f.write("\n\n".join(extracted_text))

print(f"\n Done! Extracted text saved to {output_file}")
