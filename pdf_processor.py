import fitz  # This is the PyMuPDF library we installed

def extract_text_from_pdf(file_path):
    """
    Opens a PDF and attempts to extract text from every page.
    """
    try:
        # Open the document
        doc = fitz.open(file_path)
        full_text = ""

        # Loop through every page and grab the text
        for page_num in range(len(doc)):
            page = doc.load_page(page_num)
            full_text += page.get_text()

        # Check if the extracted text is empty (happens with scanned image PDFs)
        if not full_text.strip():
            print("Notice: No readable text found. This might be an image-based PDF.")
            # Don't worry, we will use Gemini's vision capabilities for OCR later!
            return "REQUIRES_OCR"

        return full_text

    except Exception as e:
        print(f"Error processing PDF: {e}")
        return None