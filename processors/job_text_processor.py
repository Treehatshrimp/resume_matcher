
import json


class JobTextProcessor:

    def prepare_job_text(self, job):
        title = job[1]
        qualifications = json.loads(job[7])

        job_text = title + " " + qualifications

        return job_text
