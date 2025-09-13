from crewai import Task
from agents import research_agent, usecase_agent, resource_agent, genai_agent

research_task = Task(
    description="Research the company/industry: Identify industry, offerings, and focus areas.",
    expected_output="Structured JSON with industry, offerings, focus_areas",
    agent=research_agent
)

usecase_task = Task(
    description="Generate top 5 AI/GenAI/ML use cases relevant to the industry.",
    expected_output="List of use cases with explanations.",
    agent=usecase_agent
)

resource_task = Task(
    description="For each use case, find 1-2 datasets/resources from Kaggle, HuggingFace, GitHub.",
    expected_output="Dictionary of use_case : [dataset_links]",
    agent=resource_agent
)

genai_task = Task(
    description="Suggest bonus GenAI solutions like chatbots, document search, automated reports.",
    expected_output="List of bonus GenAI ideas.",
    agent=genai_agent
)
