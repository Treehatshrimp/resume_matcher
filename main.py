from modules.resume_processing import extract_text_from_pdf, clean_resume_text
from modules.matching import match_jobs

print("Resume-to-Job Matching System")
resume_path = input("Enter the path to your resume PDF: ")

resume_text = extract_text_from_pdf(resume_path)

cleaned_resume = clean_resume_text(resume_text)

matches = match_jobs(cleaned_resume)

ranked_jobs = sorted(
    matches,
    key=lambda item: item[1],
    reverse=True
)

print("\nTop 5 Matching Jobs:")

for job, score in ranked_jobs[:5]:
    print("----------------------------")
    print("Job Title:", job[1])
    print("Agency:", job[2])
    print("Location:", job[4])
    print("Similarity:", round(score * 100, 2), "%")
    print("URL:", job[5])