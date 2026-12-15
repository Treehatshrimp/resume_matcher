from services.resume_matching_service import ResumeMatchingService
from repositories.sqlite_job_repository import SQLiteJobRepository
from strategies.tfidf_matching_strategy import TfidfMatchingStrategy
from modules.resume_processing import extract_text_from_pdf, clean_resume_text


def match_jobs(resume_text):
    repository = SQLiteJobRepository()
    strategy = TfidfMatchingStrategy()

    service = ResumeMatchingService(repository, strategy)

    return service.match_jobs(resume_text)

if __name__ == "__main__":
    resume_text = extract_text_from_pdf("uploads/Jiang_Resume.pdf")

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