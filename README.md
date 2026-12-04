# SmartScan – Image to Text Extractor

SmartScan is a beginner-friendly desktop application that extracts text from images. It is built with **Python, Tkinter, OpenCV and Tesseract OCR**, and was designed as a simple first project for learning the basics of computer vision.

![SmartScan screenshot](assets/screenshot.png)
 
*SmartScan reading text from a terminal screenshot.*
---

## Features

- Upload JPG, JPEG and PNG images
- Preview the uploaded image
- Enhance the image with OpenCV to improve readability
- Extract text using Tesseract OCR
- Edit the extracted text to fix OCR mistakes
- Copy the text to the clipboard
- Save the text as a `.txt` file
- Live word counter
- Clear/reset button

---

## How it works

```
Upload Image then (Enhance Image) then Extract Text then Edit then Copy / Save
```

An image is just a grid of numbers (pixels). The **Enhance Image** button uses OpenCV to change those numbers so the text is easier for Tesseract to read:

| Step | OpenCV function | Purpose |
|------|-----------------|---------|
| 1. Grayscale | `cv2.cvtColor` | Removes colour, which isn't needed to read text |
| 2. Upscale (2x) | `cv2.resize` | Makes small letters bigger |
| 3. Blur | `cv2.medianBlur` | Removes small specks of noise |
| 4. Threshold | `cv2.threshold` (Otsu) | Turns each pixel black or white so letters stand out |

Tesseract then reads the processed image with `pytesseract.image_to_string()`.

---

## Requirements

- Python 3.9 or newer
- Tesseract OCR (a separate program, see below)
- Python libraries listed in `requirements.txt`:
  - `opencv-python`
  - `pytesseract`
  - `Pillow`

Tkinter is included with Python and does not need to be installed separately.
(On some Linux systems you may need `sudo apt install python3-tk`.)

---

## Installation

### 1. Install Tesseract OCR

`pytesseract` is only a Python wrapper. The Tesseract program itself must be installed too.

| System | How to install |
|--------|----------------|
| Windows | Download the installer from https://github.com/UB-Mannheim/tesseract/wiki |
| macOS | `brew install tesseract` |
| Linux | `sudo apt install tesseract-ocr` |

### 2. Install the Python libraries

```
pip install -r requirements.txt
```

### 3. Set the Tesseract path (Windows only)

Open `modules/text_extraction.py` and check that this line matches where Tesseract was installed:

```python
pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"
```

On macOS and Linux, delete this line.

---

## Running the application

From the project folder:

```
python main.py
```

---

## How to use

1. Click **Upload Image** and choose a JPG or PNG file.
2. (Optional) Click **Enhance Image** to improve readability. This helps most with low-contrast, noisy or dim photos.
3. Click **Extract Text**.
4. Correct any mistakes directly in the text box.
5. Click **Copy Text** or **Save Text**.
6. Click **Clear** to start again.

---

## Project structure

```
SmartScan/
│
├── main.py                     # Tkinter window and buttons
│
├── modules/
│   ├── __init__.py
│   ├── image_processing.py     # OpenCV: load, enhance, resize, colour conversion
│   ├── text_extraction.py      # Tesseract OCR
│   └── file_manager.py         # Saving text to a .txt file
│
├── assets/                     # Logo and other images (optional)
├── requirements.txt
└── README.md
```

| File | Responsibility |
|------|----------------|
| `main.py` | Builds the interface and connects buttons to functions |
| `image_processing.py` | Everything that touches OpenCV |
| `text_extraction.py` | Sends the image to Tesseract and returns text |
| `file_manager.py` | Writes the text to disk |

---

## Troubleshooting

**`TesseractNotFoundError` or "Could not run Tesseract"**
Tesseract is not installed, or the path in `text_extraction.py` is wrong. See Installation, steps 1 and 3.

**No text is found, or the output is gibberish**
- Click **Enhance Image** and try again.
- Use a sharper, higher-resolution image.
- Make sure the text is horizontal and clearly visible.
- Handwriting and decorative fonts are not well supported by Tesseract.

**Enhance Image made the result worse**
Clean screenshots are already high-contrast, so thresholding can damage them. Try extracting without enhancing.

**`ModuleNotFoundError: No module named 'cv2'`**
Run `pip install -r requirements.txt` again, using the same Python you use to run the app.

---

## Learning ideas

Once the app works, try these experiments in `modules/image_processing.py`:

- Replace Otsu thresholding with `cv2.adaptiveThreshold` to handle uneven lighting.
- Swap `cv2.medianBlur` for `cv2.GaussianBlur` and compare results.
- Add deskewing to straighten tilted images.
- Show the original and enhanced images side by side.
- Print Tesseract's confidence scores using `pytesseract.image_to_data()`.

---

## Technologies used

- [Python](https://www.python.org/)
- [Tkinter](https://docs.python.org/3/library/tkinter.html)
- [OpenCV](https://opencv.org/)
- [Tesseract OCR](https://github.com/tesseract-ocr/tesseract)
- [Pillow](https://python-pillow.org/)