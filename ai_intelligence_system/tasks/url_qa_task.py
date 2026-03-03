from crewai import Task

def create_url_qa_task(agent, question: str, source_content: str):
    # figure out if the user is asking for a summary; a long source often
    # leads to verbose answers so we limit length when summarization is
    # requested.
    is_summary = any(k in question.lower() for k in ("summarize", "summary"))
    max_clause = ""
    if is_summary:
        max_clause = (
            "\n"  # newline to separate from preceding text in f-string
            "If the question asks for a summary, provide a concise summary of the\n"
            "source content in roughly 200 words or fewer.\n"
        )

    return Task(
        description=f"""
        Use ONLY the provided source content to answer the question.

        SOURCE CONTENT:
        ---------------------
        {source_content}
        ---------------------

        QUESTION:
        {question}

        {max_clause}
        Rules:
        - Do NOT use outside knowledge.
        - Do NOT hallucinate.
        - If information is not present, say:
          "The provided source does not contain this information."
        - Be precise and concise.
        """,
        expected_output="""
        A grounded answer strictly derived from the source content.
        """,
        agent=agent
    )