from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

from config import KB_PATH
from utils import load_json


class BaselineClassifier:
    """
    Simple TF-IDF based baseline classifier.

    This classifier directly predicts the category of a ticket by comparing the user query against the knowledge base.
    It does not perform tool calling or multi-step reasoning.
    """

    def __init__(self):
        self.kb = load_json(KB_PATH)

        self.documents = [article["content"] for article in self.kb]

        self.vectorizer = TfidfVectorizer(stop_words="english")

        self.document_vectors = self.vectorizer.fit_transform(
            self.documents
        )

    def predict(self, text):
        """
        Predict category using semantic similarity.

        Parameters
        ----------
        text : str
            User ticket.

        Returns
        -------
        dict
        """

        query_vector = self.vectorizer.transform([text])

        similarities = cosine_similarity(
            query_vector,
            self.document_vectors
        ).flatten()

        best_index = similarities.argmax()

        confidence = float(similarities[best_index])

        article = self.kb[best_index]

        return {

            "category": article["category"],

            "confidence": round(confidence, 3)

        }


if __name__ == "__main__":

    classifier = BaselineClassifier()

    while True:

        query = input("\nEnter ticket (or 'exit'): ")

        if query.lower() == "exit":
            break

        prediction = classifier.predict(query)

        print(prediction)