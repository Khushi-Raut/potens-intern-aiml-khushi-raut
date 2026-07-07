"""
Global configuration for the Triage Agent.
This file centralizes categories, priorities, tool names,
and confidence thresholds used throughout the project.
"""

# Ticket categories supported by the agent
CATEGORIES = [
    "Hardware",
    "Software",
    "Network",
    "Account",
    "Access Request",
    "Other"
]

# Priority levels
PRIORITIES = {
    "critical": "P0",
    "high": "P1",
    "normal": "P2"
}

# If confidence falls below this threshold,the ticket will be escalated to a human.
CONFIDENCE_THRESHOLD = 0.60

# Available tools
TOOLS = [
    "search_kb",
    "search_similar_tickets",
    "draft_acknowledgement",
    "escalate_to_human"
]

# File paths
KB_PATH = "data/kb.json"
TICKETS_PATH = "data/tickets.json"