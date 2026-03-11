# Entity OSINT Enricher — MCP / AI Agent Integration

Use the Entity OSINT Enricher as a tool for AI agents via the [Apify MCP Server](https://apify.com/apify/actors-mcp-server).

## What is MCP?

Model Context Protocol (MCP) lets AI agents (Claude, GPT, CrewAI, LangChain) call external tools. The Apify MCP Server exposes Apify actors as tools that agents can invoke during conversations.

## Setup

### 1. Configure Apify MCP Server

Add to your MCP client configuration (e.g., Claude Desktop `claude_desktop_config.json`):

```json
{
    "mcpServers": {
        "apify": {
            "command": "npx",
            "args": [
                "-y",
                "@apify/actors-mcp-server",
                "--actors",
                "george.the.developer/entity-osint-enricher"
            ],
            "env": {
                "APIFY_TOKEN": "YOUR_APIFY_TOKEN"
            }
        }
    }
}
```

### 2. Use in Conversation

Once configured, you can ask your AI agent:

> "Research Huawei Technologies — check sanctions, corporate status, and recent news."

The agent will call the Entity OSINT Enricher and return a structured intelligence report.

## Example Agent Prompts

### Compliance Screening
> "Screen these vendors against OFAC sanctions: Gazprom, Rosneft, Lukoil. Only enable sanctions checking."

### Full Due Diligence
> "I'm evaluating an acquisition of TechCorp Inc. Run a full OSINT enrichment — sanctions, corporate registry, news, and contacts."

### Batch Risk Assessment
> "Check these 10 suppliers for any red flags: [list of companies]. Summarize risk levels."

### Competitive Intelligence
> "Monitor news sentiment for our top 3 competitors: CompanyA, CompanyB, CompanyC. How is coverage trending?"

## CrewAI Integration

```python
from crewai import Agent, Task, Crew
from crewai_tools import ApifyActorTool

osint_tool = ApifyActorTool(
    actor_id="george.the.developer/entity-osint-enricher",
    description="Run OSINT enrichment on companies: sanctions, corporate data, news, contacts",
)

compliance_agent = Agent(
    role="Compliance Analyst",
    goal="Screen entities for sanctions and risk indicators",
    tools=[osint_tool],
    verbose=True,
)

task = Task(
    description="Screen these vendors for OFAC sanctions and assess overall risk: Huawei, Gazprom, Samsung",
    expected_output="Risk assessment table with sanctions status, corporate status, and news sentiment for each entity",
    agent=compliance_agent,
)

crew = Crew(agents=[compliance_agent], tasks=[task])
result = crew.kickoff()
print(result)
```

## LangChain Integration

```python
from langchain_community.utilities import ApifyWrapper

apify = ApifyWrapper(apify_api_token="YOUR_APIFY_TOKEN")

loader = apify.call_actor(
    actor_id="george.the.developer/entity-osint-enricher",
    run_input={
        "entities": ["Huawei Technologies"],
        "enableSanctions": True,
        "enableCorporateRegistry": True,
        "enableNews": True,
        "enableContacts": True,
    },
    dataset_mapping_function=lambda item: item,
)

results = loader.load()
for result in results:
    print(result)
```

## Use Case: Automated Compliance Pipeline

Combine the Entity OSINT Enricher with other tools in an agent workflow:

1. **Input**: New vendor application form (name, domain)
2. **Step 1**: Entity OSINT Enricher — sanctions, corporate, news, contacts
3. **Step 2**: If `overallRiskLevel` is HIGH or CRITICAL, flag for manual review
4. **Step 3**: Generate a compliance report PDF
5. **Output**: Approved/flagged vendor with full audit trail

This replaces manual due diligence that typically takes 2-4 hours per vendor with a 30-second automated check.
