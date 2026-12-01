
from pathlib import Path

from pypdf import PdfReader

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


class RetrievalTool:

    def __init__(self, data_dir=None):

        if data_dir is None:

            data_dir = (
                Path(__file__).resolve().parent.parent
                / "data"
            )

        self.data_dir = Path(data_dir)

        self.chunks = []
        self.vectorizer = None
        self.document_vectors = None

        self.build_index()

    def load_documents(self):

        documents = []

        for path in sorted(self.data_dir.glob("*")):

            if not path.is_file():
                continue

            if path.suffix.lower() == ".txt":

                text = path.read_text(
                    encoding="utf-8"
                )

            elif path.suffix.lower() == ".pdf":

                reader = PdfReader(path)

                text = "\n".join(
                    page.extract_text() or ""
                    for page in reader.pages
                )

            else:
                continue

            if text.strip():

                documents.append({
                    "source": path.name,
                    "text": text
                })

        return documents

    def create_chunks(self, text, chunk_size=120):

        words = text.split()

        chunks = []

        for i in range(0, len(words), chunk_size):

            chunk = " ".join(
                words[i:i + chunk_size]
            )

            if chunk:
                chunks.append(chunk)

        return chunks

    def build_index(self):

        self.chunks = []
        self.vectorizer = None
        self.document_vectors = None

        documents = self.load_documents()

        for document in documents:

            chunks = self.create_chunks(
                document["text"]
            )

            for chunk in chunks:

                self.chunks.append({
                    "source": document["source"],
                    "text": chunk
                })

        if not self.chunks:
            return

        self.vectorizer = TfidfVectorizer(
            stop_words="english",
            ngram_range=(1, 2)
        )

        self.document_vectors = (
            self.vectorizer.fit_transform(
                [chunk["text"] for chunk in self.chunks]
            )
        )

    def run(self, query, top_k=3):

        if self.document_vectors is None:

            return {
                "status": "failed",
                "error": "No documents available"
            }

        query_vector = self.vectorizer.transform(
            [query]
        )

        scores = cosine_similarity(
            query_vector,
            self.document_vectors
        ).flatten()

        indices = scores.argsort()[::-1][:top_k]

        results = []

        for index in indices:

            if scores[index] <= 0:
                continue

            chunk = self.chunks[index]

            results.append({
                "source": chunk["source"],
                "text": chunk["text"],
                "similarity": round(
                    float(scores[index]), 4
                )
            })

        if not results:

            return {
                "status": "failed",
                "error": "No relevant information found"
            }

        return {
            "status": "success",
            "retrieved_chunks": len(results),
            "results": results
        }
