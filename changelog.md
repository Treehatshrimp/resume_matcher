# Project Change Log

This document describes the differences between the original Project 1A design and the Project 1B implementation.

## 1. Matching Algorithm

**Original Design:**
- Hybrid matching using TF-IDF and cosine similarity.
- Semantic matching using Sentence Transformers.
- Qualification rules to evaluate experience, education, and certifications.
- Keywords were intended to receive the highest priority.

**Implemented Version:**
- Uses TF-IDF and cosine similarity to compare resume text with job titles and qualification summaries.

**Reason for Change:**
- The TF-IDF approach was simpler to implement and test.
- It allowed the core matching system to be completed within the project timeframe.
- Semantic matching and qualification-rule scoring were deferred for future development.

## 2. User Interface

**Original Design:**
- A possible Flask-based web interface.

**Implemented Version:**
- A command-line interface (CLI) using Python's input() and print() functions.

**Reason for Change:**
- The CLI allowed the main functionality to be implemented and tested without additional web development.
- Flask integration was deferred to keep the initial implementation manageable.

## 3. Resume Processing

**Original Design:**
- Accept text-based PDF resumes.
- Use pypdf for PDF text extraction.
- Scanned PDF support and OCR were outside the initial scope.

**Implemented Version:**
- Uses pypdf to extract text from PDF resumes.
- Cleans extracted text before matching.
- Accepts a PDF file path through the command line.

**Reason for Change:**
- This follows the original design while keeping resume processing straightforward.

## 4. Job Ingestion and Storage

**Original Design:**
- Retrieve job postings from the USAJOBS API.
- Store job postings in an SQLite database.
- Avoid duplicate records using job IDs.

**Implemented Version:**
- Uses the USAJOBS API to retrieve job postings.
- Stores job information in SQLite.
- Uses job IDs as primary keys and INSERT OR REPLACE to handle existing records.

**Reason for Change:**
- The implementation follows the original design.
- SQLite provides a simple way to persist job postings locally.

## 5. Application Workflow

**Original Design:**
- Separate modules for job ingestion, resume processing, matching, and results.
- Job ingestion and matching operate as separate processes.

**Implemented Version:**
- Uses separate Python modules for job ingestion, resume processing, and matching.
- main.py coordinates resume processing, matching, ranking, and displaying results.
- Job ingestion is run separately to populate the database.

**Reason for Change:**
- This keeps the application modular while allowing the core workflow to run through one command.


