# Entity OSINT Enricher � Company Intelligence & Due Diligence

[![Apify Actor](https://img.shields.io/badge/Apify-Actor-blue?logo=apify)](https://apify.com/george.the.developer/entity-osint-enricher)
[![Available on RapidAPI](https://img.shields.io/badge/Also%20on-RapidAPI-blue?logo=rapidapi)](https://rapidapi.com/georgethedeveloper3046/api/entity-osint-enricher-api)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![Pay Per Event](https://img.shields.io/badge/Pricing-$0.025%2Fentity-orange)](https://apify.com/george.the.developer/entity-osint-enricher)

Comprehensive entity intelligence combining **OFAC sanctions screening**, **corporate registry lookup**, **news sentiment analysis**, and **website contact extraction**. One API call, full due diligence.

Enterprise OSINT platforms charge $10,000-$50,000+/year. This does the same core intelligence work for **$0.025 per entity**.

**[Run on Apify](https://apify.com/george.the.developer/entity-osint-enricher)** | **[API Docs](https://docs.apify.com/api/v2)** | **[Examples](examples/)**

---

## 4 Enrichment Modules

### 1. OFAC Sanctions Screening
Screen entities against the US Treasury OFAC SDN list (18,000+ sanctioned entities). Uses fuzzy matching with business-suffix stripping to catch misspellings, transliterations, and alternative names while minimizing false positives.

### 2. Corporate Registry Lookup
Query OpenCorporates for company registration data from 180+ jurisdictions. Get the legal name, jurisdiction, incorporation date, company type, status (Active/Dissolved/Struck Off), and registered address.

### 3. News Sentiment Analysis
Aggregate recent Google News articles about each entity. Compute sentiment distribution (positive/negative/neutral) for quick risk assessment. Track 1-50 articles per entity.

### 4. Website Contact Extraction
Extract emails, phone numbers, and social media profiles (LinkedIn, Twitter, Facebook, YouTube) from entity websites. Automatically discovers contact/about pages.

---

## Quick Start

### Run via Apify Console

1. Go to [Entity OSINT Enricher on Apify](https://apify.com/george.the.developer/entity-osint-enricher)
2. Enter company names (e.g., "Huawei Technologies", "Gazprom", "Apple Inc")
3. Toggle enrichment modules on/off
4. Click **Start** � get full intelligence reports in the output dataset

### Run via API (Node.js)

```javascript
import { ApifyClient } from 'apify-client';

const client = new ApifyClient({ token: 'YOUR_APIFY_TOKEN' });

const run = await client.actor('george.the.developer/entity-osint-enricher').call({
    entities: ['Huawei Technologies', 'Gazprom'],
    enableSanctions: true,
    enableCorporateRegistry: true,
    enableNews: true,
    enableContacts: true,
    matchThreshold: 70,
    maxNewsArticles: 10,
});

const { items } = await client.dataset(run.defaultDatasetId).listItems();
items.forEach(item => {
    console.log(`${item.entity}: Risk=${item.overallRiskLevel}`);
    console.log(`  Sanctions: ${item.sanctions?.status}`);
    console.log(`  Corporate: ${item.corporate?.legalName}`);
    console.log(`  News: ${item.news?.articleCount} articles`);
});
```

### Run via API (Python)

```python
from apify_client import ApifyClient

client = ApifyClient("YOUR_APIFY_TOKEN")

run = client.actor("george.the.developer/entity-osint-enricher").call(run_input={
    "entities": ["Huawei Technologies", "Gazprom"],
    "enableSanctions": True,
    "enableCorporateRegistry": True,
    "enableNews": True,
    "enableContacts": True,
})

for item in client.dataset(run["defaultDatasetId"]).iterate_items():
    print(f"{item['entity']}: Risk={item['overallRiskLevel']}")
```

See more examples in the [`examples/`](examples/) directory, including MCP/AI agent integration.

---

## Input Parameters

| Parameter | Type | Required | Default | Description |
|-----------|------|----------|---------|-------------|
| `entities` | string[] | Yes | - | Company names or domains to investigate |
| `enableSanctions` | boolean | No | `true` | Check against OFAC SDN sanctions list |
| `enableCorporateRegistry` | boolean | No | `true` | Look up registration via OpenCorporates |
| `enableNews` | boolean | No | `true` | Aggregate recent Google News + sentiment |
| `enableContacts` | boolean | No | `true` | Extract emails, phones, social from website |
| `matchThreshold` | integer | No | `70` | Sanctions fuzzy match confidence threshold (0-100) |
| `maxNewsArticles` | integer | No | `10` | Max news articles per entity (1-50) |
| `proxyConfiguration` | object | No | - | Apify proxy config for website scraping |

---

## Output Example

Each entity produces a structured intelligence report:

```json
{
    "entity": "Huawei Technologies",
    "displayName": "Huawei Technologies",
    "overallRiskLevel": "MEDIUM",
    "sanctions": {
        "isSanctioned": true,
        "riskLevel": "MEDIUM",
        "topConfidence": 72,
        "matches": [
            {
                "matchedName": "HUAWEI TECHNOLOGIES CO., LTD.",
                "confidence": 72,
                "programs": ["CHINA-EO13959"],
                "aliases": ["HUAWEI"],
                "entityType": "entity"
            }
        ],
        "sdnListDate": "03/09/2026"
    },
    "corporate": {
        "legalName": "HUAWEI TECHNOLOGIES CO., LTD.",
        "companyNumber": "440301503201952",
        "jurisdiction": "CN",
        "status": "Active",
        "incorporationDate": "1987-09-15",
        "registeredAddress": "Bantian, Longgang District, Shenzhen",
        "source": "Shenzhen Administration for Market Regulation"
    },
    "news": {
        "articleCount": 10,
        "sentiment": {
            "summary": "Predominantly neutral",
            "negative": 2,
            "positive": 3,
            "neutral": 5
        },
        "articles": [
            {
                "title": "Huawei launches new chip production facility",
                "source": "Reuters",
                "publishedAt": "Mon, 10 Mar 2026 14:30:00 GMT",
                "snippet": "Huawei Technologies announced plans to expand..."
            }
        ]
    },
    "contacts": {
        "emails": ["support@huawei.com"],
        "phones": ["+1-972-882-8888"],
        "socialMedia": {
            "linkedin": "https://linkedin.com/company/huawei",
            "twitter": "https://twitter.com/Huawei"
        }
    },
    "enrichedAt": "2026-03-11T12:00:00.000Z"
}
```

See [`sample-output.json`](sample-output.json) for a full multi-entity example.

---

## Use Cases

### Vendor & Third-Party Due Diligence
Screen business partners, vendors, and customers before signing contracts. Catch sanctioned entities, dissolved companies, and negative news in one report.

### M&A Research & Pre-Investment
Before investing in or acquiring a company, get a 360-degree intelligence snapshot: sanctions status, corporate registration, recent news sentiment, and contact information.

### Compliance & KYC
Automate sanctions screening and entity verification for AML/KYC compliance workflows. Fuzzy matching catches misspellings and alternative transliterations.

### Supply Chain Risk Management
Assess supplier risk across multiple dimensions. A supplier might be sanctioned, have a dissolved corporate status, or face predominantly negative news coverage � this actor catches all three.

### Competitive Intelligence
Monitor competitors' news coverage and sentiment over time. Track corporate status changes and new sanctions designations.

### AI Agent Compliance Pipelines
Let AI agents (Claude, GPT, CrewAI, LangChain) automatically research entities via the Apify MCP Server as part of automated compliance or research workflows. See [`examples/mcp-integration.md`](examples/mcp-integration.md).

---

## Pricing

| Event | Cost |
|-------|------|
| Per entity enriched | **$0.025** |

- 40 entities for $1.00
- 400 entities for $10.00
- 4,000 entities for $100.00

Compare: Enterprise OSINT platforms (Recorded Future, Sayari, Dow Jones) charge $10,000-$50,000+/year.

---

## Data Sources

| Source | Coverage |
|--------|----------|
| [OFAC SDN List](https://www.treasury.gov/ofac/downloads/sdn.xml) | 18,000+ sanctioned entities, updated daily |
| [OpenCorporates](https://opencorporates.com) | Corporate registry data from 180+ jurisdictions |
| [Google News RSS](https://news.google.com) | Real-time news aggregation |
| Entity Websites | Direct HTTP extraction of contact details |

---

## Related Actors

- [OFAC Sanctions Screener](https://apify.com/george.the.developer/ofac-sanctions-screener) � Standalone sanctions-only screening ($0.01/entity)
- [Website Contact & Lead Scraper Pro](https://apify.com/george.the.developer/website-contact-scraper) � Bulk website contact extraction
- [Google News Scraper & Brand Monitor](https://apify.com/george.the.developer/google-news-monitor) � News monitoring and sentiment

---

## License

[MIT](LICENSE) - 2026 The AI Entrepreneur

---

## Also Available on RapidAPI

Prefer a standard REST API? This enricher is also available on **[RapidAPI](https://rapidapi.com/georgethedeveloper3046/api/entity-osint-enricher-api)** with simple API key authentication:

- **Free tier**: 5 requests/month
- **Pro**: $59/month (200 requests)
- **Ultra**: $149/month (1,000 requests)
- **Mega**: $349/month (5,000 requests)

---

**[Run Entity OSINT Enricher on Apify](https://apify.com/george.the.developer/entity-osint-enricher)** | **[Use on RapidAPI](https://rapidapi.com/georgethedeveloper3046/api/entity-osint-enricher-api)**
