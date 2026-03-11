"""
Entity OSINT Enricher — Python API Example

Full company intelligence: OFAC sanctions, corporate registry,
news sentiment, and contact extraction in one API call.

Install: pip install apify-client
Run: python python-api.py

Actor: https://apify.com/george.the.developer/entity-osint-enricher
"""

from apify_client import ApifyClient

client = ApifyClient("YOUR_APIFY_TOKEN")

# --- Example 1: Full enrichment (all 4 modules) ---

run = client.actor("george.the.developer/entity-osint-enricher").call(run_input={
    "entities": [
        "Huawei Technologies",
        "Gazprom",
        "Apple Inc",
    ],
    "enableSanctions": True,
    "enableCorporateRegistry": True,
    "enableNews": True,
    "enableContacts": True,
    "matchThreshold": 70,
    "maxNewsArticles": 10,
})

print(f"\n=== Entity OSINT Results ===\n")

for item in client.dataset(run["defaultDatasetId"]).iterate_items():
    print(f"--- {item['entity']} ---")
    print(f"  Overall Risk: {item['overallRiskLevel']}")

    sanctions = item.get("sanctions", {})
    if sanctions:
        status = "MATCH FOUND" if sanctions.get("isSanctioned") else "Clear"
        print(f"  Sanctions: {status}")
        if sanctions.get("isSanctioned"):
            print(f"    Top confidence: {sanctions.get('topConfidence')}%")
            for match in sanctions.get("matches", []):
                programs = ", ".join(match.get("programs", []))
                print(f"    -> {match['matchedName']} ({match['confidence']}%) [{programs}]")

    corporate = item.get("corporate", {})
    if corporate:
        print(f"  Corporate: {corporate.get('legalName', 'Not found')}")
        print(f"    Jurisdiction: {corporate.get('jurisdiction', 'N/A')}")
        print(f"    Status: {corporate.get('status', 'N/A')}")

    news = item.get("news", {})
    if news:
        sentiment = news.get("sentiment", {}).get("summary", "N/A")
        print(f"  News: {news.get('articleCount', 0)} articles — {sentiment}")

    contacts = item.get("contacts", {})
    if contacts:
        emails = ", ".join(contacts.get("emails", [])) or "None"
        phones = ", ".join(contacts.get("phones", [])) or "None"
        print(f"  Emails: {emails}")
        print(f"  Phones: {phones}")

    print()


# --- Example 2: Sanctions-only screening ---

sanctions_run = client.actor("george.the.developer/entity-osint-enricher").call(run_input={
    "entities": ["Huawei Technologies", "Sberbank", "Microsoft Corporation"],
    "enableSanctions": True,
    "enableCorporateRegistry": False,
    "enableNews": False,
    "enableContacts": False,
    "matchThreshold": 60,
})

print("\n=== Sanctions-Only Screening ===\n")

for item in client.dataset(sanctions_run["defaultDatasetId"]).iterate_items():
    is_sanctioned = item.get("sanctions", {}).get("isSanctioned", False)
    status = "SANCTIONED" if is_sanctioned else "CLEAR"
    print(f"{item['entity']}: {status}")


# --- Example 3: Export results to CSV ---

import csv
import io

full_run = client.actor("george.the.developer/entity-osint-enricher").call(run_input={
    "entities": ["Apple Inc", "Tesla Inc", "Amazon.com Inc"],
    "enableSanctions": True,
    "enableCorporateRegistry": True,
    "enableNews": True,
    "enableContacts": False,
})

with open("osint_report.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerow([
        "Entity", "Risk Level", "Sanctioned", "Sanctions Confidence",
        "Legal Name", "Jurisdiction", "Corp Status",
        "News Count", "Sentiment"
    ])

    for item in client.dataset(full_run["defaultDatasetId"]).iterate_items():
        writer.writerow([
            item.get("entity"),
            item.get("overallRiskLevel"),
            item.get("sanctions", {}).get("isSanctioned", ""),
            item.get("sanctions", {}).get("topConfidence", ""),
            item.get("corporate", {}).get("legalName", ""),
            item.get("corporate", {}).get("jurisdiction", ""),
            item.get("corporate", {}).get("status", ""),
            item.get("news", {}).get("articleCount", ""),
            item.get("news", {}).get("sentiment", {}).get("summary", ""),
        ])

print("\nResults exported to osint_report.csv")
