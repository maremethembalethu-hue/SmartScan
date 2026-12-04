
import cv2


def load_image(path):
   # Read an image file from disk into a NumPy array
    image = cv2.imread(path)
    return image  # returns None if the file could not be read