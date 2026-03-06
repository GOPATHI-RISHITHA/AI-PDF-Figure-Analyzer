from flask import Flask, render_template, request
from reference_mapper import map_references
from pdf_renderer import render_pdf_pages
import os

app = Flask(__name__)

UPLOAD_FOLDER = "uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

@app.route("/")
def index():
    return render_template("index.html")


@app.route("/upload", methods=["GET", "POST"])
def upload_pdf():

    if request.method == "GET":
        return render_template("upload.html")

    if "pdf" not in request.files:
        return "No PDF uploaded"

    file = request.files["pdf"]

    if file.filename == "":
        return "No file selected"

    pdf_path = os.path.join(UPLOAD_FOLDER, file.filename)

    file.save(pdf_path)

    # Run AI reference mapping
    results = map_references(pdf_path)

    # Generate preview images
    pages = render_pdf_pages(pdf_path)

    print("Preview pages generated:", pages)

    return render_template(
        "dashboard.html",
        results=results,
        pages=pages,
        document_name=file.filename,
        total_tables=len([r for r in results if r["type"] == "Table"]),
        total_figures=len([r for r in results if r["type"] == "Figure"])
    )


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)