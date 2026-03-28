# import pytesseract
# import cv2

# def extract_text(image_path):
#     image = cv2.imread(image_path)

#     text = pytesseract.image_to_string(image)

#     return text


import pytesseract
import cv2

def extract_text(image_path):
    image = cv2.imread(image_path)

    # Convert to grayscale
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

    # Apply threshold (improves text clarity)
    _, thresh = cv2.threshold(gray, 150, 255, cv2.THRESH_BINARY)

    # Optional: remove noise
    processed = cv2.medianBlur(thresh, 3)

    text = pytesseract.image_to_string(processed)

    return text