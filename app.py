import streamlit as st
import json
import os
from datetime import datetime

from agent import process_ticket


st.set_page_config(
    page_title="AI Ticket Triage Agent",
    page_icon="🤖",
    layout="wide"
)


# -----------------------------
# Sidebar
# -----------------------------

with st.sidebar:

    st.title("🤖 AI Ticket Triage")

    st.markdown(
        """
### Agent Workflow

1. 📖 Search Knowledge Base
2. 📝 Search Historical Tickets
3. 🧠 Select Best Evidence
4. 🚦 Assign Priority
5. 🔧 Select Next Action
6. 👨‍💻 Human Escalation if uncertain


### Supported Categories

- Account
- Network
- Hardware
- Software
- Access Request


### Technology

- Python
- Streamlit
- scikit-learn
- TF-IDF Semantic Search
"""
    )


# -----------------------------
# Header
# -----------------------------

st.title("🤖 AI Ticket Triage Agent")

st.write(
    "An explainable agentic AI system for automatic IT ticket classification, "
    "priority assignment, and tool-based decision making."
)


# -----------------------------
# Sample Tickets
# -----------------------------

sample_tickets = [
    "",
    "I forgot my password and cannot login.",
    "VPN disconnects every few minutes.",
    "Laptop becomes extremely hot after startup.",
    "Need access to Finance shared folder.",
    "Printer shows offline.",
    "Outlook crashes on startup.",
    "Blue screen appears after login."
]


selected_sample = st.selectbox(
    "Try a sample ticket",
    sample_tickets
)


ticket = st.text_area(
    "Support Ticket",
    value=selected_sample,
    height=160,
    placeholder="Enter your IT issue here..."
)


# -----------------------------
# Save runtime query
# -----------------------------

def save_query_log(ticket, result):

    os.makedirs(
        "logs",
        exist_ok=True
    )

    log_file = "logs/user_queries.json"


    entry = {

        "timestamp":
            str(datetime.now()),

        "input":
            ticket,

        "output":
            result

    }


    if os.path.exists(log_file):

        with open(log_file, "r") as file:

            history = json.load(file)

    else:

        history = []


    history.append(entry)


    with open(log_file, "w") as file:

        json.dump(
            history,
            file,
            indent=4
        )



# -----------------------------
# Analyze Ticket
# -----------------------------

if st.button(
    "🚀 Analyze Ticket",
    use_container_width=True
):

    if not ticket.strip():

        st.warning(
            "Please enter a support ticket."
        )

        st.stop()


    with st.spinner(
        "Agent is analyzing the ticket..."
    ):

        result = process_ticket(ticket)


    save_query_log(
        ticket,
        result
    )


    st.success(
        "Analysis Complete"
    )


    st.divider()


    # -----------------------------
    # Agent Decision Pipeline
    # -----------------------------

    st.subheader(
        "🧠 Agent Decision Pipeline"
    )


    pipeline_steps = [

        "📖 Knowledge Base Search",

        "📝 Historical Ticket Search",

        "🧠 Select Best Evidence",

        "🚦 Assign Priority",

        "🔧 Select Next Action"

    ]


    if result["next_tool"] == "escalate_to_human":

        pipeline_steps.append(
            "👨‍💻 Human Escalation"
        )


    for index, step in enumerate(
        pipeline_steps,
        start=1
    ):

        st.success(
            f"{index}. {step} ✅"
        )


    st.divider()



    # -----------------------------
    # Decision Summary
    # -----------------------------

    st.subheader(
        "📋 Triage Decision"
    )


    tool_display = {

        "draft_acknowledgement":
            "📨 Response Generated",

        "escalate_to_human":
            "👨‍💻 Human Review Required",

        "search_kb":
            "📖 Knowledge Base Search",

        "search_similar_tickets":
            "📝 Historical Ticket Search"

    }


    next_action = tool_display.get(
        result["next_tool"],
        result["next_tool"]
    )


    col1, col2, col3 = st.columns(3)


    col1.metric(
        "Category",
        result["category"]
    )


    col2.metric(
        "Priority",
        result["priority"]
    )


    col3.metric(
        "Confidence",
        f"{result['confidence']:.2f}"
    )


    st.markdown(
        "### 🔧 Next Action"
    )


    if result["next_tool"] == "escalate_to_human":

        st.warning(
            next_action
        )

    else:

        st.success(
            next_action
        )


    st.write(
        "Confidence Score"
    )


    st.progress(
        min(
            float(result["confidence"]),
            1.0
        )
    )


    st.divider()


    # -----------------------------
    # Escalation / Priority
    # -----------------------------

    st.subheader(
        "🚦 Priority Status"
    )


    if result["next_tool"] == "escalate_to_human":

        st.warning(
            """
⚠️ Human Review Required

The agent could not find a confident match
from the available knowledge base and historical tickets.

The issue has been escalated to a human support engineer.
"""
        )


    else:

        if result["priority"] == "P0":

            st.error(
                "🔴 Critical Priority"
            )


        elif result["priority"] == "P1":

            st.warning(
                "🟠 High Priority"
            )


        else:

            st.success(
                "🟢 Normal Priority"
            )



    st.divider()


    # -----------------------------
    # Explanation
    # -----------------------------

    st.subheader(
        "💡 Why this decision?"
    )


    st.info(
        result["why"]
    )


    st.divider()



    # -----------------------------
    # Reasoning Trace Tree
    # -----------------------------

    st.subheader(
        "🌳 Agent Reasoning Trace"
    )


    for index, step in enumerate(
        result["reasoning"],
        start=1
    ):

        title = step.get(
            "step",
            f"Decision Step {index}"
        )


        with st.expander(
            f"Step {index}: {title}",
            expanded=True
        ):

            for key, value in step.items():

                if key == "step":
                    continue


                st.markdown(
                    f"**{key.replace('_',' ').title()}**"
                )


                st.write(value)



    st.divider()



    # -----------------------------
    # Acknowledgement
    # -----------------------------

    if "acknowledgement" in result:

        st.subheader(
            "📨 Generated Acknowledgement"
        )


        st.success(
            result["acknowledgement"]
        )


    st.divider()



    # -----------------------------
    # Developer Output
    # -----------------------------

    with st.expander(
        "⚙ Developer Output (JSON)"
    ):

        st.json(result)