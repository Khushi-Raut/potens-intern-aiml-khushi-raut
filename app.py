import streamlit as st
from agent import process_ticket

st.set_page_config(page_title="AI Ticket Triage Agent")

st.title("🤖 AI Ticket Triage Agent")

st.write("Enter an IT support ticket below.")

ticket = st.text_area(
    "Support Ticket",
    placeholder="Example: I forgot my password and cannot login."
)

if st.button("Analyze Ticket"):

    if ticket.strip() == "":
        st.warning("Please enter a ticket.")
    else:

        result = process_ticket(ticket)

        st.success("Analysis Complete")

        st.subheader("Triage Decision")

        st.json({
            "category": result["category"],
            "priority": result["priority"],
            "next_tool": result["next_tool"],
            "confidence": result["confidence"]
        })

        st.subheader("Why")

        st.write(result["why"])

        st.subheader("Reasoning Trace")

        for step in result["reasoning"]:
            with st.expander(step["step"]):
                st.json(step)

        if "acknowledgement" in result:
            st.subheader("Acknowledgement")
            st.info(result["acknowledgement"])