# from crewai import LLM

# llm = LLM(
#         model="watsonx/meta-llama/llama-3-3-70b-instruct",
#         base_url="https://us-south.ml.cloud.ibm.com",
#         project_id="skills-network",
#         max_tokens=2000,
# )
import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI

load_dotenv()  # read .env file

openai_api_key = os.getenv("OPENAI_API_KEY")

llm = ChatOpenAI(
    model="gpt-4o-mini",
    temperature=0.3,
    max_tokens= 500,
    api_key=openai_api_key
)