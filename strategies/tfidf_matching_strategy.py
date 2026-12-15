from interfaces.matching_strategy import MatchingStrategy
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


class TfidfMatchingStrategy(MatchingStrategy):

    def calculate_similarity(self, resume_text, job_texts):

        documents = [resume_text] + job_texts

        vectorizer = TfidfVectorizer(stop_words="english")

        tfidf_matrix = vectorizer.fit_transform(documents)

        similarity_scores = cosine_similarity(
            tfidf_matrix[0:1],
            tfidf_matrix[1:]
        ).flatten()

        return similarity_scores