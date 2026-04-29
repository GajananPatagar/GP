import cv2
import numpy as np
from PIL import ImageGrab
import pytesseract

pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

class VisionSystem:

    def capture(self):
        img = ImageGrab.grab()
        frame = np.array(img)
        return cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

    def read_text(self):
        frame = self.capture()
        return pytesseract.image_to_string(frame)

    def find_text(self, target):
        frame = self.capture()
        data = pytesseract.image_to_data(frame, output_type=pytesseract.Output.DICT)

        for i, word in enumerate(data["text"]):
            if target.lower() in word.lower():
                x = data["left"][i]
                y = data["top"][i]
                return (x, y)

        return None
