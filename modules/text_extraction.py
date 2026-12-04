import pytesseract

# Windows only
# On Mac/Linux you can delete this line.
pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"


def extract_text(image):
    """Give Tesseract an image (NumPy array) and get back a string."""
    text = pytesseract.image_to_string(image)
    return text.strip()
