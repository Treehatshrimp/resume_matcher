from processors.job_text_processor import JobTextProcessor


def test_prepare_job_text():
    processor = JobTextProcessor()

    job = (
        1,
        "Software Engineer",
        "Agency",
        "Department",
        "Location",
        "URL",
        "Description",
        '"Python and SQL"'
    )

    result = processor.prepare_job_text(job)

    assert result == "Software Engineer Python and SQL"

def test_prepare_job_text_different_job():
    processor = JobTextProcessor()

    job = (
        2,
        "Data Analyst",
        "Agency",
        "Department",
        "Location",
        "URL",
        "Description",
        '"Excel and Python"'
    )

    result = processor.prepare_job_text(job)

    assert result == "Data Analyst Excel and Python"

def test_prepare_job_text_with_special_characters():
    processor = JobTextProcessor()

    job = (
        3,
        "Software Developer",
        "Agency",
        "Department",
        "Location",
        "URL",
        "Description",
        '"C++, C#, and .NET"'
    )

    result = processor.prepare_job_text(job)

    assert result == "Software Developer C++, C#, and .NET"
def test_prepare_job_text_empty_qualifications():
    processor = JobTextProcessor()

    job = (
        4,
        "Web Developer",
        "Agency",
        "Department",
        "Location",
        "URL",
        "Description",
        '""'
    )

    result = processor.prepare_job_text(job)

    assert result == "Web Developer "
    
def test_prepare_job_text_with_long_qualifications():
    processor = JobTextProcessor()

    job = (
        5,
        "Cybersecurity Analyst",
        "Agency",
        "Department",
        "Location",
        "URL",
        "Description",
        '"Python, Linux, network security, penetration testing, and risk assessment"'
    )

    result = processor.prepare_job_text(job)

    assert result == (
        "Cybersecurity Analyst "
        "Python, Linux, network security, penetration testing, and risk assessment"
    )