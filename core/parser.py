# core/parser.py
import fitz  # This is the PyMuPDF library

def extract_text_from_pdf(file_bytes):
    """
    Accepts raw binary bytes of a PDF file (from Streamlit),
    iterates through all pages, and extracts clean plain text.
    """
    # Open the PDF document from the file stream memory
    doc = fitz.open(stream=file_bytes, filetype="pdf")
    
    extracted_text = ""
    
    # Loop through each page and append its text content
    for page in doc:
        extracted_text += page.get_text()
        
    return extracted_text