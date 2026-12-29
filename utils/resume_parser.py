import pymupdf

def extract_resume_text(pdf_path):

    document = pymupdf.open(pdf_path)

    resume_text = ""

    for page in document:
        resume_text += page.get_text()

    document.close()

    return resume_text