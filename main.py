
import tkinter as tk
from tkinter import filedialog, messagebox
from PIL import Image, ImageTk



class SmartScan:
    def __init__(self, root):
        self.root = root
        self.root.title("SmartScan - Image to Text Extractor")
        self.root.geometry("560x720")

        # Variables that remember the state of the app
        self.original_image = None   # image as loaded from disk
        self.current_image = None    # image used for OCR (original or enhanced)
        self.photo = None            # Tkinter needs us to keep a reference to the preview

        






if __name__ == "__main__":
    root = tk.Tk()
    SmartScan(root)
    root.mainloop()