import fitz
import re

def extract_pdf_content(pdf_path):
    doc = fitz.open(pdf_path)

    sentences = []
    tables = set()
    figures = set()

    for page_num, page in enumerate(doc):
        text = page.get_text()

        for s in re.split(r'(?<=[.!?])\s+', text):
            if len(s) > 40:
                sentences.append({
                    "text": s.strip(),
                    "page": page_num + 1
                })

        tables.update(re.findall(r"Table\s+\d+", text))
        figures.update(re.findall(r"Figure\s+\d+", text))

    return sentences, sorted(tables), sorted(figures)
