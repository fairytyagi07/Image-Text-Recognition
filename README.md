# Artificial Intelligence Project 4: Image or Text Recognition Basic
This project takes an image as input, applies image preprocessing using OpenCV, extracts text using Tesseract OCR, keeps only high-confidence text results, and saves the final output.

---

## Features

- Reads text from an image
- Uses OpenCV for image preprocessing
- Converts image to grayscale
- Reduces noise using Gaussian blur
- Applies adaptive thresholding
- Deskews tilted text
- Extracts text using Tesseract OCR
- Filters text with confidence `>= 80%`
- Draws bounding boxes around detected words
- Saves extracted text and annotated image

---

## Tech Stack

- Python
- OpenCV
- NumPy
- Pytesseract
- Tesseract OCR Engine

---

## Project Structure

```text
Image-Text-Recognition/
│
├── main.py
├── requirements.txt
├── README.md
│
├── sample_images/
│   └── sample.png
│
└── outputs/
    ├── output_image.png
    └── output_text.txt
Installation
1. Clone the Repository
git clone https://github.com/fairytyagi07/Image-Text-Recognition.git
cd Image-Text-Recognition
2. Install Python Dependencies

Make sure Python is installed, then run:

pip install -r requirements.txt
3. Install Tesseract OCR

pytesseract is only a Python wrapper. You must install the actual Tesseract OCR software separately.

For Windows, install it from:

https://github.com/UB-Mannheim/tesseract/wiki

Default Windows path:

C:\Program Files\Tesseract-OCR\tesseract.exe

The project automatically checks this default path.
How to Run

Run the project using:

python main.py

The program will ask for an image path:

Enter image path (or press Enter for sample):

Press Enter to use the default sample image:

sample_images/sample.png

Or enter your own image path.

## Sample Output
 Extracted Text and Confidence 
Text: 'Types' | Confidence: 96.0%
Text: 'of' | Confidence: 96.0%
Text: 'Decision' | Confidence: 96.0%
Text: 'Tree' | Confidence: 96.0%

Combined Text 
Types of Decision Tree This algorithm measures how mixed up the data is at a node using something called entropy.

Results saved successfully!
Annotated image: outputs/output_image.png
Extracted text: outputs/output_text.txt
Output Files

After successful execution, two files are created inside the outputs/ folder:

outputs/output_image.png
outputs/output_text.txt
output_image.png contains the image with bounding boxes around detected text.
output_text.txt contains the final extracted text.


## How It Works

The project follows these steps:

Reads the input image
Converts it to grayscale
Deskews the image if the text is tilted
Applies Gaussian blur to reduce noise
Applies adaptive thresholding
Uses Tesseract OCR to detect text
Filters words below 80% confidence
Saves the extracted text and annotated image
Conclusion

This project demonstrates a simple OCR pipeline using Python, OpenCV, and Tesseract OCR. It helps understand basic image preprocessing, text extraction, confidence filtering, and computer vision workflow.
