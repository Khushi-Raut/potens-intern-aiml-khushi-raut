from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

from config import KB_PATH, TICKETS_PATH
from utils import load_json


# -----------------------------
# Load knowledge base and tickets
# -----------------------------
kb_articles = load_json(KB_PATH)
historical_tickets = load_json(TICKETS_PATH)


# -----------------------------
# Internal Helper
# -----------------------------
def _find_best_match(query, documents):
    """
    Finds the most similar document using TF-IDF + Cosine Similarity.

    Parameters
    ----------
    query : str
        User input

    documents : list[str]
        List of searchable text

    Returns
    -------
    tuple
        (best_index, confidence)
    """

    if len(documents) == 0:
        return None, 0.0

    vectorizer = TfidfVectorizer(stop_words="english")

    tfidf = vectorizer.fit_transform(documents)

    query_vector = vectorizer.transform([query])

    similarities = cosine_similarity(query_vector, tfidf).flatten()

    best_index = similarities.argmax()

    confidence = float(similarities[best_index])

    return best_index, confidence


# -----------------------------
# Tool 1
# -----------------------------
def search_kb(query):
    """
    Search the knowledge base.
    """

    documents = [article["content"] for article in kb_articles]

    best_index, confidence = _find_best_match(query, documents)

    if best_index is None:

        return {
            "tool": "search_kb",
            "success": False,
            "confidence": 0.0,
            "result": None,
            "trace": {
                "step": "Knowledge Base Search",
                "reason": "Knowledge base is empty."
            }
        }

    article = kb_articles[best_index]

    return {

        "tool": "search_kb",

        "success": True,

        "confidence": round(confidence, 3),

        "result": article,

        "trace": {

            "step": "Knowledge Base Search",

            "query": query,

            "matched_article": article["title"],

            "confidence": round(confidence, 3)

        }

    }


# -----------------------------
# Tool 2
# -----------------------------
def search_similar_tickets(query):
    """
    Search historical tickets.
    """

    documents = [ticket["issue"] for ticket in historical_tickets]

    best_index, confidence = _find_best_match(query, documents)

    if best_index is None:

        return {

            "tool": "search_similar_tickets",

            "success": False,

            "confidence": 0.0,

            "result": None,

            "trace": {

                "step": "Historical Ticket Search",

                "reason": "No historical tickets available."

            }

        }

    ticket = historical_tickets[best_index]

    return {

        "tool": "search_similar_tickets",

        "success": True,

        "confidence": round(confidence, 3),

        "result": ticket,

        "trace": {

            "step": "Historical Ticket Search",

            "query": query,

            "matched_ticket": ticket["issue"],

            "confidence": round(confidence, 3)

        }

    }


# -----------------------------
# Tool 3
# -----------------------------
def draft_acknowledgement(category, priority):
    """
    Draft an acknowledgement message.
    """

    message = (

        f"Thank you for contacting the IT Service Desk.\n\n"

        f"Your request has been classified under "

        f"'{category}' with priority '{priority}'. "

        "Our support team has received your request "

        "and will begin working on it shortly."

    )

    return {

        "tool": "draft_acknowledgement",

        "success": True,

        "confidence": 1.0,

        "result": message,

        "trace": {

            "step": "Acknowledgement Drafting",

            "category": category,

            "priority": priority

        }

    }


# -----------------------------
# Tool 4
# -----------------------------
def escalate_to_human(reason):

    """
    Escalate ticket to a human operator.
    """

    return {

        "tool": "escalate_to_human",

        "success": True,

        "confidence": 1.0,

        "result": {

            "assigned_team": "Human Support",

            "status": "Escalated"

        },

        "trace": {

            "step": "Human Escalation",

            "reason": reason

        }

    }