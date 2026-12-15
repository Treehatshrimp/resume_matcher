from abc import ABC, abstractmethod

class MatchingStrategy(ABC):

    @abstractmethod
    def calculate_similarity(self, resume_text, job_texts):
        pass