import os
from crewai import Agent, Crew, Process, Task, LLM
from crewai.project import CrewBase, agent, crew, task
from crewai_tools import FileReadTool

from dotenv import load_dotenv
load_dotenv()


# NOTE: Replace this with your actual Groq API key
# os.environ["GROQ_API_KEY"] = "your_groq_api_key_here"

@CrewBase
class LowResourceSquadCrew():
    """General Cognitive Router Crew"""
    
    agents_config = 'config/agents.yaml'
    tasks_config = 'config/tasks.yaml'

    def __init__(self):
        # Using CrewAI's native LLM class instead of LangChain
        self.cloud_llm = LLM(model="groq/llama-3.3-70b-versatile")
        self.local_llm = LLM(model="ollama/phi3", base_url="http://localhost:11434")

    @agent
    def edge_processor(self) -> Agent:
        return Agent(
            config=self.agents_config['edge_processor'],
            llm=self.local_llm, 
            verbose=True
        )

    @agent
    def deep_thinker(self) -> Agent:
        return Agent(
            config=self.agents_config['deep_thinker'],
            llm=self.cloud_llm, 
            verbose=True
        )

    @task
    def general_task(self) -> Task:
        return Task(
            config=self.tasks_config['general_task'],
        )

    @crew
    def crew(self) -> Crew:
        return Crew(
            agents=self.agents,
            tasks=self.tasks,
            process=Process.hierarchical, 
            manager_llm=self.cloud_llm, # The routing brain
            verbose=True,
        )