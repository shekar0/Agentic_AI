import streamlit as st

# initialize database tables (idempotent) so services can safely query
from database.init_db import init_db

init_db()

# Services
from services.report_service import generate_report
from services.source_service import (
    save_url_source,
    get_saved_sources,
    get_source_content_by_url
)
from services.source_qa_service import answer_from_source
from services.memory_service import get_conversation_history

# -------------------------------
# Page Configuration
# -------------------------------

st.set_page_config(
    page_title="AI Intelligence System",
    layout="wide"
)

st.title("🤖 Autonomous AI Intelligence Platform")

# -------------------------------
# SIDEBAR - MODEL SELECTION
# -------------------------------

st.sidebar.header("⚙️ Model Settings")

model_option = st.sidebar.selectbox(
    "Select Gemini Model",
    [
        "gemini-2.0-flash",
        "gemini-2.5-flash",
        "gemini-2.5-pro"
    ],
    index=1
)

st.sidebar.markdown(f"**Active Model:** `{model_option}`")

# -------------------------------
# SIDEBAR - SAVE URL
# -------------------------------

st.sidebar.divider()
st.sidebar.header("📓 Save Source (NotebookLM Style)")

new_url = st.sidebar.text_input("Enter URL to Save")

if st.sidebar.button("Save URL"):
    if new_url:
        result = save_url_source(new_url)
        st.sidebar.success(result)
    else:
        st.sidebar.warning("Please enter a valid URL.")

# -------------------------------
# SIDEBAR - SELECT SAVED URL
# -------------------------------

st.sidebar.divider()
st.sidebar.header("📚 Saved Sources")

saved_sources = get_saved_sources()

selected_url = None

if saved_sources:
    selected_url = st.sidebar.selectbox(
        "Select a saved source",
        [row[0] for row in saved_sources]
    )
else:
    st.sidebar.info("No saved sources yet.")

# -------------------------------
# MAIN SECTION - REPORT GENERATION
# -------------------------------

st.header("📊 Generate AI Intelligence Report")

report_query = st.text_input(
    "Enter date range or topic:",
    placeholder="Example: AI updates from March 1 to March 14"
)

if st.button("Generate Report"):
    if report_query:

        with st.spinner("Running multi-agent research..."):
            report = generate_report(report_query, model_option)

        st.success("Report Generated Successfully!")
        st.markdown("## 📄 AI Intelligence Report")
        st.markdown(report)

    else:
        st.warning("Please enter a query.")

# -------------------------------
# MAIN SECTION - URL GROUNDED QA
# -------------------------------

st.divider()
st.header("🔎 Ask Question About Selected Source")

if selected_url:
    question = st.text_input("Ask about the selected URL")

    if st.button("Answer from Source"):
        if question:
            content = get_source_content_by_url(selected_url)

            if content:
                with st.spinner("Analyzing source content..."):
                    answer = answer_from_source(
                        question,
                        selected_url,
                        content,
                        model_option
    )

                st.markdown("### 📌 Grounded Answer")
                st.markdown(answer)
            else:
                st.error("Source content not found.")
        else:
            st.warning("Please enter a question.")
else:
    st.info("Select a saved source from sidebar to ask grounded questions.")

# -------------------------------
# CONVERSATION HISTORY
# -------------------------------

st.divider()
st.header("🕘 Conversation History")

history = get_conversation_history()

if history:
    for item in history:
        st.markdown(f"**Query:** {item[0]}")
        st.markdown(f"**Response:** {item[1]}")
        st.markdown(f"_Time:_ {item[2]}")
        st.markdown("---")
else:
    st.info("No conversations yet.")