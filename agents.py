import os 
os.environ['SERPER_API_KEY'] = "3b4209050f27f2b5a6d0eead0218bc03ca61870d"
from crewai_tools import SerperDevTool
search_tool=SerperDevTool()
print(type(search_tool))
from crewai import Agent
from llm_config import llm

research_agent = Agent(
    role="Industry Research Specialist",
    goal="Understand the company's industry, offerings, and strategic focus areas.",
    backstory="Expert at market research and industry analysis.",
    tools=[search_tool],
    llm=llm,
    verbose=True
)

usecase_agent = Agent(
    role="AI Strategy Consultant",
    goal="Generate relevant AI/GenAI/ML use cases tailored to industry trends.",
    backstory="Expert in AI consulting and digital transformation.",
    tools=[search_tool],
    llm=llm,
    verbose=True
)

resource_agent = Agent(
    role="Data Resource Finder",
    goal="Find datasets and resources from Kaggle, HuggingFace, GitHub for each AI use case.",
    backstory="Expert at sourcing open datasets for ML solutions.",
    tools=[search_tool],
    llm=llm,
    verbose=True
)

genai_agent = Agent(
    role="GenAI Solution Architect",
    goal="Suggest GenAI-powered solutions like chatbots, doc search, automated reports.",
    backstory="Expert at designing practical GenAI solutions.",
    llm=llm,
    verbose=True
)