import cv2
import pytesseract
import re
import pandas as pd
from datetime import datetime
import os

# Path to tesseract (Windows only, change if different)
pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

# Load image
img_path = "../images/bill.jpg"
img = cv2.imread(img_path)

# Convert to grayscale
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

# OCR extract text
text = pytesseract.image_to_string(gray)
print("Extracted Text:\n", text)

# -------------------
# Extract Amount
# -------------------
amounts = re.findall(r'(\d+\.\d{2})', text)  # find numbers like 123.45
total = max([float(a) for a in amounts]) if amounts else 0
print("Total Amount Found:", total)

# -------------------
# Extract Date
# -------------------
date_match = re.findall(r'(\d{2}/\d{2}/\d{4})', text)  # find DD/MM/YYYY
bill_date = datetime.strptime(date_match[0], "%d/%m/%Y") if date_match else None
print("Bill Date:", bill_date)

# -------------------
# Save to CSV
# -------------------
csv_path = "../data/expenses.csv"

# Create dataframe
data = {"Date": [bill_date], "Amount": [total]}
df = pd.DataFrame(data)

# Append to CSV (create if not exists)
file_exists = os.path.isfile(csv_path)
df.to_csv(csv_path, mode='a', header=not file_exists, index=False)

print("Data saved to", csv_path)
