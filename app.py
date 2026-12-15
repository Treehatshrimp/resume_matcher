from flask import Flask, render_template, request
from modules.matching import match_jobs
from modules.resume_processing import (
    extract_text_from_uploaded_pdf,
    extract_text_from_uploaded_txt,
    clean_resume_text
)
from pypdf.errors import PdfReadError

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")


@app.route("/match", methods=["POST"])
def match():

    if "resume" not in request.files:
        return "No file was uploaded.", 400

    resume = request.files["resume"]

    if resume.filename == "":
        return "Please select a file.", 400

    filename = resume.filename.lower()

    if filename.endswith(".pdf"):
        try:
            resume_text = extract_text_from_uploaded_pdf(resume)
        except PdfReadError:
            return "Invalid PDF file. Please upload a valid text-based PDF.", 400

    elif filename.endswith(".txt"):
        resume_text = extract_text_from_uploaded_txt(resume)

    else:
        return "Please upload a text-based PDF and TXT file.", 400
    
    if not resume_text.strip():
        return "Please upload a text-based PDF and TXT file.", 400
    cleaned_resume = clean_resume_text(resume_text)

    matches = match_jobs(cleaned_resume)

    ranked_jobs = sorted(
        matches,
        key=lambda item: item[1],
        reverse=True
    )

    return render_template(
        "results.html",
        ranked_jobs=ranked_jobs[:5]
    )


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=False)
