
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
        
        self.build_interface()


    # BUILD THE WINDOW    
    def build_interface(self):
        # Image
        tk.Label(self.root, text="1. Image", font=("Arial", 13, "bold")).pack(pady=(10, 0))

        frame1 = tk.Frame(self.root)
        frame1.pack(pady=5)
        tk.Button(frame1, text="Upload Image", width=15, command=self.upload_image).pack(side="left", padx=5)
        tk.Button(frame1, text="Enhance Image", width=15, command=self.enhance).pack(side="left", padx=5)

        self.image_label = tk.Label(self.root, text="No image selected", bg="#dddddd", width=60, height=15)
        self.image_label.pack(pady=5)

        






if __name__ == "__main__":
    root = tk.Tk()
    SmartScan(root)
    root.mainloop()