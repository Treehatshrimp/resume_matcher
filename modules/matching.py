import json
from database.database import get_all_jobs
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from modules.resume_processing import extract_text_from_pdf, clean_resume_text


def get_jobs_for_matching():
    jobs = get_all_jobs()
    return jobs


def prepare_job_text(job):
    title = job[1]
    qualifications = json.loads(job[7])

    job_text = title + " " + qualifications

    return job_text

def match_jobs(resume_text):
    jobs = get_jobs_for_matching()

    job_texts = []

    for job in jobs:
        job_text = prepare_job_text(job)
        job_texts.append(job_text)

    documents = [resume_text] + job_texts

    vectorizer = TfidfVectorizer(stop_words="english")

    tfidf_matrix = vectorizer.fit_transform(documents)

    similarity_scores = cosine_similarity(
        tfidf_matrix[0:1],
        tfidf_matrix[1:]
    ).flatten()

    return list(zip(jobs, similarity_scores))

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