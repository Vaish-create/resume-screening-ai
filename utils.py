import fitz  # PyMuPDF

def extract_text(pdf_path):
    doc = fitz.open(pdf_path)
    text = ""
    for page in doc:
        text += page.get_text()
    return text


skills = ["python", "machine learning", "nlp", "deep learning", "sql"]

def extract_skills(text):
    text = text.lower()
    found = []
    for skill in skills:
        if skill in text:
            found.append(skill)
    return found
