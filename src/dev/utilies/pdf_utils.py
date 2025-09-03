"""
pdf_utils.py

Utility functions for extracting text and tables from PDF documents.
"""

import fitz  # PyMuPDF
import camelot
import logging
from pathlib import Path
from pathlib import Path
from pathlib import Path
import fitz  # PyMuPDF
import logging


def extract_text_from_pdf(pdf_path: str) -> str:
    """
    Extract full text content from a PDF file.
    
    Args:
        pdf_path (str): File path to the PDF document.
        
    Returns:
        str: Extracted text combined from all pages.
    """
    if not Path(pdf_path).is_file():
        raise FileNotFoundError(f"PDF file not found: {pdf_path}")
    
    doc = fitz.open(pdf_path)
    text = ""
    for page in doc:
        text += page.get_text()
    doc.close()
    logging.info(f"Text extracted from PDF: {pdf_path}")
    return text



def save_pdf_pages_as_images(pdf_path: str, output_dir: str = "pdf_pages") -> None:
    """
    Convert each page of a PDF into an image and save it in the specified directory.
    
    Args:
        pdf_path (str): Path to the PDF file.
        output_dir (str): Directory where the images will be saved. Defaults to 'pdf_pages'.
        
    Raises:
        FileNotFoundError: If the PDF file does not exist.
    """
    pdf_file = Path(pdf_path)
    if not pdf_file.is_file():
        raise FileNotFoundError(f"PDF file not found: {pdf_path}")
    
    output_folder = Path(output_dir)
    output_folder.mkdir(parents=True, exist_ok=True)

    doc = fitz.open(pdf_path)
    for page_number in range(len(doc)):
        page = doc.load_page(page_number)
        pix = page.get_pixmap()
        output_path = output_folder / f"page_{page_number + 1}.png"
        pix.save(output_path)
        logging.info(f"Saved page {page_number + 1} as {output_path}")
    doc.close()
