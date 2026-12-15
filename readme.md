# Resume-to-Job Matching System

## Project Description

The Resume-to-Job Matching System is a Python web application that compares a user's resume against job postings collected from the USAJOBS API.

The system extracts and cleans text from uploaded PDF or TXT resumes. It uses TF-IDF and cosine similarity to calculate how closely each resume matches available job postings.

Job postings are stored in an SQLite database. The system ranks the jobs based on their similarity scores and displays the top five matches through a Flask web interface.

This project also demonstrates software design principles, including the Single Responsibility Principle (SRP) and Dependency Inversion Principle (DIP).

## Features

- Collects job postings from the USAJOBS API.
- Stores job postings in an SQLite database.
- Accepts PDF and TXT resumes through a web interface.
- Extracts text from PDF files using pypdf.
- Cleans extracted resume text before matching.
- Uses TF-IDF to convert text into numerical representations.
- Uses cosine similarity to compare resumes with job postings.
- Ranks job postings by similarity score.
- Displays the top five matching jobs, including job title, agency, location, similarity score, and URL.
- Separates database access, text processing, and matching logic into different classes.
- Uses interfaces to support interchangeable repository and matching strategy implementations.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python 3.12 | Main programming language |
| Flask | Web application |
| USAJOBS API | Retrieves job postings |
| Requests | Sends HTTP requests to the USAJOBS API |
| SQLite | Stores job postings |
| pypdf | Extracts text from PDF resumes |
| scikit-learn | Provides TF-IDF and cosine similarity |
| python-dotenv | Loads API credentials from the `.env` file |
| pytest | Runs automated tests |
| Docker | Packages the application into a container |
| GitHub Actions | Automates testing through CI |

## Project Structure

```text
project_1/
│
├── app.py
├── config.py
├── requirements.txt
├── README.md
├── REFACTORING.md
├── Dockerfile
├── .gitignore
│
├── .github/
│   └── workflows/
│       └── tests.yml
│
├── modules/
│   ├── __init__.py
│   ├── job_ingestion.py
│   ├── resume_processing.py
│   ├── matching.py
│   └── results.py
│
├── interfaces/
│   ├── __init__.py
│   ├── job_repository.py
│   └── matching_strategy.py
│
├── processors/
│   ├── __init__.py
│   └── job_text_processor.py
│
├── repositories/
│   ├── __init__.py
│   └── sqlite_job_repository.py
│
├── services/
│   ├── __init__.py
│   └── resume_matching_service.py
│
├── strategies/
│   ├── __init__.py
│   └── tfidf_matching_strategy.py
│
├── database/
│   ├── __init__.py
│   ├── database.py
│   └── jobs.db
│
├── templates/
├── static/
├── uploads/
│
├── diagrams/
│   ├── class_diagram.drawio
│   ├── class_diagram.png
│   ├── sequence_diagram.drawio
│   └── sequence_diagram.png
│
└── tests/
    ├── test_job_text_processor.py
    ├── test_resume_matching_service.py
    └── test_tfidf_matching_strategy.py
```

## Installation

1. Clone the repository:

   ```bash
   git clone <your-private-repository-url>
   cd project_1
   ```

2. Create and activate the Conda environment:

   ```bash
   conda create --name resume_matcher python=3.12
   conda activate resume_matcher
   ```

3. Install the dependencies:

   ```bash
   pip install -r requirements.txt
   ```

## Configuration

The application requires USAJOBS API credentials to retrieve job postings.

1. Create a `.env` file in the project root directory.
2. Add your USAJOBS API credentials:

   ```text
   USAJOBS_API_KEY=your_api_key
   USAJOBS_EMAIL=your_registered_email
   ```

3. Replace the placeholder values with your own credentials.

The `.env` file is excluded from Git using `.gitignore` to protect API credentials.

## How to Run

### 1. Collect Job Postings

Make sure your Conda environment is activated and run the ingestion module from the project root:

```bash
python -m modules.job_ingestion
```

This retrieves job postings from the USAJOBS API and stores them in the SQLite database.

### 2. Start the Web Application

Run:

```bash
python app.py
```

Open the following address in your web browser:

```text
http://127.0.0.1:5000
```

Upload a PDF or TXT resume through the web interface to view the top five matching job postings.

## Automated Tests

The project uses pytest to test individual components and the matching service.

