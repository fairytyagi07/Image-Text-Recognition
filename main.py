import os
import sys
import cv2
import numpy as np
import pytesseract

if sys.platform.startswith("win"):
    default_path = r"C:\Program Files\Tesseract-OCR\tesseract.exe"
    if os.path.exists(default_path):
        pytesseract.pytesseract.tesseract_cmd = default_path

def deskew_image(img, gray_img):
    thresh_img = cv2.threshold(gray_img, 0, 255, cv2.THRESH_BINARY_INV + cv2.THRESH_OTSU)[1]
    pts = np.column_stack(np.where(thresh_img > 0))
    if len(pts) == 0:
        return img, gray_img
    ang = cv2.minAreaRect(pts)[-1]
    if ang < -45:
        ang = -(90 + ang)
    elif ang > 45:
        ang = 90 - ang
    if abs(ang) > 0.5 and abs(ang) < 45:
        h, w = gray_img.shape[:2]
        center = (w // 2, h // 2)
        rot_mat = cv2.getRotationMatrix2D(center, ang, 1.0)
        img = cv2.warpAffine(img, rot_mat, (w, h), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
        gray_img = cv2.warpAffine(gray_img, rot_mat, (w, h), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
    return img, gray_img

def main():
    img_path = input("Enter image path (or press Enter for sample): ").strip()
    if not img_path:
        img_path = os.path.join("sample_images", "sample.png")
    if not os.path.exists(img_path):
        print(f"Error: File not found at {img_path}")
        sys.exit(1)
    
    img = cv2.imread(img_path)
    if img is None:
        print("Error: Could not read the image file.")
        sys.exit(1)
    
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    img, gray = deskew_image(img, gray)
    blur = cv2.GaussianBlur(gray, (5, 5), 0)
    thresh = cv2.adaptiveThreshold(blur, 255, cv2.ADAPTIVE_THRESH_GAUSSIAN_C, cv2.THRESH_BINARY, 11, 2)
    
    try:
        data = pytesseract.image_to_data(thresh, output_type=pytesseract.Output.DICT)
    except pytesseract.TesseractNotFoundError:
        print("Error: Tesseract OCR is not installed or not in your PATH.")
        sys.exit(1)
    except Exception as e:
        print(f"Error running OCR: {e}")
        sys.exit(1)
        
    words = []
    confidences = []
    annotated = img.copy()
    
    n_boxes = len(data["text"])
    for i in range(n_boxes):
        try:
            conf = float(data["conf"][i])
        except ValueError:
            continue
        text = data["text"][i].strip()
        if conf >= 80.0 and text:
            words.append(text)
            confidences.append(conf)
            x, y, w, h = data["left"][i], data["top"][i], data["width"][i], data["height"][i]
            cv2.rectangle(annotated, (x, y), (x + w, y + h), (0, 255, 0), 2)
            cv2.putText(annotated, f"{text} ({int(conf)}%)", (x, y - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 0), 1)
            
    if not words:
        print("Error: No text detected with high confidence (>= 80%).")
        sys.exit(1)
        
    print("\n--- Extracted Text and Confidence ---")
    for w, c in zip(words, confidences):
        print(f"Text: '{w}' | Confidence: {c:.1f}%")
        
    full_text = " ".join(words)
    print("\n--- Combined Text ---")
    print(full_text)
    
    os.makedirs("outputs", exist_ok=True)
    
    out_img_path = os.path.join("outputs", "output_image.png")
    cv2.imwrite(out_img_path, annotated)
    
    out_txt_path = os.path.join("outputs", "output_text.txt")
    with open(out_txt_path, "w", encoding="utf-8") as f:
        f.write(full_text)
        
    print(f"\nResults saved successfully!")
    print(f"Annotated image: {out_img_path}")
    print(f"Extracted text: {out_txt_path}")

if __name__ == "__main__":
    main()
