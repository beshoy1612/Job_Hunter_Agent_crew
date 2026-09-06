from crewai import tools,Crew,Agent,Task,LLM,Process
from crewai.project import CrewBase,agent,task,crew
from Tools import telegram_notification_tool,whatsapp_notification_tool
from Scheme import JobFitOutput,NotificationOutput
from dotenv import load_dotenv
import os
import json


load_dotenv()
llm = LLM(
    model="gemini/gemini-3.5-flash-lite",
    api_key=os.getenv("GEMINI_API_KEY"),
    temperature=0.2,
)

@CrewBase
class Decision_Crew:
    agents_config=r"F:\Job_Hunter_Agent_Crew\Src\Crew\Decision_Crew\Config\Agents.yaml"
    tasks_config= r"F:\Job_Hunter_Agent_Crew\Src\Crew\Decision_Crew\Config\Tasks.yaml"

    @agent
    def job_matcher(self)->Agent:
        return Agent(
            config= self.agents_config["job_matcher"],
            llm= llm,
            verbose= True
        )
    
    @agent
    def notification_agent(self)->Agent:
        return Agent(
            config= self.agents_config["notification_agent"],
            tools= [telegram_notification_tool,whatsapp_notification_tool],
            llm= llm,
            verbose= True
        )
    @task
    def job_matching_task(self)->Task:
        return Task(
            config=self.tasks_config["job_matching_task"],
            agent=self.job_matcher(),
            output_file="output/job_fit.json",
            output_json=JobFitOutput
        )

    
    @task
    def notification_task(self)->Task:
        return Task(
            config=self.tasks_config["notification_task"],
            agent=self.notification_agent(),
            output_file="output/final_list.json",
            output_json=NotificationOutput,
            context=[self.job_matching_task()]
        )

    @crew
    def crew(self) -> Crew:
        return Crew(
            agents=self.agents,
            tasks=self.tasks,
            process=Process.sequential,
            verbose=True
            )