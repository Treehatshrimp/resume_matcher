# Resume-to-Job Matching System

## Project Description

The Resume-to-Job Matching System is a Python application that compares a user's resume against job postings collected from the USAJOBS API.

The system extracts text from a PDF resume, cleans the text, and uses TF-IDF and cosine similarity to calculate how closely the resume matches each job posting.

Job postings are stored in an SQLite database. The system ranks the jobs based on their similarity scores and displays the top five matches.

## Features

- Collects job postings from the USAJOBS API.
- Stores job postings in an SQLite database.
- Accepts PDF resumes as user input.
- Extracts text from PDF files using pypdf.
- Cleans extracted resume text before matching.
- Uses TF-IDF to convert text into numerical representations.
- Uses cosine similarity to compare resumes with job postings.
- Ranks job postings by similarity score.
- Displays the top five matching jobs, including job title, agency, location, similarity score, and URL.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python 3.12 | Main programming language |
| USAJOBS API | Retrieves job postings |
| Requests | Sends HTTP requests to the USAJOBS API |
| SQLite | Stores job postings |
| pypdf | Extracts text from PDF resumes |
| scikit-learn | Provides TF-IDF and cosine similarity |
| python-dotenv | Loads API credentials from the .env file |
| python | Standard library modules such as json, sqlite3, and re |

## Project Structure

```text
project_1/
│
├── main.py
├── config.py
├── requirements.txt
├── .env
├── .gitignore
│
├── modules/
│   ├── __init__.py
│   ├── job_ingestion.py
│   ├── resume_processing.py
│   ├── matching.py
│   └── results.py
│
├── database/
│   ├── __init__.py
│   ├── database.py
│   └── jobs.db
│
└── uploads/
    └── sample_resume.txt
```

## Installation

1. Clone the repository:

   ```bash
   git clone <your-private-repository-url>
   cd project_1
   conda create --name resume_matcher python=3.12
   conda activate resume_matcher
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

1. Make sure your Conda environment is activated:

   ```bash
   conda activate resume_matcher
   ```

2. Run the application from the project root directory:

   ```bash
   python main.py
   ```

3. When prompted, enter the path to your PDF resume:

   ```text
   uploads/example_resume.pdf
   ```

4. The application will display the top five matching job postings, including their titles, agencies, locations, similarity scores, and URLs.

## Notes

- The application currently supports text-based PDF resumes.
- Scanned PDFs requiring OCR are not supported.
- Job postings must be collected and stored in the SQLite database before matching.
- Similarity scores represent text similarity, not the probability of getting hired.

## Level 1 Architecture
```mermaid
flowchart TD
    U[User]
    S[Resume-to-Job Matching System]
    API[USAJOBS API]
    DB[(SQLite Database)]

    U -->|Provides PDF resume| S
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
    U -->|PDF resume path| RP
    RP -->|Cleaned resume text| MM
    MM -->|Ranked job matches| R
    R -->|Top 5 matching jobs| U
```

## Level 3 Architecture

```mermaid
flowchart TD
    A([Start])
    B[User enters PDF resume path]
    C[Extract text using pypdf]
    D[Clean resume text]
    E[Retrieve stored jobs from SQLite]
    F[Extract job titles and qualifications]
    G[Combine resume and job text]
    H[Convert text into TF-IDF vectors]
    I[Calculate cosine similarity]
    J[Pair jobs with similarity scores]
    K[Sort jobs by score]
    L[Select top 5 jobs]
    M[Display job title, agency, location, score, and URL]
    N([End])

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
    L --> M
    M --> N
```