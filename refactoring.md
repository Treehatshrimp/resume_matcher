# Refactoring Documentation

## 1. Overview

The purpose of this refactoring was to improve the structure and maintainability of the resume-to-job matching system.

The original implementation performed several responsibilities in the same module. The refactored implementation separates these responsibilities into different classes and uses interfaces to reduce dependencies between components.

The two SOLID principles implemented are:

- Single Responsibility Principle (SRP)
- Dependency Inversion Principle (DIP)

## 2. Single Responsibility Principle (SRP)

### What it means

The Single Responsibility Principle states that a class should have one primary responsibility and one reason to change.

### Why I chose it

The original matching implementation combined multiple tasks, including retrieving jobs from the database, preparing job descriptions, calculating similarity scores, and returning results.

Separating these tasks makes the system easier to understand, test, and maintain.

### Before refactoring

The matching module handled several responsibilities together:

```python
def match_jobs(resume_text):
    jobs = get_all_jobs()

    job_texts = []

    for job in jobs:
        title = job[1]
        qualifications = json.loads(job[7])
        job_texts.append(title + " " + qualifications)

    documents = [resume_text] + job_texts

    vectorizer = TfidfVectorizer(stop_words="english")
    tfidf_matrix = vectorizer.fit_transform(documents)

    scores = cosine_similarity(
        tfidf_matrix[0:1],
        tfidf_matrix[1:]
    ).flatten()

    return list(zip(jobs, scores))
```

### After refactoring

Responsibilities are now separated:

- `SQLiteJobRepository` retrieves jobs from the database.
- `JobTextProcessor` prepares job text.
- `TfidfMatchingStrategy` calculates similarity scores.
- `ResumeMatchingService` coordinates the matching process.

For example, `JobTextProcessor` is responsible only for preparing job text:

```python
class JobTextProcessor:

    def prepare_job_text(self, job):
        title = job[1]
        qualifications = json.loads(job[7])

        job_text = title + " " + qualifications

        return job_text
```

This separation means changes to job text processing do not require changes to the matching strategy or database repository.

## 3. Dependency Inversion Principle (DIP)

### What it means

The Dependency Inversion Principle states that high-level modules should depend on abstractions rather than concrete implementations.

### Why I chose it

The matching service originally depended directly on specific implementations.

Using interfaces allows the service to work with different repository and matching strategy implementations without needing to change its core logic.

### Before refactoring

The matching logic depended directly on concrete functions and libraries:

```python
def match_jobs(resume_text):
    jobs = get_all_jobs()

    # Prepare job text and calculate TF-IDF similarity.
```

This made it harder to replace the database or matching algorithm independently.

### After refactoring

Two interfaces were introduced:

- `JobRepository`
- `MatchingStrategy`

The service receives these dependencies through its constructor:

```python
class ResumeMatchingService:

    def __init__(
        self,
        job_repository: JobRepository,
        matching_strategy: MatchingStrategy
    ):
        self.job_repository = job_repository
        self.matching_strategy = matching_strategy
        self.job_text_processor = JobTextProcessor()
```

The concrete implementations are supplied separately:

```python
def match_jobs(resume_text):
    repository = SQLiteJobRepository()
    strategy = TfidfMatchingStrategy()

    service = ResumeMatchingService(repository, strategy)

    return service.match_jobs(resume_text)
```

This allows the matching service to use different repository or matching strategy implementations without changing its matching logic.

It also makes unit testing easier because mock repositories and mock matching strategies can be supplied instead of using the actual database or TF-IDF implementation.

## 4. Benefits of Refactoring

The refactoring provides several benefits:

1. **Maintainability:** Each class has a clearly defined responsibility.
2. **Testability:** Components can be tested independently using mock dependencies.
3. **Flexibility:** Different matching strategies or repository implementations can be introduced.
4. **Readability:** The code is organized into smaller, more understandable components.
5. **Extensibility:** New functionality