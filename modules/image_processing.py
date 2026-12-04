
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

def to_rgb(image):

    # Convert an OpenCV image to RGB so Pillow/Tkinter can display it.
    if len(image.shape) == 2:  # grayscale image has only 2 dimensions
        return cv2.cvtColor(image, cv2.COLOR_GRAY2RGB)
    return cv2.cvtColor(image, cv2.COLOR_BGR2RGB)


def resize_for_preview(image, max_width=450, max_height=350):
    
    # Shrink the image to fit the preview box, keeping the aspect ratio.
    height, width = image.shape[:2]
    scale = min(max_width / width, max_height / height, 1)  # never enlarge
    new_size = (int(width * scale), int(height * scale))
    return cv2.resize(image, new_size, interpolation=cv2.INTER_AREA)