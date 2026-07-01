# Artificial Intelligence Project 4: Image or Text Recognition Basic

This project is a beginner-friendly Python application that performs Optical Character Recognition (OCR). It takes an image as input, applies image preprocessing techniques to enhance readability, uses Tesseract OCR to extract text, filters the results to retain only high-confidence matches (>= 80%), draws bounding boxes around detected text, and saves the outputs.

---

## Key Concepts

### What is OCR?
Optical Character Recognition (OCR) is a technology that converts different types of documents, such as scanned paper documents, PDF files, or images captured by a digital camera, into editable and searchable data. It works by analyzing the patterns of light and dark that make up letters and numbers on an image to identify actual characters.

### What is Preprocessing?
Image preprocessing is a critical step in computer vision and machine learning. Raw images often contain noise, uneven lighting, skewness, or low contrast, which can significantly degrade OCR accuracy. Preprocessing transforms the raw image into a clean, normalized format that is easier for the OCR engine to process.

### Why Preprocessing and Filtering Steps are Used:
1. **Grayscale Conversion:** Converting a color image (BGR) to grayscale reduces the complexity of the data from three color channels to a single intensity channel. This speeds up processing and focuses on structural details like shapes and edges.
2. **Gaussian Blur:** Applying a Gaussian blur smooths the image, reducing high-frequency noise, sensor artifacts, and minor textures that could be mistaken for text edges.
3. **Adaptive Thresholding:** Unlike simple thresholding, adaptive thresholding calculates different threshold values for different regions of the image. This handles varying lighting conditions, shadows, and gradients across the image, producing a clean binary (black and white) image.
4. **Deskewing:** Text in images is often captured at an angle (tilted). Deskewing detects the tilt angle of the text blocks and rotates the image back to a straight, horizontal orientation, making it readable for the OCR engine.
5. **Confidence Filtering:** OCR engines return a confidence score (from 0% to 100%) for each recognized word. By filtering out results with confidence below 80%, we prevent false positives, misread letters, and noise from cluttering our final output.

---

## Installation Guide

### Step 1: Install Python Dependencies
First, ensure you have Python 3.7+ installed. Then install the required Python libraries using the `requirements.txt` file:
```bash
pip install -r requirements.txt
```

### Step 2: Install Tesseract OCR Engine

Pytesseract is a Python wrapper for Google's Tesseract OCR engine. You must install the actual Tesseract engine on your operating system for it to work:

#### Windows:
1. Download the Windows installer from [UB-Mannheim Tesseract OCR](https://github.com/UB-Mannheim/tesseract/wiki).
2. Run the installer and complete the setup. The default installation path is usually:
   `C:\Program Files\Tesseract-OCR\tesseract.exe`
3. The project code is designed to automatically detect Tesseract at this default location on Windows. If installed elsewhere, add Tesseract to your system's environment variable `PATH`.

#### macOS:
1. Open your terminal and install via Homebrew:
   ```bash
   brew install tesseract
   ```

#### Linux (Ubuntu/Debian):
1. Open your terminal and run:
   ```bash
   sudo apt-get update
   sudo apt-get install tesseract-ocr
   ```

---

## How to Run the Project

### Option A: Command Line Interface (CLI)
1. Navigate to the project directory:
   ```bash
   cd ./image_text_recognition
   ```
2. Run the CLI script:
   ```bash
   python main.py
   ```
3. When prompted, enter the file path to an image (e.g., `sample_images/sample.png`), or press **Enter** to run the pipeline using the default pre-generated sample image.

### Option B: Interactive Web Portal (Frontend)
1. Navigate to the project directory:
   ```bash
   cd ./image_text_recognition
   ```
2. Start the web application:
   ```bash
   python web_app.py
   ```
3. Open your web browser and navigate to `http://127.0.0.1:8000`.
4. Drag and drop any image, then click **Run OCR Recognition** to view the annotated results and confidence details on the light-themed minimalist interface.

---

## Expected Output

### Terminal Output
When running the script, the terminal will display the individual words detected with a confidence level of 80% or greater, followed by the combined extracted text:

```text
Enter image path (or press Enter for sample): 

--- Extracted Text and Confidence ---
Text: 'ARTIFICIAL' | Confidence: 96.0%
Text: 'INTELLIGENCE' | Confidence: 96.0%
Text: 'IMAGE' | Confidence: 96.0%
Text: 'AND' | Confidence: 95.0%
Text: 'TEXT' | Confidence: 96.0%
Text: 'RECOGNITION' | Confidence: 96.0%
Text: 'CONFIDENCE' | Confidence: 96.0%
Text: 'THRESHOLD' | Confidence: 96.0%
Text: '80' | Confidence: 96.0%
Text: 'PERCENT' | Confidence: 95.0%
Text: 'SUCCESSFUL' | Confidence: 96.0%
Text: 'OCR' | Confidence: 95.0%
Text: 'PIPELINE' | Confidence: 95.0%

--- Combined Text ---
ARTIFICIAL INTELLIGENCE IMAGE AND TEXT RECOGNITION CONFIDENCE THRESHOLD 80 PERCENT SUCCESSFUL OCR PIPELINE

Results saved successfully!
Annotated image: outputs/output_image.png
Extracted text: outputs/output_text.txt
```

### Saved Files
All outputs are saved to the `outputs/` folder:
- **`outputs/output_image.png`:** The input image annotated with green bounding boxes and confidence labels around every word that met the threshold.
- **`outputs/output_text.txt`:** A text file containing the clean, combined extracted text.

---

## Fallback: Object Detection Alternative

This project is implemented as an **OCR (Text Recognition) Pipeline** because text recognition provides a direct way to extract and save readable data from documents. 

However, Project 4 can also be implemented as an **Object Detection Pipeline** using a pre-trained deep learning model:
- **Model:** OpenCV's `dnn` module can load a pre-trained **MobileNet-SSD** (Single Shot MultiBox Detector) model.
- **Mechanism:** MobileNet-SSD detects and classifies common objects in an image (like cars, people, dogs, chairs) by drawing bounding boxes and displaying labels with confidence percentages.
- **Why MobileNet-SSD is useful:** It is lightweight, does not require an external engine installation (unlike Tesseract), and runs in real-time on CPU, making it a popular choice for mobile or edge devices.
- **How it differs:** Object detection recognizes *what* objects are in the image, whereas OCR reads the *text characters* written inside the image.

---

## Conclusion
This project demonstrates how a robust text recognition pipeline is built. By utilizing basic image processing concepts like converting to grayscale, blurs, and thresholding, we can clean up real-world noise and deliver high-contrast text to Tesseract OCR. Filtering by a confidence score of 80% ensures that the final saved data is highly accurate and reliable for downstream AI tasks.
