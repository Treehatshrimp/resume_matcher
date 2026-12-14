from pypdf import PdfReader
import re
from io import BytesIO

def extract_text_from_txt(file_path):
    with open(file_path, "r", encoding="utf-8") as file:
        text = file.read()

    return text
def extract_text_from_pdf(file_path):
    reader = PdfReader(file_path)

    text = ""

    for page in reader.pages:
        text += page.extract_text() or ""

    return text
def clean_resume_text(text):
    text = text.lower()

    text = re.sub(r"\s+", " ", text)

    return text.strip()
    
def extract_text_from_uploaded_pdf(file):
    reader = PdfReader(BytesIO(file.read()))

    text = ""

    for page in reader.pages:
        text += page.extract_text() or ""

    return text
    
def extract_text_from_uploaded_txt(file):
    text = file.read().decode("utf-8")
    return text

if __name__ == "__main__":
    resume_text = extract_text_from_txt("uploads/sample_resume.txt")

    print("Extracted resume text:")
    print(resume_text)

if __name__ == "__main__":
    resume_text = extract_text_from_pdf("uploads/Jiang_Resume.pdf")

    print("Extracted resume text:")
    print(resume_text)
    cleaned_text = clean_resume_text(resume_text)

    print("\nCleaned resume text:")
    print(cleaned_text)