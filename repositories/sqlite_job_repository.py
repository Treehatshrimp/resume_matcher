from interfaces.job_repository import JobRepository
from database.database import get_all_jobs


class SQLiteJobRepository(JobRepository):

    def get_all_jobs(self):
        return get_all_jobs()
