
import hashlib
import numpy as np

from sklearn.metrics.pairwise import cosine_similarity

from config import (
    ENABLE_SEMANTIC_RETRIEVAL,
    EMBEDDING_MODEL,
    KEYWORD_RETRIEVAL_WEIGHT,
    SEMANTIC_RETRIEVAL_WEIGHT
)

from tools.retrieval import RetrievalTool


class HybridRetrievalTool(RetrievalTool):

    def __init__(self, data_dir=None):

        self.embedding_model = None

        self.semantic_vectors = None

        self.semantic_error = None

        self.semantic_attempted = False

        super().__init__(data_dir=data_dir)

        self.index_version = self.get_version()

    def get_version(self):

        digest = hashlib.sha256()

        for path in sorted(self.data_dir.glob("*")):

            if (
                path.is_file()
                and path.suffix.lower()
                in (".txt", ".pdf")
            ):

                digest.update(
                    path.name.encode("utf-8")
                )

                digest.update(
                    path.read_bytes()
                )

        return digest.hexdigest()

    def refresh_index(self):

        current_version = self.get_version()

        if current_version != self.index_version:

            self.build_index()

            self.semantic_vectors = None

            self.semantic_attempted = False

            self.index_version = current_version

    def initialize_semantic_index(self):

        if not ENABLE_SEMANTIC_RETRIEVAL:

            return False

        if self.semantic_vectors is not None:

            return True

        if self.semantic_attempted:

            return False

        if not self.chunks:

            return False

        self.semantic_attempted = True

        try:

            from sentence_transformers import (
                SentenceTransformer
            )

            if self.embedding_model is None:

                self.embedding_model = (
                    SentenceTransformer(
                        EMBEDDING_MODEL,
                        device="cpu"
                    )
                )

            texts = [
                chunk["text"]
                for chunk in self.chunks
            ]

            self.semantic_vectors = (
                self.embedding_model.encode(
                    texts,
                    normalize_embeddings=True,
                    show_progress_bar=False
                )
            )

            return True

        except Exception as error:

            self.semantic_error = str(error)

            return False

    def run(self, query, top_k=3):

        self.refresh_index()

        if self.document_vectors is None:

            return {
                "status": "failed",
                "error": "No documents available"
            }

        if not self.initialize_semantic_index():

            result = super().run(
                query,
                top_k=top_k
            )

            result["retrieval_method"] = "tfidf"

            return result

        try:

            query_vector = self.vectorizer.transform(
                [query]
            )

            keyword_scores = cosine_similarity(
                query_vector,
                self.document_vectors
            ).flatten()

            semantic_query = (
                self.embedding_model.encode(
                    [query],
                    normalize_embeddings=True,
                    show_progress_bar=False
                )
            )

            semantic_scores = cosine_similarity(
                semantic_query,
                self.semantic_vectors
            ).flatten()

            semantic_scores = np.clip(
                semantic_scores,
                0,
                1
            )

            combined_scores = (
                KEYWORD_RETRIEVAL_WEIGHT
                * keyword_scores
                +
                SEMANTIC_RETRIEVAL_WEIGHT
                * semantic_scores
            )

            indices = (
                combined_scores.argsort()[::-1]
                [:top_k]
            )

            results = []

            for index in indices:

                if combined_scores[index] < 0.12:

                    continue

                chunk = self.chunks[index]

                results.append({
                    "source": chunk["source"],
                    "text": chunk["text"],
                    "similarity": round(
                        float(combined_scores[index]),
                        4
                    ),
                    "keyword_similarity": round(
                        float(keyword_scores[index]),
                        4
                    ),
                    "semantic_similarity": round(
                        float(semantic_scores[index]),
                        4
                    )
                })

            if not results:

                return {
                    "status": "failed",
                    "error": "No relevant information found"
                }

            return {
                "status": "success",
                "retrieval_method": "hybrid_semantic",
                "retrieved_chunks": len(results),
                "results": results
            }

        except Exception as error:

            result = super().run(
                query,
                top_k=top_k
            )

            result["retrieval_method"] = "tfidf"

            result["semantic_error"] = str(error)

            return result
