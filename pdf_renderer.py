import fitz
import os

def render_pdf_pages(pdf_path):

    output_dir = "static/pdf_pages"
    os.makedirs(output_dir, exist_ok=True)

    doc = fitz.open(pdf_path)

    image_paths = []

    for page_num in range(len(doc)):

        page = doc.load_page(page_num)

        pix = page.get_pixmap()

        file_name = f"page_{page_num+1}.png"

        full_path = os.path.join(output_dir, file_name)

        pix.save(full_path)

        image_paths.append(f"pdf_pages/{file_name}")

    return image_paths