"""Use Entity OSINT Enricher as a CrewAI tool for company due diligence."""
from crewai import Agent, Task, Crew
from crewai_tools import ApifyActorTool

osint_tool = ApifyActorTool(
    actor_id="george.the.developer/entity-osint-enricher",
    name="Entity OSINT Enricher",
    description="Get 360-degree intelligence on any company: sanctions, corporate registry, news sentiment, contacts. Input: entities (list of company names)."
)

research_agent = Agent(
    role="Due Diligence Analyst",
    goal="Investigate companies for investment or partnership risks",
    backstory="Senior analyst specializing in corporate intelligence and risk assessment",
    tools=[osint_tool],
)

research_task = Task(
    description="Perform due diligence on: {companies}. Assess sanctions risk, corporate status, news sentiment, and provide recommendations.",
    expected_output="Detailed risk assessment report with overall risk level and recommendations for each company",
    agent=research_agent,
)

crew = Crew(agents=[research_agent], tasks=[research_task])
result = crew.kickoff(inputs={"companies": "Huawei Technologies, Gazprom, Apple Inc"})
print(result)
