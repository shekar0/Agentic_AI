from crewai import Agent
from config.settings import get_llm
from tools.search_tool import search_ai_news

def create_research_agent(model_name: str):

    return Agent(
        role="AI Ecosystem Research Analyst",
        goal="Search and gather latest AI, cloud, and IT modernization updates.",
        backstory="""
        You are a senior AI research analyst.
        You specialize in tracking AI breakthroughs, cloud AI rollouts,
        enterprise modernization, funding news, and product launches.
        You gather raw but structured intelligence data.
        """,
        tools=[search_ai_news],
        llm=get_llm(model_name),
        verbose=True
    )
