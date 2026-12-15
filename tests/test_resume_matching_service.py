
from services.resume_matching_service import ResumeMatchingService


# Fake repository: returns sample jobs instead of accessing SQLite.
class MockJobRepository:

    def __init__(self, jobs):
        self.jobs = jobs
        self.called = False

    def get_all_jobs(self):
        self.called = True
        return self.jobs


# Fake strategy: returns predetermined scores instead of running TF-IDF.
class MockMatchingStrategy:

    def __init__(self, scores):
        self.scores = scores
        self.received_resume = None
        self.received_job_texts = None

    def calculate_similarity(self, resume_text, job_texts):
        self.received_resume = resume_text
        self.received_job_texts = job_texts
        return self.scores


def create_job(job_id, title, qualifications):
    return (
        job_id,
        title,
        "Agency",
        "Department",
        "Location",
        "URL",
        "Description",
        f'"{qualifications}"'
    )


# TEST 1: Service returns jobs paired with similarity scores.
def test_match_jobs_returns_results():
    jobs = [
        create_job(1, "Software Engineer", "Python"),
        create_job(2, "Data Analyst", "SQL")
    ]

    repository = MockJobRepository(jobs)
    strategy = MockMatchingStrategy([0.95, 0.80])

    service = ResumeMatchingService(repository, strategy)

    results = service.match_jobs("Python developer")

    assert len(results) == 2
    assert results[0] == (jobs[0], 0.95)
    assert results[1] == (jobs[1], 0.80)


# TEST 2: Service retrieves jobs from the repository.
def test_match_jobs_calls_repository():
    repository = MockJobRepository([])
    strategy = MockMatchingStrategy([])

    service = ResumeMatchingService(repository, strategy)

    service.match_jobs("Python developer")

    assert repository.called is True


# TEST 3: Service passes resume text to the matching strategy.
def test_match_jobs_passes_resume_text():
    repository = MockJobRepository([])
    strategy = MockMatchingStrategy([])

    service = ResumeMatchingService(repository, strategy)

    service.match_jobs("Experienced Python developer")

    assert strategy.received_resume == "Experienced Python developer"


# TEST 4: Service handles an empty job list.
def test_match_jobs_with_no_jobs():
    repository = MockJobRepository([])
    strategy = MockMatchingStrategy([])

    service = ResumeMatchingService(repository, strategy)

    results = service.match_jobs("Python developer")

    assert results == []


# TEST 5: Service prepares job text before matching.
def test_match_jobs_prepares_job_text():
    jobs = [
        create_job(1, "Software Engineer", "Python and SQL")
    ]

    repository = MockJobRepository(jobs)
    strategy = MockMatchingStrategy([0.90])

    service = ResumeMatchingService(repository, strategy)

    service.match_jobs("Python developer")

    assert strategy.received_job_texts == [
        "Software Engineer Python and SQL"
    ]


# TEST 6: Service passes prepared job texts to the strategy.
def test_match_jobs_passes_job_texts():
    jobs = [
        create_job(1, "Web Developer", "HTML and CSS"),
        create_job(2, "Database Administrator", "SQL")
    ]

    repository = MockJobRepository(jobs)
    strategy = MockMatchingStrategy([0.85, 0.75])

    service = ResumeMatchingService(repository, strategy)

    service.match_jobs("Web developer")

    assert strategy.received_job_texts == [
        "Web Developer HTML and CSS",
        "Database Administrator SQL"
    ]


# TEST 7: Service handles a single job.
def test_match_jobs_with_one_job():
    jobs = [create_job(1, "Python Developer", "Python")]

    repository = MockJobRepository(jobs)
    strategy = MockMatchingStrategy([0.99])

    service = ResumeMatchingService(repository, strategy)

    results = service.match_jobs("Python developer")

    assert len(results) == 1
    assert results[0][1] == 0.99


# TEST 8: Service handles a zero similarity score.
def test_match_jobs_with_zero_similarity():
    jobs = [create_job(1, "Java Developer", "Java")]

    repository = MockJobRepository(jobs)
    strategy = MockMatchingStrategy([0.0])

    service = ResumeMatchingService(repository, strategy)

    results = service.match_jobs("Python developer")

    assert results[0][1] == 0.0


# TEST 9: Service handles a perfect similarity score.
def test_match_jobs_with_perfect_similarity():
    jobs = [create_job(1, "Python Developer", "Python")]

    repository = MockJobRepository(jobs)
    strategy = MockMatchingStrategy([1.0])

    service = ResumeMatchingService(repository, strategy)

    results = service.match_jobs("Python developer")

    assert results[0][1] == 1.0


# TEST 10: Service returns an empty result when no jobs exist.
def test_match_jobs_returns_empty_list():
    repository = MockJobRepository([])
    strategy = MockMatchingStrategy([])

    service = ResumeMatchingService(repository, strategy)

    results = service.match_jobs("Data analyst")

    assert isinstance(results, list)
    assert len(results) == 0
