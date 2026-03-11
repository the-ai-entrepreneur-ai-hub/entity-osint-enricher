# Entity OSINT Enricher

[![Run on Apify](https://img.shields.io/badge/Run_on-Apify-00C48C?logo=apify)](https://apify.com/george.the.developer/entity-osint-enricher)

360-degree intelligence on any company. Combines OFAC sanctions screening, corporate registry lookups (180+ jurisdictions), Google News sentiment analysis, and contact extraction into one comprehensive report.

## Quick Start

### cURL

```bash
curl "https://api.apify.com/v2/acts/george.the.developer~entity-osint-enricher/run-sync-get-dataset-items?token=YOUR_API_TOKEN" \
  -X POST \
  -H "Content-Type: application/json" \
  -d '{
    "entities": ["Huawei Technologies", "Gazprom"],
    "enableSanctions": true,
    "enableCorporateRegistry": true,
    "enableNews": true,
    "enableContacts": true
  }'
```

### Node.js

```javascript
import { ApifyClient } from 'apify-client';

const client = new ApifyClient({ token: 'YOUR_API_TOKEN' });

const input = {
    entities: ['Huawei Technologies', 'Gazprom', 'Apple Inc'],
    enableSanctions: true,
    enableCorporateRegistry: true,
    enableNews: true,
    enableContacts: true,
    matchThreshold: 70,
};

const run = await client.actor('george.the.developer/entity-osint-enricher').call(input);
const { items } = await client.dataset(run.defaultDatasetId).listItems();

for (const item of items) {
    console.log(`${item.entity}: ${item.overallRiskLevel}`);
    console.log(`  Sanctioned: ${item.sanctions?.isSanctioned}`);
    console.log(`  Corporate Status: ${item.corporate?.status}`);
    console.log(`  News Sentiment: ${item.news?.sentiment?.summary}`);
    console.log(`  Emails: ${item.contacts?.emails?.join(', ')}`);
}
```

### Python

```python
from apify_client import ApifyClient

client = ApifyClient('YOUR_API_TOKEN')

run = client.actor('george.the.developer/entity-osint-enricher').call(run_input={
    'entities': ['Huawei Technologies', 'Gazprom', 'Apple Inc'],
    'enableSanctions': True,
    'enableCorporateRegistry': True,
    'enableNews': True,
    'enableContacts': True,
    'matchThreshold': 70,
})

for item in client.dataset(run['defaultDatasetId']).iterate_items():
    print(f"\n{item['entity']}: {item['overallRiskLevel']}")
    print(f"  Sanctioned: {item['sanctions']['isSanctioned']}")
    print(f"  Corporate: {item['corporate']['status']}")
    print(f"  News: {item['news']['sentiment']['summary']}")
```

## What You Get

Each entity returns a comprehensive intelligence report:

| Field | Description |
|-------|-------------|
| `overallRiskLevel` | Aggregated risk: `CRITICAL`, `HIGH`, `MEDIUM`, `LOW`, or `CLEAR` |
| `sanctions.isSanctioned` | Whether the entity appears on the OFAC SDN list |
| `sanctions.topConfidence` | Match confidence score (0-100) |
| `sanctions.matches[]` | Detailed matches with programs, aliases, and entity type |
| `corporate.legalName` | Official registered name from corporate registry |
| `corporate.status` | Active, Dissolved, Struck Off, etc. |
| `corporate.jurisdiction` | Country of incorporation |
| `corporate.incorporationDate` | Date of registration |
| `corporate.registeredAddress` | Official registered address |
| `news.articleCount` | Number of recent news articles found |
| `news.sentiment.summary` | Overall sentiment analysis of coverage |
| `news.articles[]` | Recent articles with title, source, date |
| `contacts.emails` | Email addresses found on company website |
| `contacts.phones` | Phone numbers extracted from company website |
| `contacts.socialMedia` | LinkedIn, Twitter, and other social profiles |

## Use Cases

- **KYC / Know Your Customer** - Screen clients and counterparties against OFAC sanctions before onboarding
- **Due Diligence** - Comprehensive company background checks for M&A, investments, or partnerships
- **Supply Chain Risk** - Assess suppliers and vendors for sanctions exposure and corporate health
- **Competitive Intelligence** - Monitor competitors' news coverage, corporate changes, and public sentiment
- **Compliance Automation** - Batch-screen hundreds of entities on a schedule to stay compliant
- **Investor Research** - Evaluate portfolio companies or targets with multi-source intelligence

## Pricing

**$0.025 per entity enriched** - Pay only for what you use.

This replaces enterprise OSINT tools that cost $10,000-$50,000/year. Get the same sanctions screening, corporate registry lookups, news monitoring, and contact extraction at a fraction of the cost.

| Entities/month | Cost | vs. Enterprise |
|---------------|------|----------------|
| 100 | $2.50 | Save $10K+/year |
| 1,000 | $25 | Save $10K+/year |
| 10,000 | $250 | Save $10K+/year |

## AI Agent Integration

Entity OSINT Enricher works as a tool for AI agents via the [Apify MCP Server](https://docs.apify.com/platform/integrations/mcp-server). Any AI agent (Claude, GPT, CrewAI, LangChain) can call this actor to perform real-time company intelligence lookups.

```json
{
  "mcpServers": {
    "apify": {
      "command": "npx",
      "args": ["-y", "@anthropic-ai/apify-mcp-server"],
      "env": {
        "APIFY_TOKEN": "YOUR_API_TOKEN"
      }
    }
  }
}
```

See [`integrations/crewai-example.py`](integrations/crewai-example.py) for a full CrewAI integration example.

## Related Tools

- [OFAC Sanctions Screener](https://github.com/the-ai-entrepreneur-ai-hub/ofac-sanctions-screener) - Standalone OFAC SDN list screening with fuzzy matching
- [Shipping Disruption Tracker](https://github.com/the-ai-entrepreneur-ai-hub/shipping-disruption-tracker) - Monitor chokepoints (Hormuz, Suez, Panama Canal) for shipping disruptions

## License

MIT - See [LICENSE](LICENSE) for details.
