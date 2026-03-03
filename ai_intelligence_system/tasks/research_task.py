from crewai import Task

def create_research_task(agent, query: str):

    return Task(
        description=f"""
        Search and gather AI ecosystem updates related to:

        QUERY:
        {query}

        IMPORTANT: If you receive an error message from the search tool (especially about future dates or missing data), 
        report that error back immediately without generating a report.

        Focus on:
        - AI breakthroughs
        - Cloud AI updates
        - Enterprise IT modernization
        - Product launches
        - AI frameworks or tooling releases
        - Funding & acquisitions

        Provide structured output including:
        - Title
        - Summary (2-3 lines)
        - Source URL
        """,
        expected_output="""
        A structured list of AI updates.
        Each item must include:
        - Title
        - Short summary
        - Source URL
        
        If there is an error or no data available, report the error message clearly.
        """,
        agent=agent
    )