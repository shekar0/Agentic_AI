from crewai import Task

def create_report_task(agent, research_task):

    return Task(
        description="""
        Using ONLY the research findings provided in context,
        generate a structured AI Intelligence Report.

        CRITICAL RULES:
        1. Do NOT generate placeholder content or "no findings" reports
        2. Do NOT hallucinate or make up information
        3. Do NOT create fake articles or sources
        4. Only report what was actually found in the research
        5. If research returned an error or no results, state that clearly
        6. Only include sections with REAL, VERIFIED data from the search results

        IF NO REAL FINDINGS EXIST:
        Return: "No AI intelligence findings available for the requested period. 
        Please try a different date range or search query."

        IF FINDINGS EXIST:
        Structure:

        1️⃣ AI Breakthroughs
        2️⃣ Cloud AI Updates
        3️⃣ Enterprise IT Modernization
        4️⃣ Products & Services
        5️⃣ Funding & Acquisitions

        For each item found:
        - Title (exact from article)
        - 2–3 bullet points (from article summary only)
        - Source URL (exact link)

        Use only information from the provided research findings.
        """,
        expected_output="""
        A factual executive AI Intelligence Report based ONLY on real findings.
        Do NOT generate placeholder sections.
        Do NOT include "Why it matters" unless backed by the article.
        If no real data found, state: "No AI intelligence findings available for the requested period."
        """,
        agent=agent,
        context=[research_task]
    )