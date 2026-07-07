import streamlit as st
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
6. 👨‍💻 Human Escalation (if required)

---

### Supported Categories

- Account
- Network
- Hardware
- Software
- Access Request

---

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
    "An agentic AI system that analyzes IT support tickets, "
    "uses semantic search tools, and provides explainable triage decisions."
)


# -----------------------------
# Sample Tickets
# -----------------------------

samples = [
    "",
    "I forgot my password and cannot login.",
    "VPN disconnects every few minutes.",
    "Laptop becomes extremely hot after startup.",
    "Need access to Finance shared folder.",
    "Printer shows offline.",
    "Outlook crashes on startup.",
    "Blue screen appears after login."
]


sample_ticket = st.selectbox(
    "Try a sample ticket",
    samples
)


# Keep manual input independent
ticket = st.text_area(
    "Support Ticket",
    value=sample_ticket,
    height=160,
    placeholder="Enter your support issue here..."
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
            "Please enter a ticket description."
        )

        st.stop()


    with st.spinner("Agent is analyzing the ticket..."):

        result = process_ticket(ticket)


    st.success("Analysis Complete")

    st.divider()


    # -----------------------------
    # Decision Summary
    # -----------------------------

    st.subheader("📋 Triage Decision")


    col1, col2, col3, col4 = st.columns(4)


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


    col4.metric(
        "Next Action",
        result["next_tool"]
    )


    # Confidence bar

    st.write("Confidence Score")

    st.progress(
        min(float(result["confidence"]), 1.0)
    )


    st.divider()


    # -----------------------------
    # Human Escalation
    # -----------------------------

    if result["next_tool"] == "escalate_to_human":

        st.warning(
            """
⚠️ Human Review Required

No confident match was found in the knowledge base
or historical tickets.

This ticket has been escalated to a human support engineer.
"""
        )


    else:

        priority = result["priority"]

        if priority == "P0":

            st.error(
                "🔴 Critical Priority"
            )

        elif priority == "P1":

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
    # Reasoning Tree
    # -----------------------------

    st.subheader(
        "🌳 Agent Reasoning Trace"
    )


    for index, step in enumerate(
        result["reasoning"],
        start=1
    ):

        step_name = step.get(
            "step",
            f"Decision Step {index}"
        )


        with st.expander(
            f"Step {index}: {step_name}",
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


    # -----------------------------
    # Developer View
    # -----------------------------

    with st.expander(
        "⚙ Developer JSON Output"
    ):

        st.json(result)