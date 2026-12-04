
import tkinter as tk
from tkinter import filedialog, messagebox
from PIL import Image, ImageTk

from modules import image_processing as ip
from modules.text_extraction import extract_text
from modules.file_manager import save_text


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
        
        tk.Label(self.root, text="2. Extracted Text", font=("Arial", 13, "bold")).pack(pady=(10, 0))

        tk.Button(self.root, text="Extract Text", width=20, command=self.extract).pack(pady=5)

        text_frame = tk.Frame(self.root)
        text_frame.pack(padx=10, pady=5, fill="both", expand=True)
        scrollbar = tk.Scrollbar(text_frame)
        scrollbar.pack(side="right", fill="y")
        self.text_box = tk.Text(text_frame, height=10, wrap="word", yscrollcommand=scrollbar.set)
        self.text_box.pack(side="left", fill="both", expand=True)
        scrollbar.config(command=self.text_box.yview)
        # Update the word count every time a key is released (so editing updates it too)
        self.text_box.bind("<KeyRelease>", lambda event: self.update_word_count())

        self.word_label = tk.Label(self.root, text="Words: 0")
        self.word_label.pack()
        
        # Text 
        tk.Label(self.root, text="2. Extracted Text", font=("Arial", 13, "bold")).pack(pady=(10, 0))

        tk.Button(self.root, text="Extract Text", width=20, command=self.extract).pack(pady=5)

        text_frame = tk.Frame(self.root)
        text_frame.pack(padx=10, pady=5, fill="both", expand=True)
        scrollbar = tk.Scrollbar(text_frame)
        scrollbar.pack(side="right", fill="y")
        self.text_box = tk.Text(text_frame, height=10, wrap="word", yscrollcommand=scrollbar.set)
        self.text_box.pack(side="left", fill="both", expand=True)
        scrollbar.config(command=self.text_box.yview)
        # Update the word count every time a key is released
        self.text_box.bind("<KeyRelease>", lambda event: self.update_word_count())

        self.word_label = tk.Label(self.root, text="Words: 0")
        self.word_label.pack()
        
        # Actions
        tk.Label(self.root, text="3. Actions", font=("Arial", 13, "bold")).pack(pady=(10, 0))

        frame3 = tk.Frame(self.root)
        frame3.pack(pady=10)
        tk.Button(frame3, text="Copy Text", width=12, command=self.copy_text).pack(side="left", padx=5)
        tk.Button(frame3, text="Save Text", width=12, command=self.save).pack(side="left", padx=5)
        tk.Button(frame3, text="Clear", width=12, command=self.clear).pack(side="left", padx=5)

    
    def upload_image(self):
        path = filedialog.askopenfilename(
            title="Choose an image",
            filetypes=[("Images", "*.jpg *.jpeg *.png")],
        )
        if not path:          # user pressed Cancel
            return

        image = ip.load_image(path)
        if image is None:
            messagebox.showerror("Error", "Could not open that image.")
            return

        self.original_image = image
        self.current_image = image
        self.show_preview(image)
    def enhance(self):
        if self.original_image is None:
            messagebox.showwarning("No image", "Please upload an image first.")
            return

        self.current_image = ip.enhance_image(self.original_image)
        self.show_preview(self.current_image)
    def extract(self):
        if self.current_image is None:
            messagebox.showwarning("No image", "Please upload an image first.")
            return

        try:
            text = extract_text(self.current_image)
        except Exception as error:
            messagebox.showerror("OCR error", f"Could not run Tesseract.\n\n{error}")
            return

        self.text_box.delete("1.0", tk.END)     # clear old text
        self.text_box.insert("1.0", text)       # insert new text
        self.update_word_count()

        if text == "":
            messagebox.showinfo("No text", "No text was found. Try 'Enhance Image' first.")
    def copy_text(self):
        text = self.text_box.get("1.0", tk.END).strip()
        self.root.clipboard_clear()
        self.root.clipboard_append(text)
        messagebox.showinfo("Copied", "Text copied to clipboard.")
        
    def save(self):
        text = self.text_box.get("1.0", tk.END).strip()
        if text == "":
            messagebox.showwarning("Nothing to save", "There is no text to save.")
            return

        path = filedialog.asksaveasfilename(defaultextension=".txt", filetypes=[("Text file", "*.txt")])
        if path:
            save_text(text, path)
            messagebox.showinfo("Saved", "Text saved successfully.")
            
    def clear(self):
        self.original_image = None
        self.current_image = None
        self.photo = None
        self.image_label.config(image="", text="No image selected", width=60, height=15)
        self.text_box.delete("1.0", tk.END)
        self.update_word_count()

    # helper method, to show current image
    def show_preview(self, image):
        small = ip.resize_for_preview(image)       
        rgb = ip.to_rgb(small)                     
        pil_image = Image.fromarray(rgb)           
        self.photo = ImageTk.PhotoImage(pil_image) 
        self.image_label.config(image=self.photo, text="", width=0, height=0)
    
    def update_word_count(self):
        text = self.text_box.get("1.0", tk.END)
        self.word_label.config(text=f"Words: {len(text.split())}")



if __name__ == "__main__":
    root = tk.Tk()
    SmartScan(root)
    root.mainloop()