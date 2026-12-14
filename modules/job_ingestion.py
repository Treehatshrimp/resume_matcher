import requests
import os
from dotenv import load_dotenv
from database.database import create_table, save_jobs

# Load credentials from .env
load_dotenv()

# USAJOBS API information
url = "https://data.usajobs.gov/api/search"

api_key = os.getenv("USAJOBS_API_KEY")
email = os.getenv("USAJOBS_EMAIL")

print("API key loaded:", bool(api_key))
print("Email loaded:", bool(email))

# Required authentication headers
headers = {
    "Host": "data.usajobs.gov",
    "User-Agent": email,
    "Authorization-Key": api_key
}

# Search keywords for IT and Computer Science jobs
search_keywords = [
    "Software Engineer",
    "Software Developer",
    "Web Developer",
    "IT Specialist",
    "Cybersecurity",
    "Systems Administrator",
    "Network Engineer",
    "Database Administrator",
    "Data Analyst",
    "Computer Scientist"
]

# Number of jobs to request for each keyword
results_per_page = 20

# Store all jobs from each keyword search
all_jobs = []

# Search using each keyword
for keyword in search_keywords:

    print("\nSearching for:", keyword)

    params = {
        "Keyword": keyword,
        "ResultsPerPage": results_per_page,
        "Fields": "Full"
    }

    response = requests.get(
        url,
        headers=headers,
        params=params,
        timeout=20
    )

    if response.status_code != 200:
        print("Status:", response.status_code)
        print("Response:", response.text)

    response.raise_for_status()

    data = response.json()

    search_result = data["SearchResult"]
    jobs = search_result["SearchResultItems"]

    print("Jobs returned:", len(jobs))

    all_jobs.extend(jobs)

print("\nTotal jobs collected:", len(all_jobs))

#Database initialize
job_records = {}

# Check whether any jobs were returned
if len(all_jobs) > 0:
    for job in all_jobs:
        # Access the job description dictionary
        job_details = job["MatchedObjectDescriptor"]

        # Extract individual information
        job_id = job_details["PositionID"]
        title = job_details["PositionTitle"]
        agency = job_details["OrganizationName"]
        department = job_details["DepartmentName"]
        location = job_details["PositionLocationDisplay"]
        url = job_details["PositionURI"]
        description = job_details["PositionFormattedDescription"]
        qualifications = job_details["QualificationSummary"]

        # Add information to a record
        job_record = {
            "job_id": job_id,
            "title": title,
            "agency": agency,
            "department": department,
            "location": location,
            "url": url,
            "description": description,
            "qualifications": qualifications
        }

        # Add the record to our list
        job_records[job_id] = job_record

        # Display the information
        print("Job ID:", job_id)
        print("Job Title:", title)
        print("Agency:", agency)
        print("Department:", department)
        print("Location:", location)
        print("Application URL:", url)
        print("Description available:", bool(description))
        print("Qualifications available:", bool(qualifications))

    print("Total job records:", len(job_records))

else:
    print("No jobs found.")
    
# Convert dictionary values into a list
job_records = list(job_records.values())

print("Unique job records:", len(job_records))
# Save jobs to SQLite
create_table()
save_jobs(job_records)

print("Jobs saved to database successfully!")