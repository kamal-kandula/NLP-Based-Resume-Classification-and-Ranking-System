"""Resume relevance ranking using TF-IDF and Sentence-Transformer similarity."""

import joblib
from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity


class ResumeRanker:
    def __init__(self, semantic_model_name="all-mpnet-base-v2"):
        # The fitted vectorizer must come from the same training run as the classifier.
        self.vectorizer = joblib.load("models/vectorizer.pkl")
        self.sbert_model = SentenceTransformer(semantic_model_name)

    @staticmethod
    def _normalize(scores):
        """Scale scores safely; an all-zero vector stays all zero."""
        maximum = float(scores.max()) if len(scores) else 0.0
        return scores / maximum if maximum > 0 else scores

    def rank_resumes_tfidf(self, job_description, resumes):
        """Rank resume texts by TF-IDF cosine similarity to a job description."""
        if not resumes:
            return [], []
        matrix = self.vectorizer.transform([job_description, *resumes])
        scores = cosine_similarity(matrix[0], matrix[1:]).ravel()
        return scores.argsort()[::-1], scores

    def rank_resumes_sbert(self, job_description, resumes):
        """Rank resume texts by Sentence-Transformer cosine similarity."""
        if not resumes:
            return [], []
        embeddings = self.sbert_model.encode(
            [job_description, *resumes], convert_to_numpy=True
        )
        scores = cosine_similarity(embeddings[0:1], embeddings[1:]).ravel()
        return scores.argsort()[::-1], scores

    def hybrid_ranking(self, job_description, resumes, classification_scores=None):
        """Combine lexical and semantic relevance, optionally adding classifier confidence."""
        if not resumes:
            return [], []

        _, tfidf_scores = self.rank_resumes_tfidf(job_description, resumes)
        _, semantic_scores = self.rank_resumes_sbert(job_description, resumes)

        tfidf_scores = self._normalize(tfidf_scores)
        semantic_scores = self._normalize(semantic_scores)

        if classification_scores is None:
            combined = 0.5 * tfidf_scores + 0.5 * semantic_scores
        else:
            classification_scores = self._normalize(classification_scores)
            if len(classification_scores) != len(resumes):
                raise ValueError("classification_scores must match the number of resumes")
            combined = (
                0.4 * tfidf_scores
                + 0.4 * semantic_scores
                + 0.2 * classification_scores
            )

        order = combined.argsort()[::-1]
        return order, combined

    def rank_resumes(self, job_description, resumes):
        """Return resume indices in descending hybrid-relevance order."""
        order, _ = self.hybrid_ranking(job_description, resumes)
        return order
