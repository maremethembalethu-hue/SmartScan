
import cv2


def load_image(path):
   # Read an image file from disk into a NumPy array
    image = cv2.imread(path)
    return image  # returns None if the file could not be read

def enhance_image(image):
    #Make the text easier for Tesseract to read.
    

    # Grayscale
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

    # Upscale
    gray = cv2.resize(gray, None, fx=2, fy=2, interpolation=cv2.INTER_CUBIC)

    # Blur (noise removal)
    blurred = cv2.medianBlur(gray, 3)

    # Threshold
    _, binary = cv2.threshold(blurred, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)

    return binary