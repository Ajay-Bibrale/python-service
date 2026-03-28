import re

def extract_aadhaar(text):
    pattern = r"\b\d{4}\s?\d{4}\s?\d{4}\b"
    match = re.search(pattern, text)
    return match.group() if match else "Not Found"


def extract_pan(text):
    pattern = r"[A-Z]{5}[0-9]{4}[A-Z]"
    match = re.search(pattern, text)
    return match.group() if match else "Not Found"