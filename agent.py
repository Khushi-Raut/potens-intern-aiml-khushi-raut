from config import CONFIDENCE_THRESHOLD
from tools import (
    search_kb,
    search_similar_tickets,
    draft_acknowledgement,
    escalate_to_human,
)


def process_ticket(text, metadata=None):
    """
    Main orchestration function.

    Parameters
    ----------
    text : str
        User ticket.

    metadata : dict
        Optional metadata.

    Returns
    -------
    dict
        Structured triage response.
    """

    reasoning = []

    # -------------------------
    # Tool 1
    # -------------------------

    kb_result = search_kb(text)

    reasoning.append(kb_result["trace"])

    # -------------------------
    # Tool 2
    # -------------------------

    history_result = search_similar_tickets(text)

    reasoning.append(history_result["trace"])

    # -------------------------
    # Choose best source
    # -------------------------

    if kb_result["confidence"] >= history_result["confidence"]:

        best = kb_result

    else:

        best = history_result

    confidence = best["confidence"]

    # -------------------------
    # Determine category
    # -------------------------

    category = best["result"]["category"]

    # -------------------------
    # Determine priority
    # -------------------------

    if confidence >= 0.85:

        priority = "P0"

    elif confidence >= 0.60:

        priority = "P1"

    else:

        priority = "P2"

    # -------------------------
    # Escalation
    # -------------------------

    if confidence < CONFIDENCE_THRESHOLD:

        escalation = escalate_to_human(
            "Confidence below threshold."
        )

        reasoning.append(escalation["trace"])

        next_tool = "escalate_to_human"

        why = (
            "Both semantic searches returned low confidence, "
            "therefore the ticket requires manual review."
        )

        return {

            "category": category,

            "priority": priority,

            "next_tool": next_tool,

            "confidence": round(confidence, 3),

            "reasoning": reasoning,

            "why": why

        }

    # -------------------------
    # Draft acknowledgement
    # -------------------------

    acknowledgement = draft_acknowledgement(
        category,
        priority
    )

    reasoning.append(acknowledgement["trace"])

    why = (
        "Knowledge base and historical ticket search "
        "identified a confident match."
    )

    return {

        "category": category,

        "priority": priority,

        "next_tool": "draft_acknowledgement",

        "confidence": round(confidence, 3),

        "reasoning": reasoning,

        "why": why,

        "acknowledgement": acknowledgement["result"]

    }