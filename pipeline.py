
# # pipeline.py
from crewai import Crew
from agents import research_agent, usecase_agent, resource_agent, genai_agent
from tasks import research_task, usecase_task, resource_task, genai_task

crew = Crew(
    agents=[research_agent, usecase_agent, resource_agent, genai_agent],
    tasks=[research_task, usecase_task, resource_task, genai_task],
    verbose=True
)

# pipeline.py
from crewai import Crew
from agents import research_agent, usecase_agent, resource_agent, genai_agent
from tasks import research_task, usecase_task, resource_task, genai_task
import json
import re

crew = Crew(
    agents=[research_agent, usecase_agent, resource_agent, genai_agent],
    tasks=[research_task, usecase_task, resource_task, genai_task],
    verbose=True
)

def parse_json_like_string(text):
    """Helper function to parse JSON-like strings"""
    try:
        # Clean up the text and try to parse as JSON
        cleaned = text.replace("'", '"').strip()
        if cleaned.startswith('{') and cleaned.endswith('}'):
            return json.loads(cleaned)
        elif cleaned.startswith('[') and cleaned.endswith(']'):
            return json.loads(cleaned)
    except:
        pass
    return text

def parse_list_string(text):
    """Helper function to parse list-like strings"""
    try:
        # If it looks like a list, try to evaluate it safely
        if text.strip().startswith('[') and text.strip().endswith(']'):
            # Use ast.literal_eval for safer evaluation
            import ast
            return ast.literal_eval(text)
        else:
            # Split by newlines or numbered points
            lines = [line.strip() for line in text.split('\n') if line.strip()]
            # Remove numbering if present
            cleaned_lines = []
            for line in lines:
                # Remove patterns like "1. ", "2. ", etc.
                cleaned_line = re.sub(r'^\d+\.\s*', '', line)
                if cleaned_line:
                    cleaned_lines.append(cleaned_line)
            return cleaned_lines if cleaned_lines else [text]
    except:
        return [text] if text else []

def run_pipeline(company_or_industry: str):
    """
    Run the CrewAI pipeline and return results as a dictionary
    """
    try:
        results = crew.kickoff(inputs={"company": company_or_industry})
        
        # Debug: Print the actual structure
        print("DEBUG - Results structure:", type(results))
        print("DEBUG - Results content:", results)
        
        # Initialize default values
        research = "No research found"
        use_cases = []
        resources = {}
        bonus = []
        
        # Handle different possible result formats
        if hasattr(results, 'tasks_output'):
            # If results has tasks_output attribute
            task_outputs = results.tasks_output
            
            if len(task_outputs) > 0:
                research = str(task_outputs[0].raw).strip()
            
            if len(task_outputs) > 1:
                use_cases_raw = str(task_outputs[1].raw).strip()
                use_cases = parse_list_string(use_cases_raw)
            
            if len(task_outputs) > 2:
                resources_raw = str(task_outputs[2].raw).strip()
                resources = parse_json_like_string(resources_raw)
                if not isinstance(resources, dict):
                    resources = {}
            
            if len(task_outputs) > 3:
                bonus_raw = str(task_outputs[3].raw).strip()
                bonus = parse_list_string(bonus_raw)
                
        else:
            # Fallback - try to access as dictionary or direct string
            if isinstance(results, dict):
                research = results.get('research', str(results))
                use_cases = results.get('use_cases', [])
                resources = results.get('resources', {})
                bonus = results.get('bonus', [])
            else:
                research = str(results) if results else "No research found"
        
        # Ensure data types are correct
        if not isinstance(use_cases, list):
            use_cases = [str(use_cases)] if use_cases else []
        
        if not isinstance(resources, dict):
            resources = {}
        
        if not isinstance(bonus, list):
            bonus = [str(bonus)] if bonus else []
        
        # Clean up empty or invalid entries
        use_cases = [uc for uc in use_cases if uc and uc.strip() and uc.strip() != '[]']
        bonus = [b for b in bonus if b and b.strip() and b.strip() != '[]']
        
        # Return as dictionary
        return {
            "topic": company_or_industry,
            "research": research,
            "use_cases": use_cases,
            "resources": resources,
            "bonus": bonus
        }
        
    except Exception as e:
        print(f"Error in pipeline: {str(e)}")
        return {
            "topic": company_or_industry,
            "research": f"Error occurred: {str(e)}",
            "use_cases": [],
            "resources": {},
            "bonus": []
        }

