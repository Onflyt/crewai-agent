import os
from crewai import Agent, Task, Crew, Process, LLM
from crewai.project import CrewBase, agent, crew, task


def create_llm():
    """Create LLM based on provider."""
    use_ollama = os.getenv("USE_OLLAMA", "").lower() in ("1", "true", "yes")

    if use_ollama:
        model = os.getenv("MODEL", "qwen2.5:3b")
        base_url = os.getenv("OLLAMA_HOST", "http://localhost:11434")
        return LLM(model=f"ollama/{model}", base_url=f"{base_url}/v1")
    else:
        model = os.getenv("MODEL", "gpt-4o")
        return LLM(model=model)


@CrewBase
class MyCrew:
    agents_config = "config/agents.yaml"
    tasks_config = "config/tasks.yaml"

    @agent
    def researcher(self) -> Agent:
        return Agent(
            config=self.agents_config["researcher"],
            llm=create_llm(),
            verbose=True,
        )

    @agent
    def analyst(self) -> Agent:
        return Agent(
            config=self.agents_config["analyst"],
            llm=create_llm(),
            verbose=True,
        )

    @agent
    def writer(self) -> Agent:
        return Agent(
            config=self.agents_config["writer"],
            llm=create_llm(),
            verbose=True,
        )

    @agent
    def editor(self) -> Agent:
        return Agent(
            config=self.agents_config["editor"],
            llm=create_llm(),
            verbose=True,
        )

    @task
    def research_task(self) -> Task:
        return Task(
            config=self.tasks_config["research_task"],
        )

    @task
    def analyze_task(self) -> Task:
        return Task(
            config=self.tasks_config["analyze_task"],
        )

    @task
    def write_task(self) -> Task:
        return Task(
            config=self.tasks_config["write_task"],
        )

    @task
    def edit_task(self) -> Task:
        return Task(
            config=self.tasks_config["edit_task"],
        )

    @crew
    def crew(self) -> Crew:
        return Crew(
            agents=self.agents,
            tasks=self.tasks,
            process=Process.sequential,
            verbose=True,
        )


def run_crew(topic: str) -> str:
    """Run the crew and return results."""
    crew_instance = MyCrew()
    result = crew_instance.crew().kickoff(inputs={"topic": topic})
    return str(result)
