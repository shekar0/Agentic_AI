from crewai import Crew
from agents.research_agent import create_research_agent
from agents.summarizer_agent import create_summarizer_agent
from tasks.research_task import create_research_task
from tasks.report_task import create_report_task
from services.memory_service import save_conversation, save_report


def generate_report(query: str, model_name: str):

    # Create agents
    research_agent = create_research_agent(model_name)
    summarizer_agent = create_summarizer_agent(model_name)

    # Create tasks
    research_task = create_research_task(research_agent, query)
    report_task = create_report_task(summarizer_agent, research_task)

    # Create crew
    crew = Crew(
        agents=[research_agent, summarizer_agent],
        tasks=[research_task, report_task],
        verbose=True
    )

    result = crew.kickoff()

    # Persist data
    save_conversation(query, result)
    save_report(query, result)

    return result