The test suite currently contains 20 test cases across three test files:

| Test File | Number of Tests | Purpose |
|---|---:|---|
| `test_job_text_processor.py` | 5 | Tests job text preparation |
| `test_resume_matching_service.py` | 10 | Tests matching service behavior using mock dependencies |
| `test_tfidf_matching_strategy.py` | 5 | Tests TF-IDF similarity calculations |
| **Total** | **20** | |

Run the complete test suite from the project root:

```bash
python -m pytest -v
```

The tests use mock repositories and matching strategies to test the service without requiring actual database access or TF-IDF calculations.

## Software Design Principles

This project implements two SOLID principles:

### Single Responsibility Principle (SRP)

Each class has a specific responsibility:

- `JobTextProcessor` prepares job text.
- `SQLiteJobRepository` retrieves jobs from SQLite.
- `TfidfMatchingStrategy` calculates similarity scores.
- `ResumeMatchingService` coordinates the matching process.

### Dependency Inversion Principle (DIP)

The `ResumeMatchingService` depends on the `JobRepository` and `MatchingStrategy` interfaces rather than directly depending on specific implementations.

This allows different repository and matching strategy implementations to be supplied without changing the service's core matching logic.

See [REFACTORING.md](REFACTORING.md) for a more detailed explanation and before-and-after code examples.

## UML Diagrams

The project includes two UML diagrams:

- **Class Diagram:** Shows the classes, interfaces, and relationships between components.
- **Sequence Diagram:** Shows the interactions between the user, Flask application, matching module, service, repository, database, processor, and matching strategy.

The editable diagrams and exported PNG images are located in the `diagrams/` directory.

## Docker

Build the Docker image:

```bash
docker build -t resume-matcher .
```

Run the container:

```bash
docker run -p 5000:5000 --env-file .env resume-matcher
```

Open the application at:

```text
http://127.0.0.1:5000
```

## Continuous Integration

GitHub Actions is used to automatically run the project's tests when changes are pushed to the repository.

The workflow is located at:

```text
.github/workflows/tests.yml
```

It installs the project dependencies and runs:

```bash
python -m pytest -v
```

## Notes

- The application supports text-based PDF and TXT resumes.
- Scanned PDFs requiring OCR are not supported.
- Job postings must be collected and stored in the SQLite database before matching.
- Similarity scores represent text similarity, not the probability of getting hired.
- API credentials must be stored in `.env` and must not be committed to the repository.
- The SQLite database and uploaded resumes should not be committed if they contain personal or sensitive information.

## Level 1 Architecture

```mermaid
flowchart TD
    U[User]
    S[Resume-to-Job Matching System]
    API[USAJOBS API]
    DB[(SQLite Database)]

    U -->|Provides resume| S
    S -->|Requests job postings| API
    API -->|Returns job posting data| S
    S -->|Stores job records| DB
    DB -->|Provides stored job records| S
    S -->|Displays top 5 matching jobs| U
```

## Level 2 Architecture

```mermaid
flowchart TD
    U[User]

    subgraph System[Resume-to-Job Matching System]
        JI[Job Ingestion Module]
        RP[Resume Processing Module]
        MM[Matching Module]
        R[Results Display]
    end

    API[USAJOBS API]
    DB[(SQLite Database)]

    API -->|Job posting data| JI
    JI -->|Saves job records| DB
    DB -->|Stored job records| MM
    U -->|Uploaded resume| RP
    RP -->|Cleaned resume text| MM
    MM -->|Ranked job matches| R
    R -->|Top 5 matching jobs| U
```

## Level 3 Architecture

```mermaid
flowchart TD
    A([Start])
    B[User uploads PDF or TXT resume]
    C[Extract resume text]
    D[Clean resume text]
    E[Retrieve stored jobs through JobRepository]
    F[Prepare job text using JobTextProcessor]
    G[Calculate similarity using MatchingStrategy]
    H[Pair jobs with similarity scores]
    I[Sort jobs by score]
    J[Select top 5 jobs]
    K[Display matching jobs]
    L([End])

    A --> B
    B --> C
    C --> D
    D --> E
    E --> F
    F --> G
    G --> H
    H --> I
    I --> J
    J --> K
    K --> L
```

## Run with Docker Hub

Pull the image:

```bash
docker pull zeromax000/resume-matcher:latest