from processors.job_text_processor import JobTextProcessor
from interfaces.job_repository import JobRepository
from interfaces.matching_strategy import MatchingStrategy

class ResumeMatchingService:

    def __init__(
    self,
    job_repository: JobRepository,
    matching_strategy: MatchingStrategy
    ):
        self.job_repository = job_repository
        self.matching_strategy = matching_strategy
        self.job_text_processor = JobTextProcessor()

    def match_jobs(self, resume_text):
        jobs = self.job_repository.get_all_jobs()

        job_texts = []

        for job in jobs:
            job_text = self.job_text_processor.prepare_job_text(job)
            job_texts.append(job_text)

        similarity_scores = self.matching_strategy.calculate_similarity(
            resume_text,
            job_texts
        )

        return list(zip(jobs, similarity_scores))