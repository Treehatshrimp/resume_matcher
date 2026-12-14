import sqlite3
import json

def connect_db():
    connection = sqlite3.connect("database/jobs.db")
    return connection

def create_table():
    connection = connect_db()
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS jobs (
            job_id TEXT PRIMARY KEY,
            title TEXT,
            agency TEXT,
            department TEXT,
            location TEXT,
            url TEXT,
            description TEXT,
            qualifications TEXT
        )
    """)

    connection.commit()
    connection.close()
def save_jobs(job_records):
    connection = connect_db()
    cursor = connection.cursor()

    for job in job_records:
        cursor.execute("""
            INSERT OR REPLACE INTO jobs (
                job_id, title, agency, department,
                location, url, description, qualifications
            )
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            job["job_id"],
            job["title"],
            job["agency"],
            job["department"],
            job["location"],
            job["url"],
            json.dumps(job["description"]),
            json.dumps(job["qualifications"])
        ))

    connection.commit()
    connection.close()
def get_all_jobs():
    connection = connect_db()
    cursor = connection.cursor()

    cursor.execute("SELECT * FROM jobs")

    jobs = cursor.fetchall()

    connection.close()

    return jobs
if __name__ == "__main__":
    create_table()

    jobs = get_all_jobs()

    print("Jobs retrieved:", len(jobs))

    for job in jobs:
        print("Job Title:", job[1])