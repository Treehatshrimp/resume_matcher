from abc import ABC, abstractmethod


class JobRepository(ABC):

    @abstractmethod
    def get_all_jobs(self):
        pass
